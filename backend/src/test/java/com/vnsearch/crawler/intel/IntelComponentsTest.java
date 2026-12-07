package com.vnsearch.crawler.intel;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

import org.junit.jupiter.api.Test;

/** Kiểm thử các chặng của CocCoc Crawl v2: chấm điểm, phân loại, lọc trùng, bẫy nhện, lịch tải lại. */
class IntelComponentsTest {

    private static String prose(int words, String salt) {
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < words; i++) {
            sb.append("từ").append(salt).append(i % 400).append(i % 15 == 14 ? ". " : " ");
        }
        return sb.toString();
    }

    // ── chặng 1 ──
    @Test
    void articleSlugOutscoresTagAndQueryPages() {
        UrlFeatureScorer s = new UrlFeatureScorer();
        double article = s.score("https://vnexpress.net/thu-tai-iq-di-chuyen-mot-que-diem-4812345.html");
        double tag = s.score("https://vnexpress.net/tag/bong-da/page/7");
        double query = s.score("https://x.com/a?sid=1&ref=2&utm=3&p=4");
        double junkTld = s.score("https://spam.xyz/abc");
        assertTrue(article > 0.8, "bài viết phải điểm cao: " + article);
        assertTrue(article > tag + 0.3);
        assertTrue(article > query + 0.3);
        assertTrue(junkTld < 0.5);
    }

    @Test
    void scoreStaysInsideOpenUnitInterval() {
        UrlFeatureScorer s = new UrlFeatureScorer();
        for (String u : new String[] {null, "", "not a url", "https://a.vn/" + "x/".repeat(50)}) {
            double v = s.score(u);
            assertTrue(v > 0 && v < 1, u + " -> " + v);
        }
    }

    // ── chất lượng và loại trang ──
    @Test
    void proseBeatsLinkListAndEmptyIsZero() {
        QualityEstimator q = new HeuristicQualityEstimator();
        double article = q.estimate("Một bài báo dài về kinh tế Việt Nam", prose(700, "a"), 25);
        double menu = q.estimate("Chuyên mục", "tin mới tin mới tin mới ".repeat(30), 200);
        assertTrue(article > 0.7, "article=" + article);
        assertTrue(menu < 0.45, "menu=" + menu);
        assertEquals(0.0, q.estimate("t", "   ", 0));
        assertEquals(0.0, q.estimate("t", null, 0));
    }

    @Test
    void pageTypeFollowsLinkDensity() {
        PageTypeClassifier c = new PageTypeClassifier();
        assertEquals(PageType.INDEX, c.classify(400, 120));
        assertEquals(PageType.INDEX, c.classify(80, 25));
        assertEquals(PageType.CONTENT, c.classify(900, 30));
        assertEquals(PageType.OTHER, c.classify(60, 3));
    }

    // ── chặng 5 ──
    @Test
    void minHashSimilarityTracksJaccard() {
        MinHasher h = new MinHasher(128);
        String a = prose(600, "x");
        assertEquals(1.0, MinHasher.similarity(h.signature(a), h.signature(a)));
        String nearly = a + " bình luận mới của độc giả";
        assertTrue(MinHasher.similarity(h.signature(a), h.signature(nearly)) > 0.9);
        assertTrue(MinHasher.similarity(h.signature(a), h.signature(prose(600, "y"))) < 0.1);
    }

    @Test
    void lshBloomCatchesNearDuplicatesButNotDistinctPages() {
        NearDuplicateFilter f = new NearDuplicateFilter(1000);
        String base = prose(800, "a");
        assertFalse(f.seenBefore(f.hasher().signature(base)));
        assertTrue(f.seenBefore(f.hasher().signature(base + " thêm một dòng quảng cáo ở cuối trang")));
        assertFalse(f.seenBefore(f.hasher().signature(prose(800, "b"))));
        assertEquals(3, f.checked());
        assertEquals(1, f.duplicates());
    }

    @Test
    void emptyOrPunctuationOnlyTitleNeverMatches() {
        NearDuplicateFilter f = new NearDuplicateFilter(1000);
        String body = prose(800, "a");
        long[] sig = f.hasher().signature(body);
        assertFalse(f.seenBefore(sig, f.titleSignature("")));
        // cùng thân bài, tiêu đề rỗng: không được coi là trùng (tiêu đề không dùng được)
        assertFalse(f.seenBefore(f.hasher().signature(body), f.titleSignature("  ... ")));
        assertTrue(MinHasher.isEmpty(f.titleSignature("")));
        assertTrue(MinHasher.isEmpty(f.titleSignature(null)));
    }

    @Test
    void sameBodyDifferentTitleIsKeptButSameBodySameTitleIsDropped() {
        NearDuplicateFilter f = new NearDuplicateFilter(1000);
        String body = prose(800, "a");
        assertFalse(f.seenBefore(f.hasher().signature(body), f.titleSignature("Vụ án lớn nhất năm nay tại Hà Nội")));
        assertFalse(f.seenBefore(f.hasher().signature(body), f.titleSignature("Giá vàng hôm nay tăng mạnh phiên chiều")));
        assertEquals(1, f.bodyOnlyMatches());
        assertTrue(f.seenBefore(f.hasher().signature(body + " thêm bình luận"), f.titleSignature("Vụ án lớn nhất năm nay tại Hà Nội")));
    }

    @Test
    void nearDuplicatesAreOnlyFlaggedByDefault() {
        CrawlIntelligence intel = new CrawlIntelligence(1000);
        assertFalse(intel.dropsNearDuplicates());
        assertTrue(intel.dropNearDuplicates(true).dropsNearDuplicates());
    }

    @Test
    void detectionProbabilityMatchesLshFormula() {
        NearDuplicateFilter f = new NearDuplicateFilter(10);
        assertEquals(0.989, f.detectionProbability(0.9), 0.002);
        assertEquals(0.031, f.detectionProbability(0.5), 0.002);
    }

    // ── chặng 4a ──
    @Test
    void reputationIsExponentialMovingAverage() {
        DomainReputation r = new DomainReputation();
        assertEquals(0.5, r.reputation("a.vn"));
        r.observeQuality("a.vn", 1.0);
        assertEquals(0.55, r.reputation("a.vn"), 1e-9); // 0,9*0,5 + 0,1*1
        for (int i = 0; i < 200; i++) {
            r.observeQuality("a.vn", 1.0);
        }
        assertTrue(r.reputation("a.vn") > 0.99);
    }

    @Test
    void revisitIntervalShrinksWithVolatility() {
        DomainReputation r = new DomainReputation();
        assertEquals(720, r.revisitIntervalHours("calm.vn"));
        for (int i = 0; i < 100; i++) {
            r.observeChange("busy.vn", true);
        }
        assertTrue(r.revisitIntervalHours("busy.vn") < 100);
        assertTrue(r.revisitIntervalHours("busy.vn") >= DomainReputation.T_MIN_HOURS);
    }

    // ── chặng 6 ──
    @Test
    void guardBlocksTrapsAndEnforcesBudget() {
        HostGuard g = new HostGuard(100, new DomainReputation());
        assertEquals(HostGuard.Verdict.TOO_LONG, g.admit("https://a.vn/" + "x".repeat(400), "a.vn"));
        assertEquals(HostGuard.Verdict.TOO_MANY_PARAMS, g.admit("https://a.vn/p?a=1&b=2&c=3&d=4&e=5&f=6", "a.vn"));
        assertEquals(HostGuard.Verdict.REPEATED_SEGMENT, g.admit("https://a.vn/a/b/a/b/a/b", "a.vn"));
        assertEquals(HostGuard.Verdict.TOO_DEEP, g.admit("https://a.vn/" + "s/".repeat(14) + "x", "a.vn"));
        // đoạn số lặp (ngày tháng) là bình thường
        assertEquals(HostGuard.Verdict.OK, g.admit("https://a.vn/2026/11/21/tin-1", "a.vn"));
        assertEquals(4, g.totalRejected());
    }

    @Test
    void hostBudgetScalesWithReputation() {
        DomainReputation rep = new DomainReputation();
        for (int i = 0; i < 300; i++) {
            rep.observeQuality("good.vn", 1.0);
            rep.observeQuality("bad.vn", 0.0);
        }
        HostGuard g = new HostGuard(100, rep);
        int good = 0;
        int bad = 0;
        for (int i = 0; i < 300; i++) {
            if (g.admit("https://good.vn/bai-viet-so-" + i, "good.vn") == HostGuard.Verdict.OK) {
                good++;
            }
            if (g.admit("https://bad.vn/bai-viet-so-" + i, "bad.vn") == HostGuard.Verdict.OK) {
                bad++;
            }
        }
        assertTrue(good > 140 && good <= 150, "good=" + good);
        assertTrue(bad >= 50 && bad < 60, "bad=" + bad);
    }

    // ── chặng 8 ──
    @Test
    void recrawlSchedulerOrdersByDueTimeAndAdaptsInterval() {
        DomainReputation rep = new DomainReputation();
        RecrawlScheduler sch = new RecrawlScheduler(rep);
        MinHasher h = new MinHasher(64);
        long[] v1 = h.signature(prose(500, "a"));
        long[] v2 = h.signature(prose(500, "z"));
        long t0 = 0;
        sch.register("https://a.vn/1", "a.vn", v1, t0);
        assertEquals(720, sch.intervalHours("https://a.vn/1"));
        assertNull(sch.pollDue(t0 + 1));

        assertFalse(sch.observe("https://a.vn/1", v1, t0)); // không đổi -> giữ trần 720 h
        assertEquals(720, sch.intervalHours("https://a.vn/1"));
        assertTrue(sch.observe("https://a.vn/1", v2, t0)); // đổi thật -> chia đôi
        assertEquals(360, sch.intervalHours("https://a.vn/1"));
        assertTrue(rep.volatility("a.vn") > 0);

        // Mục cũ (720 h) còn nằm trong heap nhưng phải bị bỏ qua khi lấy ra.
        assertNull(sch.pollDue(t0 + 359L * 3_600_000L));
        assertNotNull(sch.pollDue(t0 + 361L * 3_600_000L));
        assertNull(sch.pollDue(t0 + 800L * 3_600_000L), "chỉ trả một lần cho mỗi lịch");
    }

    // ── chặng 2 ──
    @Test
    void parentQualityAndIndexBonusMoveTheScore() {
        PriorityModel m = new PriorityModel();
        double fromGood = m.score(0.8, 0.9, PageType.CONTENT, 0.5, 1);
        double fromBad = m.score(0.8, 0.1, PageType.CONTENT, 0.5, 1);
        double fromIndex = m.score(0.8, 0.5, PageType.INDEX, 0.5, 1);
        double fromContent = m.score(0.8, 0.5, PageType.CONTENT, 0.5, 1);
        assertTrue(fromGood > fromBad + 0.25);
        assertEquals(PriorityModel.INDEX_BONUS, fromIndex - fromContent, 1e-9);
        assertTrue(m.score(0.8, 0.5, null, 0.5, 5) < m.score(0.8, 0.5, null, 0.5, 1));
    }

    @Test
    void qMinLowersScoreOnlyWhenNewParentIsWorse() {
        CrawlIntelligence intel = new CrawlIntelligence(1000);
        String url = "https://a.vn/bai-viet-dai-ve-kinh-te-123456.html";
        intel.record("https://a.vn/good", "a.vn",
                new CrawlIntelligence.Assessment(0.9, PageType.CONTENT, 800, new long[64]), 0);
        intel.record("https://a.vn/bad", "a.vn",
                new CrawlIntelligence.Assessment(0.05, PageType.OTHER, 20, new long[64]), 0);
        double first = intel.score(url, "a.vn", 2, "https://a.vn/good");
        assertNull(intel.rediscover(url, "a.vn", 2, "https://a.vn/good"), "cùng mẹ tốt: không hạ");
        Double lowered = intel.rediscover(url, "a.vn", 2, "https://a.vn/bad");
        assertNotNull(lowered);
        assertTrue(lowered < first);
        intel.onDequeue(url);
        assertNull(intel.rediscover(url, "a.vn", 2, "https://a.vn/bad"), "đã rời frontier");
    }
}
