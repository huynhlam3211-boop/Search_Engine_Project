package com.vnsearch.crawler.intel;

/**
 * Ước lượng chất lượng của một trang SAU khi tải, trong [0, 1].
 *
 * <p>Là điểm cắm của hướng "ưu tiên theo chất lượng nội dung" (CRAW4LLM,
 * Yu et al., arXiv:2502.13347 v3, 06/2025; Pezzuti et al., ICTIR 2025,
 * arXiv:2506.16146). Hai bài dùng mô hình thần kinh (fastText của DCLM,
 * QT5-Small); lớp {@link HeuristicQualityEstimator} là bản không cần mô hình,
 * và có thể thay bằng bản thần kinh mà không động tới phần còn lại.
 *
 * <p>Cài đặt phải thread-safe và rẻ: gọi một lần cho mỗi trang tải về.
 */
public interface QualityEstimator {

    /**
     * @param title     tiêu đề, có thể rỗng
     * @param bodyText  văn bản thuần đã bóc
     * @param linkCount số liên kết &lt;a href&gt; trong trang
     */
    double estimate(String title, String bodyText, int linkCount);
}
