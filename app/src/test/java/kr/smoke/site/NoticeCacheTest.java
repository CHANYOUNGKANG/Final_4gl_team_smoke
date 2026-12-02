package kr.smoke.site;

import org.junit.jupiter.api.Test;
import java.sql.Timestamp;
import java.util.*;
import static org.junit.jupiter.api.Assertions.*;

class NoticeCacheTest {
    static class Fake implements NoticeCache.Backend {
        String value; boolean down;
        void check(){if(down)throw new IllegalStateException("offline");}
        public String get(){check();return value;}
        public void reserve(String m){check();if(value==null)value=m;}
        public void store(String m,String v){check();if(Objects.equals(value,m))value=v;}
        public void invalidate(String m){check();value=m;}
    }
    static RuntimeException busyEx(){
        return new redis.clients.jedis.exceptions.JedisException("Could not get a resource from the pool",
            new NoSuchElementException("Timeout waiting for idle object"));
    }
    static NoticeCache.Page page(){
        Map<String,Object> m=new HashMap<>();
        m.put("id",7);m.put("title","공지 테스트");m.put("writer","팀");
        m.put("reg",Timestamp.valueOf("2026-11-30 12:34:56.123456"));
        m.put("cat","공지");m.put("hit",3);m.put("pin",true);m.put("fcnt",1);
        return new NoticeCache.Page(1,List.of(m));
    }
    @Test void disabled(){assertEquals(NoticeCache.Status.DISABLED,new NoticeCache(false,null).read().status());}
    @Test void missThenHit(){
        var f=new Fake();var c=new NoticeCache(true,f);var r=c.read();
        assertEquals(NoticeCache.Status.MISS,r.status());assertNotNull(r.marker());
        c.store(r.marker(),page());var hit=c.read();
        assertEquals(NoticeCache.Status.HIT,hit.status());assertEquals(page(),hit.page());
    }
    @Test void invalidateAndRejectStaleFill(){
        var f=new Fake();var c=new NoticeCache(true,f);var before=c.read();
        c.invalidate();c.store(before.marker(),page());
        var after=c.read();assertEquals(NoticeCache.Status.MISS,after.status());
        assertNotEquals(before.marker(),after.marker());c.store(after.marker(),page());
        assertEquals(NoticeCache.Status.HIT,c.read().status());
    }
    @Test void unavailableFallsBack(){
        var f=new Fake();f.down=true;var c=new NoticeCache(true,f);
        assertEquals(NoticeCache.Status.FALLBACK,c.read().status());
        f.down=false;assertEquals(NoticeCache.Status.FALLBACK,c.read().status());
        assertDoesNotThrow(c::invalidate);
    }
    @Test void missingConfigFallsBack(){assertEquals(NoticeCache.Status.FALLBACK,new NoticeCache(true,null).read().status());}
    @Test void corruptValueFallsBack(){var f=new Fake();f.value="invalid";assertEquals(NoticeCache.Status.FALLBACK,new NoticeCache(true,f).read().status());}
    @Test void cacheWriteFailureDoesNotBreakDbResult(){
        var f=new Fake();var c=new NoticeCache(true,f);var r=c.read();f.down=true;
        assertDoesNotThrow(()->c.store(r.marker(),page()));assertDoesNotThrow(c::invalidate);
        assertEquals(NoticeCache.Status.FALLBACK,c.read().status());
    }
    @Test void poolBusyDoesNotTripTenSecondFallback(){
        var f=new Fake();
        var busy=new NoticeCache.Backend(){
            public String get(){throw busyEx();}
            public void reserve(String m){get();} public void store(String m,String v){get();} public void invalidate(String m){get();}
        };
        var b=new NoticeCache(true,busy);
        assertEquals(NoticeCache.Status.FALLBACK,b.read().status());           // 이번 요청만 DB 로
        var c2=new NoticeCache(true,f);var r=c2.read();c2.store(r.marker(),page());
        assertEquals(NoticeCache.Status.HIT,c2.read().status());
        assertTrue(NoticeCache.busy(busyEx()));
        assertFalse(NoticeCache.busy(new redis.clients.jedis.exceptions.JedisException("Could not get a resource from the pool",
            new NoSuchElementException("Unable to create", new java.net.ConnectException("refused")))));
        assertFalse(NoticeCache.busy(new IllegalStateException("offline")));
    }
    @Test void busyThenRecoversImmediately(){
        var f=new Fake();var flag=new boolean[]{true};
        var b=new NoticeCache.Backend(){
            public String get(){if(flag[0])throw busyEx();return f.get();}
            public void reserve(String m){f.reserve(m);} public void store(String m,String v){f.store(m,v);} public void invalidate(String m){f.invalidate(m);}
        };
        var c=new NoticeCache(true,b);
        assertEquals(NoticeCache.Status.FALLBACK,c.read().status());
        flag[0]=false;                                                          // 바로 다음 요청은 다시 Redis 사용
        assertEquals(NoticeCache.Status.MISS,c.read().status());
    }
    @Test void bypass(){assertEquals(NoticeCache.Status.BYPASS,NoticeCache.Read.bypass().status());}
}
