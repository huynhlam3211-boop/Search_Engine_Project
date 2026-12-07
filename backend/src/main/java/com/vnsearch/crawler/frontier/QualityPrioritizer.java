package com.vnsearch.crawler.frontier;

/**
 * Bộ xếp mức dựa trên điểm chất lượng ước lượng ({@code crawler.intel}),
 * thay cho luật "độ sâu + .vn + backlink" của {@link DefaultPrioritizer}.
 *
 * <p>Điểm trong [0, 1] chia thành 5 mức bằng bốn ngưỡng 0,60 / 0,50 / 0,42 /
 * 0,35; mức 0 là ưu tiên cao nhất. Các ngưỡng đặt tay, KHÔNG được tinh chỉnh
 * để cân bằng các mức: với điểm URL của 10.030 trang trong kho, độ sâu 1 và
 * trang mẹ trung tính, số URL rơi vào mức 0..4 là 5.112 / 1.922 / 2.648 / 325 /
 * 23, tức mức 0 chiếm một nửa. Với đường gọi cũ không có điểm, lùi về luật cũ.
 */
public final class QualityPrioritizer implements Prioritizer {

    private static final double[] THRESHOLDS = {0.60, 0.50, 0.42, 0.35};

    private final DefaultPrioritizer legacy = new DefaultPrioritizer();

    @Override
    public int levels() {
        return THRESHOLDS.length + 1;
    }

    @Override
    public int levelOf(String url, String host, int depth, int knownBacklinks) {
        return legacy.levelOf(url, host, depth, knownBacklinks);
    }

    @Override
    public int levelOf(String url, String host, int depth, int knownBacklinks, double score) {
        for (int i = 0; i < THRESHOLDS.length; i++) {
            if (score >= THRESHOLDS[i]) {
                return i;
            }
        }
        return THRESHOLDS.length;
    }
}
