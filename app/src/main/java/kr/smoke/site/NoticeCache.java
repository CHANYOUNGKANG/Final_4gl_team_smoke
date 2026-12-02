package kr.smoke.site;

import java.io.*;
import java.sql.Timestamp;
import java.time.Duration;
import java.util.*;
import java.util.concurrent.atomic.AtomicLong;
import javax.net.ssl.SSLParameters;
import jakarta.servlet.ServletContextEvent;
import jakarta.servlet.ServletContextListener;
import jakarta.servlet.annotation.WebListener;
import org.apache.commons.pool2.impl.GenericObjectPoolConfig;
import redis.clients.jedis.*;
import redis.clients.jedis.params.SetParams;

/** Cache only the unfiltered first public notice page. RDS is authoritative. */
public final class NoticeCache implements AutoCloseable {
    static final String KEY = "smoke:notice:v1:public:first";
    static final int TTL = 60;
    static final int MAX_ENCODED = 65536;
    private static final String PREFIX = "gen:";
    private static final String CAS = "if redis.call('GET',KEYS[1]) == ARGV[1] then "
        + "return redis.call('SET',KEYS[1],ARGV[2],'EX',ARGV[3]) else return 0 end";
    public enum Status { HIT, MISS, FALLBACK, BYPASS, DISABLED }
    public record Page(int total, List<Map<String,Object>> rows) {}
    public record Read(Status status, Page page, String marker) {
        public static Read bypass() { return new Read(Status.BYPASS,null,null); }
    }
    interface Backend extends AutoCloseable {
        String get();
        void reserve(String marker);
        void store(String marker,String value);
        void invalidate(String marker);
        default void close() {}
    }
    private final boolean enabled;
    private final Backend backend;
    private final AtomicLong retryAt = new AtomicLong();
    NoticeCache(boolean enabled, Backend backend) { this.enabled=enabled; this.backend=backend; }
    private static final class Holder { static final NoticeCache INSTANCE = fromEnvironment(); }
    public static NoticeCache instance() { return Holder.INSTANCE; }
    private static NoticeCache fromEnvironment() {
        if (!"true".equalsIgnoreCase(System.getenv("REDIS_ENABLED"))) return new NoticeCache(false,null);
        try {
            String host=System.getenv("REDIS_HOST"), password=System.getenv("REDIS_PASSWORD");
            if (host==null || host.isBlank() || password==null || password.length()<16)
                throw new IllegalArgumentException("cache config");
            int port=Integer.parseInt(System.getenv().getOrDefault("REDIS_PORT","6379"));
            if(port<1 || port>65535) throw new IllegalArgumentException("cache port");
            SSLParameters tls=new SSLParameters();
            tls.setEndpointIdentificationAlgorithm("HTTPS");
            var config=DefaultJedisClientConfig.builder().ssl(true).sslParameters(tls)
                .connectionTimeoutMillis(200).socketTimeoutMillis(200).password(password).build();
            var pc=new GenericObjectPoolConfig<Jedis>();
            // Pod 당 동시 연결. 8 은 k6 1,000 VU 에서 포화 → 기본 32, REDIS_POOL_MAX 로 조정
            int max=SiteUtil.intSetting(System.getenv("REDIS_POOL_MAX"),32,8,256);
            pc.setMaxTotal(max); pc.setMaxIdle(max); pc.setMinIdle(Math.min(2,max));
            pc.setMaxWait(Duration.ofMillis(SiteUtil.intSetting(System.getenv("REDIS_POOL_WAIT_MS"),200,50,2000)));
            pc.setBlockWhenExhausted(true);
            var pool=new JedisPool(pc,new HostAndPort(host,port),config);
            return new NoticeCache(true,new Backend() {
                public String get() { try(var j=pool.getResource()){return j.get(KEY);} }
                public void reserve(String m) { try(var j=pool.getResource()){j.set(KEY,m,SetParams.setParams().nx().ex(TTL));} }
                public void store(String m,String v) { try(var j=pool.getResource()){j.eval(CAS,List.of(KEY),List.of(m,v,Integer.toString(TTL)));} }
                public void invalidate(String m) { try(var j=pool.getResource()){j.setex(KEY,TTL,m);} }
                public void close(){pool.close();}
            });
        } catch (RuntimeException ex) {
            System.err.println("NOTICE_CACHE_CONFIG_UNAVAILABLE");
            return new NoticeCache(true,null);
        }
    }
    private static String generation(){return PREFIX+UUID.randomUUID();}
    private void failed(){
        retryAt.set(System.currentTimeMillis()+10000);
    }
    /** 풀이 잠깐 꽉 찬 것(바쁨)은 Redis 장애가 아님 → 그 요청만 DB 로, 10초 전체 차단은 걸지 않음 */
    static boolean busy(RuntimeException ex){
        // Jedis 5: 풀 대기 시간 초과 = JedisException(원인: 원인 없는 NoSuchElementException).
        // 연결 생성 실패는 NoSuchElementException 에 원인(접속 오류)이 붙어 있으므로 장애로 본다.
        for (Throwable t = ex; t != null; t = t.getCause())
            if (t instanceof NoSuchElementException && t.getCause() == null) return true;
        return false;
    }
    public Read read() {
        if(!enabled) return new Read(Status.DISABLED,null,null);
        if(backend==null || System.currentTimeMillis()<retryAt.get()) return new Read(Status.FALLBACK,null,null);
        try {
            String value=backend.get();
            if(value==null){
                backend.reserve(generation());
                value=backend.get();
            }
            if(value==null) return new Read(Status.MISS,null,null);
            if(value.startsWith(PREFIX)) return new Read(Status.MISS,null,value);
            return new Read(Status.HIT,decode(value),null);
        } catch (RuntimeException ex) {
            if(!busy(ex)) failed();
            return new Read(Status.FALLBACK,null,null);
        } catch (IOException ex) {
            failed(); return new Read(Status.FALLBACK,null,null);
        }
    }
    /** CAS prevents a slow pre-write reader from restoring invalidated data. */
    public void store(String marker,Page page){
        if(!enabled || backend==null || marker==null || !marker.startsWith(PREFIX))return;
        try{backend.store(marker,encode(page));}
        catch(RuntimeException ex){if(!busy(ex))failed();}
        catch(IOException ex){failed();}
    }
    /** After successful public DB commit only; cache failures must not fail a write. */
    public void invalidate(){
        if(!enabled || backend==null)return;
        try{backend.invalidate(generation());}
        catch(RuntimeException ex){failed(); System.err.println("NOTICE_CACHE_INVALIDATION_UNAVAILABLE");}
    }
    @Override public void close(){if(backend!=null)try{backend.close();}catch(Exception ignored){}}
    @WebListener
    public static final class Lifecycle implements ServletContextListener {
        @Override public void contextDestroyed(ServletContextEvent e){NoticeCache.instance().close();}
    }
    // Explicit bounded value codec. Never deserialize Java objects from Redis.
    static String encode(Page p) throws IOException {
        if(p.total()<0 || p.rows().size()>10)throw new IOException("invalid page");
        var bytes=new ByteArrayOutputStream();
        try(var o=new DataOutputStream(bytes)){
            o.writeInt(1);o.writeInt(p.total());o.writeInt(p.rows().size());
            for(var m:p.rows()){
                o.writeInt((Integer)m.get("id"));o.writeUTF((String)m.get("title"));
                o.writeUTF((String)m.get("writer"));Timestamp t=(Timestamp)m.get("reg");
                o.writeBoolean(t!=null);if(t!=null){o.writeLong(t.getTime());o.writeInt(t.getNanos());}
                o.writeUTF((String)m.get("cat"));o.writeInt((Integer)m.get("hit"));
                o.writeBoolean((Boolean)m.get("pin"));o.writeInt((Integer)m.get("fcnt"));
            }
        }
        String out=Base64.getEncoder().encodeToString(bytes.toByteArray());
        if(out.length()>MAX_ENCODED)throw new IOException("cache size");
        return out;
    }
    static Page decode(String value) throws IOException {
        if(value.length()>MAX_ENCODED)throw new IOException("cache size");
        try(var in=new DataInputStream(new ByteArrayInputStream(Base64.getDecoder().decode(value)))){
            if(in.readInt()!=1)throw new IOException("cache version");
            int total=in.readInt(), count=in.readInt();
            if(total<0 || count<0 || count>10 || count>total)throw new IOException("cache count");
            List<Map<String,Object>> rows=new ArrayList<>();
            for(int i=0;i<count;i++){
                Map<String,Object> m=new HashMap<>();
                m.put("id",in.readInt());m.put("title",in.readUTF());m.put("writer",in.readUTF());
                Timestamp t=null;if(in.readBoolean()){t=new Timestamp(in.readLong());t.setNanos(in.readInt());}
                m.put("reg",t);m.put("cat",in.readUTF());m.put("hit",in.readInt());
                m.put("pin",in.readBoolean());m.put("fcnt",in.readInt());rows.add(m);
            }
            if(in.read()!=-1)throw new IOException("trailing data");
            return new Page(total,rows);
        }
    }
}
