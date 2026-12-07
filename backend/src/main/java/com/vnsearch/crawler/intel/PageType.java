package com.vnsearch.crawler.intel;

/** Loại trang theo Sasazawa &amp; Sogawa (arXiv:2505.06972). */
public enum PageType {
    /** Trang trung tâm, nhiều liên kết tới bài khác: trang chủ, chuyên mục, danh sách. */
    INDEX,
    /** Trang nội dung: bài báo, bài viết. */
    CONTENT,
    /** Không rõ (lỗi, trang đăng nhập, trang quá ngắn). */
    OTHER
}
