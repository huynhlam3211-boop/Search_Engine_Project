package com.vnsearch.crawler.intel;

/**
 * <b>Chặng 3 - phân loại trang.</b> Sasazawa &amp; Sogawa (Hitachi, 2025) chứng
 * minh crawl theo loại trang hiệu quả hơn: bắt đầu từ trang INDEX để gom link
 * bài mới. Bài dùng GPT-4o để phân loại (F1 0,894 với tiêu đề + thân bài);
 * ở đây dùng luật hình thức, miễn phí và chạy trong vài micro-giây, để có
 * thể phân loại cho mọi trang tải về.
 *
 * <p>Luật: số liên kết ({@code L}) và số từ ({@code W}):
 * <ul>
 *   <li>INDEX khi {@code L >= 30} và {@code L / W >= 0,15}, hoặc {@code L >= 20}
 *       và {@code W < 150};</li>
 *   <li>CONTENT khi {@code W >= 150} và {@code L / W < 0,15};</li>
 *   <li>còn lại OTHER.</li>
 * </ul>
 */
public final class PageTypeClassifier {

    public PageType classify(int wordCount, int linkCount) {
        double ratio = (double) linkCount / Math.max(wordCount, 1);
        if ((linkCount >= 30 && ratio >= 0.15) || (linkCount >= 20 && wordCount < 150)) {
            return PageType.INDEX;
        }
        if (wordCount >= 150 && ratio < 0.15) {
            return PageType.CONTENT;
        }
        return PageType.OTHER;
    }
}
