package com.vnsearch.crawler.intel;

import java.net.URI;
import java.util.Locale;

/**
 * <b>Chặng 1 - chấm điểm URL trước khi tải.</b> Chỉ nhìn chuỗi URL, không chạm
 * mạng, nên gọi được cho mọi liên kết bóc ra.
 *
 * <p>Theo Garapati &amp; Alam (JCDL 2025, arXiv:2611.27743): điểm là tổng có
 * trọng số của các đặc trưng cấu trúc, từ vựng và đuôi domain,
 * {@code S(u) = sigmoid(b + sum w_i * I(feature_i))}. Bài báo huấn luyện
 * LightGBM trên 42 đặc trưng với nhãn yếu từ chính luật heuristic này; ở đây
 * ta dùng luôn dạng heuristic (không cần dữ liệu huấn luyện) và hiệu chỉnh
 * trọng số cho báo điện tử tiếng Việt.
 *
 * <p>Kết quả nằm trong (0, 1); 0,5 là trung tính.
 */
public final class UrlFeatureScorer {

    private static final double BIAS = -0.2;

    /** Đoạn đường dẫn thường là trang danh sách, tìm kiếm, tiện ích: ít nội dung. */
    private static final String[] LOW_VALUE_TOKENS = {
            "/tag/", "/tags/", "/tu-khoa/", "/search", "/tim-kiem", "/page/", "/trang-",
            "/login", "/dang-nhap", "/dang-ky", "/register", "/feed", "/rss", "/amp",
            "/print", "/comment", "/binh-luan", "/author/", "/lien-he", "/contact",
            "/cart", "/gio-hang", "/wp-json", "/xmlrpc", "/share", "/embed", "/sitemap"
    };

    private static final String[] BAD_TLDS = {".tk", ".xyz", ".top", ".click", ".loan", ".gq", ".ml"};

    public double score(String url) {
        return sigmoid(BIAS + rawSum(url));
    }

    /** Tổng trọng số trước khi nén; tách ra để kiểm thử từng đặc trưng. */
    double rawSum(String url) {
        if (url == null || url.isBlank()) {
            return -4;
        }
        URI uri;
        try {
            uri = URI.create(url);
        } catch (IllegalArgumentException e) {
            return -4;
        }
        String host = uri.getHost() == null ? "" : uri.getHost().toLowerCase(Locale.ROOT);
        String path = uri.getRawPath() == null ? "" : uri.getRawPath();
        String query = uri.getRawQuery();
        String lowerPath = path.toLowerCase(Locale.ROOT);
        double sum = 0;

        // ── Cấu trúc ──
        int len = url.length();
        if (len > 200) {
            sum -= 2.0;
        } else if (len > 120) {
            sum -= 1.0;
        }
        if (query != null) {
            int params = query.split("&").length;
            sum -= params >= 3 ? 1.6 : 0.6;
        }
        String[] segments = path.isEmpty() ? new String[0] : path.substring(1).split("/");
        if (segments.length > 6) {
            sum -= 0.8;
        }
        if (host.chars().filter(c -> c == '.').count() >= 4) {
            sum -= 0.6;
        }

        // ── Từ vựng ──
        if (entropy(path) > 4.3) {
            sum -= 0.7;
        }
        if (digitRatio(path) > 0.4) {
            sum -= 0.5;
        }
        int hits = 0;
        for (String token : LOW_VALUE_TOKENS) {
            if (lowerPath.contains(token)) {
                hits++;
            }
        }
        sum -= Math.min(2.4, 1.4 * hits);

        // ── Dấu hiệu bài viết ──
        if (segments.length > 0) {
            String last = segments[segments.length - 1];
            int words = last.split("-").length;
            if (words >= 4 && last.chars().filter(Character::isLetter).count() >= 12) {
                sum += 1.5; // slug dài kiểu "thu-tai-iq-di-chuyen-que-diem"
            } else if (words == 1 && segments.length == 1 && !last.contains(".")) {
                sum -= 0.3; // chuyên mục cấp 1: "/the-thao"
            }
            if (last.matches(".*\\d{5,}\\.(htm|html|chn|ldo|html5)$")) {
                sum += 1.0; // mã bài số dài + đuôi tĩnh
            }
        }
        if (lowerPath.matches(".*/20\\d\\d/\\d\\d?/\\d\\d?/.*")) {
            sum += 0.6;
        }

        // ── Đuôi domain ──
        if (host.endsWith(".gov.vn") || host.endsWith(".edu.vn")) {
            sum += 0.7;
        } else if (host.endsWith(".vn")) {
            sum += 0.4;
        }
        for (String tld : BAD_TLDS) {
            if (host.endsWith(tld)) {
                sum -= 1.5;
                break;
            }
        }
        return sum;
    }

    static double entropy(String s) {
        if (s == null || s.isEmpty()) {
            return 0;
        }
        int[] freq = new int[128];
        int n = 0;
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (c < 128) {
                freq[c]++;
                n++;
            }
        }
        double h = 0;
        for (int f : freq) {
            if (f > 0) {
                double p = (double) f / n;
                h -= p * Math.log(p) / Math.log(2);
            }
        }
        return h;
    }

    static double digitRatio(String s) {
        if (s == null || s.isEmpty()) {
            return 0;
        }
        long digits = s.chars().filter(Character::isDigit).count();
        return (double) digits / s.length();
    }

    static double sigmoid(double x) {
        return 1.0 / (1.0 + Math.exp(-x));
    }
}
