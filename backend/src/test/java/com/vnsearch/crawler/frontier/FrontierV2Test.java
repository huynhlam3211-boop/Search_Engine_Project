package com.vnsearch.crawler.frontier;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

import org.junit.jupiter.api.Test;

/** Kiểm thử phần frontier của v2: hạ mức lười (QMin), xếp mức theo điểm, giãn cách theo host. */
class FrontierV2Test {

    private static CrawlTask t(String url) {
        return new CrawlTask(url, "a.com", 1);
    }

    @Test
    void demotedUrlIsServedAfterTheLevelItWasMovedBelow() {
        FrontQueues q = new FrontQueues(3, new StrictPrioritySelector());
        q.add(t("https://a.com/x"), 0);
        q.add(t("https://a.com/y"), 1);
        assertTrue(q.demote("https://a.com/x", 2));

        assertEquals("https://a.com/y", q.poll().url());
        assertEquals("https://a.com/x", q.poll().url());
        assertNull(q.poll());
        assertEquals(0, q.size());
    }

    @Test
    void demoteIgnoresUnknownUrlsAndNeverPromotes() {
        FrontQueues q = new FrontQueues(3, new StrictPrioritySelector());
        assertFalse(q.demote("https://a.com/none", 2));
        q.add(t("https://a.com/z"), 2);
        q.add(t("https://a.com/w"), 1);
        q.demote("https://a.com/z", 0); // "hạ" lên cao hơn: phải bị bỏ qua
        assertEquals("https://a.com/w", q.poll().url());
        assertEquals("https://a.com/z", q.poll().url());
    }

    @Test
    void sizesStayConsistentAfterDemotion() {
        FrontQueues q = new FrontQueues(3, new StrictPrioritySelector());
        for (int i = 0; i < 5; i++) {
            q.add(t("https://a.com/" + i), 0);
        }
        q.demote("https://a.com/0", 2);
        q.demote("https://a.com/1", 1);
        assertEquals(5, q.size());
        int n = 0;
        while (q.poll() != null) {
            n++;
        }
        assertEquals(5, n);
        assertEquals(0, q.sizeOfLevel(0) + q.sizeOfLevel(1) + q.sizeOfLevel(2));
    }

    @Test
    void qualityPrioritizerMapsScoreToLevelAndFallsBackToLegacy() {
        QualityPrioritizer p = new QualityPrioritizer();
        assertEquals(5, p.levels());
        assertEquals(0, p.levelOf("u", "a.vn", 1, 1, 0.9));
        assertEquals(2, p.levelOf("u", "a.vn", 1, 1, 0.45));
        assertEquals(4, p.levelOf("u", "a.vn", 1, 1, 0.1));
        assertEquals(new DefaultPrioritizer().levelOf("u", "a.com", 2, 0),
                p.levelOf("u", "a.com", 2, 0));
    }

    @Test
    void frontierOrdersByScoreAndDemotesOnRediscovery() {
        UrlFrontier f = new UrlFrontier(100, new QualityPrioritizer(), new StrictPrioritySelector(), 8);
        f.addUrl("https://h1.com/low", 1, 1, 0.1);
        f.addUrl("https://h2.com/high", 1, 1, 0.9);
        f.addUrl("https://h3.com/mid", 1, 1, 0.55);
        assertTrue(f.demoteIfLower("https://h2.com/high", 1, 0.05));

        assertEquals("https://h3.com/mid", f.nextUrl().url());
    }

    @Test
    void hostDelayNeverDropsBelowBaseline() {
        UrlFrontier f = new UrlFrontier();
        assertEquals(UrlFrontier.POLITENESS_DELAY_MS, f.hostDelay("a.com"));
        f.setHostDelay("a.com", 100);
        assertEquals(UrlFrontier.POLITENESS_DELAY_MS, f.hostDelay("a.com"));
        f.setHostDelay("a.com", 7000);
        assertEquals(7000, f.hostDelay("a.com"));
    }
}
