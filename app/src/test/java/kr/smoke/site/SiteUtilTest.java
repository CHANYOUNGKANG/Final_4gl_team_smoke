package kr.smoke.site;

import static org.junit.jupiter.api.Assertions.*;

import java.nio.charset.StandardCharsets;
import java.util.LinkedHashMap;
import java.util.Map;
import org.junit.jupiter.api.Test;

class SiteUtilTest {

    @Test
    void shortCommitTakesSevenChars() {
        assertEquals("abc1234", SiteUtil.shortCommit("abc1234def5678"));
        assertEquals("abc", SiteUtil.shortCommit(" abc "));
        assertEquals("", SiteUtil.shortCommit(null));
    }

    @Test
    void tokenMustMatchExactlyAndNotBeEmpty() {
        assertTrue(SiteUtil.tokenMatches("s3cret-token-value", "s3cret-token-value"));
        assertFalse(SiteUtil.tokenMatches("s3cret-token-value", "s3cret-token-valuE"));
        assertFalse(SiteUtil.tokenMatches("s3cret-token-value", null));
        assertFalse(SiteUtil.tokenMatches("", ""));
        assertFalse(SiteUtil.tokenMatches(null, "x"));
    }

    @Test
    void jsonObjectEscapesAndNests() {
        Map<String, Object> served = new LinkedHashMap<>();
        served.put("version", "v1");
        served.put("color", "blue");
        Map<String, Object> m = new LinkedHashMap<>();
        m.put("id", 7);
        m.put("title", "제목 \"따옴표\"\n<b>");
        m.put("servedBy", served);
        assertEquals("{\"id\":7,\"title\":\"제목 \\\"따옴표\\\"\\n\\u003cb\\u003e\",\"servedBy\":{\"version\":\"v1\",\"color\":\"blue\"}}",
                SiteUtil.jsonObject(m));
    }

    @Test
    void jsonFieldReadsCheckRequest() {
        String body = "{ \"title\" : \"ci-check\", \"content\":\"줄1\\n줄2 \\\"q\\\" \\u0041\" }";
        assertEquals("ci-check", SiteUtil.jsonField(body, "title"));
        assertEquals("줄1\n줄2 \"q\" A", SiteUtil.jsonField(body, "content"));
        assertNull(SiteUtil.jsonField(body, "missing"));
        assertNull(SiteUtil.jsonField("{\"title\":5}", "title"));
        assertNull(SiteUtil.jsonField("not json", "title"));
        assertNull(SiteUtil.jsonField("{\"title\":\"unterminated", "title"));
    }

    @Test
    void sha256HexMatchesKnownVector() {
        byte[] d = SiteUtil.sha256().digest("abc".getBytes(StandardCharsets.UTF_8));
        assertEquals("ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad", SiteUtil.hex(d));
    }

    @Test
    void mailHeaderInjectionIsBlocked() {
        String evil = "a@b.com\r\nBcc: x@y.com";
        assertEquals("a@b.com Bcc: x@y.com", SiteUtil.oneLine(evil));
        assertFalse(SiteUtil.isAsciiAddress(SiteUtil.oneLine(evil)));
        assertTrue(SiteUtil.isAsciiAddress("smoke@smoke.local"));
        assertFalse(SiteUtil.isAsciiAddress("<a@b>"));
    }

    @Test
    void checkApiIdParsesPath() {
        assertEquals(0, SiteUtil.checkApiId("/api/check/notices", ""));
        assertEquals(0, SiteUtil.checkApiId("/ctx/api/check/notices/", "/ctx"));
        assertEquals(42, SiteUtil.checkApiId("/api/check/notices/42", ""));
        assertEquals(-1, SiteUtil.checkApiId("/api/check/notices/4x", ""));
        assertEquals(-1, SiteUtil.checkApiId("/api/check/notices/1/2", ""));
        assertEquals(-1, SiteUtil.checkApiId("/other", ""));
    }

    @Test
    void noticeIdParsesDetailPath() {
        assertEquals(12, SiteUtil.noticeId("/12"));
        assertEquals(0, SiteUtil.noticeId(null));
        assertEquals(0, SiteUtil.noticeId("/"));
        assertEquals(-1, SiteUtil.noticeId("/0"));
        assertEquals(-1, SiteUtil.noticeId("/12/edit"));
        assertEquals(-1, SiteUtil.noticeId("/abc"));
    }

    @Test
    void slackTextCannotTriggerMentionsOrLinks() {
        assertEquals("&lt;!channel&gt; &amp; &lt;http://x|y&gt;", SiteUtil.slackEscape("<!channel> & <http://x|y>"));
        assertEquals("", SiteUtil.slackEscape(null));
    }

    @Test
    void slackWebhookMustBeSlackHttps() {
        assertTrue(SiteUtil.isSlackWebhook("https://hooks.slack.com/services/T000/B000/REPLACE_ME"));
        assertFalse(SiteUtil.isSlackWebhook("http://hooks.slack.com/services/T000/B000/X"));
        assertFalse(SiteUtil.isSlackWebhook("https://example.com/services/x"));
        assertFalse(SiteUtil.isSlackWebhook("https://hooks.slack.com/services/T0 0/B/X"));
        assertFalse(SiteUtil.isSlackWebhook(""));
        assertFalse(SiteUtil.isSlackWebhook(null));
    }

    @Test
    void slackPayloadIsJsonTextField() {
        assertEquals("{\"text\":\"[문의 #7] 보안\\n이메일 a@b.c\"}", SiteUtil.slackPayload("[문의 #7] 보안\n이메일 a@b.c"));
        assertEquals("abc…", SiteUtil.cut("abcdef", 3));
        assertEquals("abc", SiteUtil.cut("abc", 3));
    }

    @Test
    void intSettingUsesDefaultAndClamps() {
        assertEquals(15, SiteUtil.intSetting(null, 15, 2, 100));
        assertEquals(15, SiteUtil.intSetting("abc", 15, 2, 100));
        assertEquals(20, SiteUtil.intSetting(" 20 ", 15, 2, 100));
        assertEquals(2, SiteUtil.intSetting("0", 15, 2, 100));
        assertEquals(100, SiteUtil.intSetting("999", 15, 2, 100));
    }

    @Test
    void safeErrorHidesHostsAccountsAndIps() {
        var e = new java.sql.SQLNonTransientConnectionException(
            "Could not connect to address=(host=smoke-db.abc123.ap-northeast-2.rds.amazonaws.com)(port=3306)(type=primary) : "
            + "Access denied for user 'boarduser'@'10.100.2.15' (using password: YES) jdbc:mariadb://10.0.0.5:3306/boarddb",
            "28000", 1045);
        String s = SiteUtil.safeError(e);
        assertTrue(s.startsWith("SQLNonTransientConnectionException [28000] code=1045 - "), s);
        assertFalse(s.contains("amazonaws"), s);
        assertFalse(s.contains("boarduser"), s);
        assertFalse(s.contains("10.100.2.15"), s);
        assertFalse(s.contains("10.0.0.5"), s);
        assertTrue(s.length() <= 201);
        assertEquals("", SiteUtil.safeError(null));
    }
}
