package com.vnsearch.crawler.intel;

import java.util.HashSet;
import java.util.Set;

/**
 * Bộ ước lượng chất lượng bằng đặc trưng văn bản, không cần mô hình.
 *
 * <p>Năm tín hiệu, mỗi cái trong [0, 1], gộp có trọng số:
 * <ul>
 *   <li><b>Độ dài</b>: {@code ln(1+từ) / ln(1+600)}, bão hoà ở 600 từ.</li>
 *   <li><b>Mật độ liên kết</b>: trang toàn menu/danh sách có liên kết gần bằng số
 *       từ; phạt khi {@code liên kết / từ} lớn.</li>
 *   <li><b>Độ đa dạng từ</b>: tỉ lệ từ khác nhau trên 800 từ đầu; văn bản lặp
 *       (chân trang, spam từ khoá) thấp.</li>
 *   <li><b>Tính câu</b>: tỉ lệ từ kết thúc bằng dấu câu; văn xuôi có câu, danh
 *       sách tiêu đề thì không.</li>
 *   <li><b>Tiêu đề</b>: có tiêu đề đủ dài.</li>
 * </ul>
 * Đây là phiên bản thay thế rẻ cho bộ ước lượng thần kinh, nên giả định kèm
 * theo là chất lượng văn bản tương quan với các đặc trưng hình thức này.
 */
public final class HeuristicQualityEstimator implements QualityEstimator {

    private static final double W_LENGTH = 0.35;
    private static final double W_LINKS = 0.25;
    private static final double W_DIVERSITY = 0.15;
    private static final double W_SENTENCES = 0.15;
    private static final double W_TITLE = 0.10;

    @Override
    public double estimate(String title, String bodyText, int linkCount) {
        if (bodyText == null || bodyText.isBlank()) {
            return 0.0;
        }
        String[] tokens = bodyText.trim().split("\\s+");
        int words = tokens.length;

        double length = Math.min(1.0, Math.log1p(words) / Math.log1p(600));

        double linkDensity = (double) linkCount / Math.max(words, 1);
        double links = 1.0 - Math.min(1.0, linkDensity / 0.5);

        int sample = Math.min(words, 800);
        Set<String> distinct = new HashSet<>();
        int sentenceEnds = 0;
        for (int i = 0; i < sample; i++) {
            String t = tokens[i];
            distinct.add(t.toLowerCase());
            char last = t.charAt(t.length() - 1);
            if (last == '.' || last == '!' || last == '?' || last == 0x2026) {
                sentenceEnds++;
            }
        }
        double diversity = Math.min(1.0, ((double) distinct.size() / sample) / 0.5);
        double sentences = Math.min(1.0, ((double) sentenceEnds / sample) / 0.04);

        double titleScore = title == null ? 0.0 : Math.min(1.0, title.trim().length() / 25.0);

        return clamp(W_LENGTH * length + W_LINKS * links + W_DIVERSITY * diversity
                + W_SENTENCES * sentences + W_TITLE * titleScore);
    }

    private static double clamp(double v) {
        return Math.max(0.0, Math.min(1.0, v));
    }
}
