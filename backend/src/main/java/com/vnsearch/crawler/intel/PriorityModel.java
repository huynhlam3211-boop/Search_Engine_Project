package com.vnsearch.crawler.intel;

/**
 * <b>Chặng 2 - hợp nhất tín hiệu thành điểm ưu tiên của một URL chưa tải.</b>
 *
 * <pre>
 *   s(u) = 0,40 * urlScore(u)          // chặng 1, chỉ nhìn chuỗi URL
 *        + 0,35 * q(parent)            // lan truyền chất lượng, QFirst
 *        + 0,25 * reputation(host)     // chặng 4a
 *        + 0,08 * [parent là INDEX và URL giống bài]
 *        - 0,03 * depth
 * </pre>
 * Số hạng {@code q(parent)} là ý của Pezzuti et al. (arXiv:2506.16146): trang
 * chất lượng tương tự nhau hay trỏ tới nhau, nên chất lượng của trang mẹ là
 * ước lượng thay cho chất lượng chưa biết của trang con. Thưởng 0,08 theo
 * Sasazawa &amp; Sogawa (arXiv:2505.06972): bài mới được tìm thấy qua trang
 * INDEX.
 *
 * <p><b>QMin.</b> Khi một URL đang chờ lại được trang mẹ khác trỏ tới, điểm
 * mới là {@code min(điểm cũ, điểm tính theo mẹ mới)}: nếu có một mẹ kém chất
 * lượng thì con nhiều khả năng cũng kém (Pezzuti et al. không đề xuất QMax
 * vì ước lượng thần kinh phát hiện trang kém tốt hơn trang tốt).
 *
 * <p>Trọng số đặt tay, không tinh chỉnh trên dữ liệu đánh giá.
 */
public final class PriorityModel {

    public static final double W_URL = 0.40;
    public static final double W_PARENT = 0.35;
    public static final double W_HOST = 0.25;
    public static final double INDEX_BONUS = 0.08;
    public static final double DEPTH_PENALTY = 0.03;

    /**
     * @param urlScore      điểm {@link UrlFeatureScorer}
     * @param parentQuality chất lượng trang mẹ, hoặc {@code null} nếu chưa biết
     * @param parentType    loại trang mẹ, hoặc {@code null}
     * @param hostReputation uy tín host đích
     */
    public double score(double urlScore, Double parentQuality, PageType parentType,
                        double hostReputation, int depth) {
        double q = parentQuality == null ? 0.5 : parentQuality;
        double s = W_URL * urlScore + W_PARENT * q + W_HOST * hostReputation;
        if (parentType == PageType.INDEX && urlScore >= 0.6) {
            s += INDEX_BONUS;
        }
        s -= DEPTH_PENALTY * depth;
        return Math.max(0.0, Math.min(1.0, s));
    }
}
