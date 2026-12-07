package com.vnsearch.crawler.intel;

import java.net.URI;
import java.util.HashMap;
import java.util.HashSet;
import java.util.Map;
import java.util.Set;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.atomic.AtomicInteger;
import java.util.concurrent.atomic.AtomicLong;

/**
 * <b>Chặng 6 - chặn bẫy nhện và ngân sách theo host.</b> Độ sâu tối đa 3 của
 * crawler cũ không chặn được bẫy kiểu lịch vô tận ({@code /2031/01/..}),
 * tham số phiên ({@code ?sid=...}) hay đường dẫn lặp ({@code /a/b/a/b/a/b}).
 *
 * <p>Bốn luật rẻ trên chuỗi URL, rồi một ngân sách:
 * <ol>
 *   <li>URL dài quá {@value #MAX_URL_LENGTH} ký tự;</li>
 *   <li>quá {@value #MAX_QUERY_PARAMS} tham số truy vấn;</li>
 *   <li>quá {@value #MAX_SEGMENTS} đoạn đường dẫn;</li>
 *   <li>một đoạn đường dẫn lặp từ {@value #MAX_REPEAT} lần trở lên;</li>
 *   <li><b>ngân sách host</b>: số URL nhận vào từ một host không vượt
 *       {@code base * (0,5 + uy tín)}; host uy tín cao được cấp tới 1,5 lần,
 *       host kém bị siết còn một nửa. Nhờ vậy một host kém không nuốt cả
 *       phiên crawl.</li>
 * </ol>
 */
public final class HostGuard {

    public static final int MAX_URL_LENGTH = 300;
    public static final int MAX_QUERY_PARAMS = 5;
    public static final int MAX_SEGMENTS = 12;
    public static final int MAX_REPEAT = 3;

    public enum Verdict { OK, TOO_LONG, TOO_MANY_PARAMS, TOO_DEEP, REPEATED_SEGMENT, HOST_BUDGET }

    private final int baseBudget;
    private final DomainReputation reputation;
    private final Map<String, AtomicInteger> admitted = new ConcurrentHashMap<>();
    private final Map<Verdict, AtomicLong> rejections = new ConcurrentHashMap<>();

    public HostGuard(int baseBudget, DomainReputation reputation) {
        if (baseBudget <= 0) {
            throw new IllegalArgumentException("baseBudget phải > 0");
        }
        this.baseBudget = baseBudget;
        this.reputation = reputation;
    }

    /** Kiểm tra và, nếu qua, ghi nhận một suất vào ngân sách của host. */
    public Verdict admit(String url, String host) {
        Verdict v = structural(url);
        if (v == Verdict.OK) {
            double rep = reputation == null ? DomainReputation.NEUTRAL : reputation.reputation(host);
            int budget = (int) Math.round(baseBudget * (0.5 + rep));
            AtomicInteger counter = admitted.computeIfAbsent(host, h -> new AtomicInteger());
            if (counter.incrementAndGet() > budget) {
                counter.decrementAndGet();
                v = Verdict.HOST_BUDGET;
            }
        }
        if (v != Verdict.OK) {
            rejections.computeIfAbsent(v, k -> new AtomicLong()).incrementAndGet();
        }
        return v;
    }

    static Verdict structural(String url) {
        if (url.length() > MAX_URL_LENGTH) {
            return Verdict.TOO_LONG;
        }
        URI uri;
        try {
            uri = URI.create(url);
        } catch (IllegalArgumentException e) {
            return Verdict.TOO_LONG;
        }
        String query = uri.getRawQuery();
        if (query != null && query.split("&").length > MAX_QUERY_PARAMS) {
            return Verdict.TOO_MANY_PARAMS;
        }
        String path = uri.getRawPath();
        if (path == null || path.length() <= 1) {
            return Verdict.OK;
        }
        String[] segs = path.substring(1).split("/");
        if (segs.length > MAX_SEGMENTS) {
            return Verdict.TOO_DEEP;
        }
        Map<String, Integer> count = new HashMap<>();
        Set<String> seen = new HashSet<>();
        for (String s : segs) {
            if (s.isEmpty() || s.matches("\\d+")) {
                continue; // đoạn số (ngày, id) lặp là bình thường
            }
            int c = count.merge(s, 1, Integer::sum);
            if (c >= MAX_REPEAT && seen.add(s)) {
                return Verdict.REPEATED_SEGMENT;
            }
        }
        return Verdict.OK;
    }

    public long rejected(Verdict v) {
        AtomicLong a = rejections.get(v);
        return a == null ? 0 : a.get();
    }

    public long totalRejected() {
        return rejections.values().stream().mapToLong(AtomicLong::get).sum();
    }

    public int admittedFor(String host) {
        AtomicInteger a = admitted.get(host);
        return a == null ? 0 : a.get();
    }
}
