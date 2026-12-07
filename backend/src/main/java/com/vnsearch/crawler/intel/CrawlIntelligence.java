package com.vnsearch.crawler.intel;

import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.atomic.AtomicLong;

/**
 * Mặt tiền của cụm "thông minh" của CocCoc Crawl v2: một đối tượng mà
 * {@code CrawlerService} giữ, gom chín chặng thành bốn hành động theo đúng
 * vòng đời của một URL.
 *
 * <pre>
 *  1. KHÁM PHÁ    admit()      HostGuard: bẫy nhện + ngân sách host         (chặng 6)
 *                 score()      UrlFeatureScorer + PriorityModel (QFirst)     (chặng 1, 2)
 *                 rediscover() QMin: hạ điểm khi gặp lại từ mẹ kém           (chặng 2)
 *  2. TẢI         onDequeue()  rời frontier
 *  3. ĐÁNH GIÁ    assess()     HeuristicQualityEstimator + PageTypeClassifier + MinHash (chặng 3)
 *                 isNearDuplicate()  LSH-Bloom                               (chặng 5)
 *  4. GHI NHẬN    record()     DomainReputation (EMA) + RecrawlScheduler     (chặng 4, 8)
 * </pre>
 * Mọi trạng thái nằm trong các bản đồ đồng thời; một phiên crawl có đúng
 * một {@code CrawlIntelligence}.
 */
public final class CrawlIntelligence {

    /** Kết quả đánh giá một trang vừa tải. */
    public record Assessment(double quality, PageType type, int words, long[] signature,
                             long[] titleSignature) {

        public Assessment(double quality, PageType type, int words, long[] signature) {
            this(quality, type, words, signature, null);
        }
    }

    private final UrlFeatureScorer urlScorer = new UrlFeatureScorer();
    private final QualityEstimator qualityEstimator;
    private final PageTypeClassifier typeClassifier = new PageTypeClassifier();
    private final PriorityModel model = new PriorityModel();
    private final DomainReputation reputation = new DomainReputation();
    private final HostGuard guard;
    private final NearDuplicateFilter nearDup;
    private final RecrawlScheduler recrawl;

    /** URL đã tải -> chất lượng, loại: dữ liệu để lan truyền sang các liên kết con. */
    private final Map<String, Double> pageQuality = new ConcurrentHashMap<>();
    private final Map<String, PageType> pageType = new ConcurrentHashMap<>();
    /** URL đang chờ trong frontier -> điểm đã gán (cần cho QMin). */
    private final Map<String, Double> pendingScore = new ConcurrentHashMap<>();

    /**
     * Vứt trang gần trùng hay chỉ đánh dấu. Mặc định CHỈ ĐÁNH DẤU: kiểm tra mẫu
     * trên kho 10.030 trang cho thấy phần lớn trang khớp là trang mẫu hoặc
     * chuyên mục, và một phần là bài khác nhau cùng khung trang (xem báo cáo
     * mục 2.4), nên vứt sẽ mất bài thật.
     */
    private volatile boolean dropNearDuplicates = false;

    private final AtomicLong scored = new AtomicLong();
    private final AtomicLong demoted = new AtomicLong();
    private final AtomicLong nearDuplicates = new AtomicLong();

    public CrawlIntelligence(int maxPages) {
        this(maxPages, new HeuristicQualityEstimator());
    }

    public CrawlIntelligence(int maxPages, QualityEstimator estimator) {
        this.qualityEstimator = estimator;
        this.guard = new HostGuard(Math.max(100, maxPages / 4), reputation);
        this.nearDup = new NearDuplicateFilter(Math.max(1000, maxPages));
        this.recrawl = new RecrawlScheduler(reputation);
    }

    // ── 1. KHÁM PHÁ ───────────────────────────────────────────────────────

    public HostGuard.Verdict admit(String url, String host) {
        return guard.admit(url, host);
    }

    /** Điểm ưu tiên cho một URL mới; ghi nhớ để QMin so sánh về sau. */
    public double score(String url, String host, int depth, String parentUrl) {
        double s = compute(url, host, depth, parentUrl);
        pendingScore.put(url, s);
        scored.incrementAndGet();
        return s;
    }

    /**
     * QMin: URL đang chờ lại được một mẹ khác trỏ tới.
     *
     * @return điểm mới nếu thấp hơn điểm cũ (cần hạ mức), ngược lại {@code null}
     */
    public Double rediscover(String url, String host, int depth, String parentUrl) {
        Double old = pendingScore.get(url);
        if (old == null) {
            return null;
        }
        double candidate = compute(url, host, depth, parentUrl);
        if (candidate < old) {
            pendingScore.put(url, candidate);
            demoted.incrementAndGet();
            return candidate;
        }
        return null;
    }

    private double compute(String url, String host, int depth, String parentUrl) {
        Double pq = parentUrl == null ? null : pageQuality.get(parentUrl);
        PageType pt = parentUrl == null ? null : pageType.get(parentUrl);
        return model.score(urlScorer.score(url), pq, pt, reputation.reputation(host), depth);
    }

    // ── 2. TẢI ────────────────────────────────────────────────────────────

    public void onDequeue(String url) {
        pendingScore.remove(url);
    }

    // ── 3. ĐÁNH GIÁ ───────────────────────────────────────────────────────

    public Assessment assess(String title, String body, int linkCount) {
        int words = body == null || body.isBlank() ? 0 : body.trim().split("\s+").length;
        double q = qualityEstimator.estimate(title, body, linkCount);
        PageType t = typeClassifier.classify(words, linkCount);
        return new Assessment(q, t, words, nearDup.hasher().signature(body),
                nearDup.titleSignature(title));
    }

    public boolean isNearDuplicate(Assessment a) {
        boolean dup = nearDup.seenBefore(a.signature(), a.titleSignature());
        if (dup) {
            nearDuplicates.incrementAndGet();
        }
        return dup;
    }

    // ── 4. GHI NHẬN ───────────────────────────────────────────────────────

    public void record(String url, String host, Assessment a, long nowMs) {
        pageQuality.put(url, a.quality());
        pageType.put(url, a.type());
        reputation.observeQuality(host, a.quality());
        recrawl.register(url, host, a.signature(), nowMs);
    }

    public CrawlIntelligence dropNearDuplicates(boolean drop) {
        this.dropNearDuplicates = drop;
        return this;
    }

    public boolean dropsNearDuplicates() {
        return dropNearDuplicates;
    }

    public DomainReputation reputation() {
        return reputation;
    }

    public RecrawlScheduler recrawl() {
        return recrawl;
    }

    public HostGuard guard() {
        return guard;
    }

    public NearDuplicateFilter nearDuplicateFilter() {
        return nearDup;
    }

    public String summary() {
        return "Intel{scored=" + scored.get() + ", qminDemoted=" + demoted.get()
                + ", nearDup=" + nearDuplicates.get() + ", guardRejected=" + guard.totalRejected()
                + ", hosts=" + reputation.hostCount() + ", recrawlTracked=" + recrawl.tracked()
                + ", lshBloomKB=" + nearDup.memoryBytes() / 1024 + "}";
    }
}
