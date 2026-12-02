package kr.smoke.site;

import com.zaxxer.hikari.HikariConfig;
import com.zaxxer.hikari.HikariDataSource;
import jakarta.servlet.ServletContextEvent;
import jakarta.servlet.ServletContextListener;
import jakarta.servlet.annotation.WebListener;
import java.sql.Connection;
import java.sql.SQLException;

/**
 * 운영 DB(MariaDB · RDS) 커넥션 풀.
 * 요청마다 새 연결을 열던 DriverManager 대신 Pod 당 최대 DB_POOL_MAX 개 연결을 재사용한다.
 * 연결을 기다리는 시간은 DB_POOL_WAIT_MS 로 제한해 스레드가 쌓이지 않게 한다.
 * 기준: (Blue+Green 최대 Pod 수) × DB_POOL_MAX + 관리 여유 < RDS max_connections
 */
public final class Db {
    private static volatile HikariDataSource ds;

    private Db() {}

    public static Connection get(String url, String user, String pass) throws SQLException {
        HikariDataSource d = ds;
        if (d == null) {
            synchronized (Db.class) {
                if (ds == null) ds = new HikariDataSource(config(url, user, pass,
                        System.getenv("DB_POOL_MAX"), System.getenv("DB_POOL_WAIT_MS")));
                d = ds;
            }
        }
        return d.getConnection();
    }

    /** 순수 설정 (단위 테스트용, 연결하지 않음) */
    static HikariConfig config(String url, String user, String pass, String max, String waitMs) {
        HikariConfig c = new HikariConfig();
        c.setPoolName("smoke-db");
        c.setJdbcUrl(url);
        // Tomcat 에서는 DriverManager 가 WEB-INF/lib 의 드라이버를 못 찾을 수 있어 클래스를 직접 지정
        if (url != null && url.startsWith("jdbc:mariadb:")) c.setDriverClassName("org.mariadb.jdbc.Driver");
        c.setUsername(user);
        c.setPassword(pass);
        int size = SiteUtil.intSetting(max, 4, 2, 100);   // RDS max_connections 30 ÷ 롤아웃 중 최대 6 Pod → 4 (6×4=24, 관리용 여유 6)
        c.setMaximumPoolSize(size);
        c.setMinimumIdle(Math.min(2, size));
        c.setConnectionTimeout(SiteUtil.intSetting(waitMs, 2000, 250, 30000));
        c.setMaxLifetime(10 * 60 * 1000L);   // RDS 쪽 유휴 종료보다 먼저 교체
        c.setIdleTimeout(2 * 60 * 1000L);
        c.setInitializationFailTimeout(-1);  // 기동 때 DB 가 잠깐 없어도 앱은 뜨고 /health 가 503 으로 알림
        return c;
    }

    static void close() {
        HikariDataSource d = ds;
        ds = null;
        if (d != null) d.close();
    }

    @WebListener
    public static final class Lifecycle implements ServletContextListener {
        @Override public void contextDestroyed(ServletContextEvent e) { Db.close(); }
    }
}
