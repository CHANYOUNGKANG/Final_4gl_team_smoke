package kr.smoke.site;

import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;

class DbTest {
    @Test
    void poolDefaultsAreBounded() {
        var c = Db.config("jdbc:mariadb://example.invalid:3306/boarddb", "app", "x", null, null);
        assertEquals(15, c.getMaximumPoolSize());
        assertEquals(2, c.getMinimumIdle());
        assertEquals(2000, c.getConnectionTimeout());
        assertEquals("smoke-db", c.getPoolName());
        assertEquals("org.mariadb.jdbc.Driver", c.getDriverClassName());
    }

    @Test
    void poolSettingsComeFromEnvAndAreClamped() {
        var c = Db.config("jdbc:mariadb://example.invalid:3306/boarddb", "app", "x", "500", "10");
        assertEquals(100, c.getMaximumPoolSize());
        assertEquals(250, c.getConnectionTimeout());
    }
}
