package com.vnsearch.crawler.intel;

import com.vnsearch.datastructure.BloomFilter;

/**
 * <b>Chặng 5 - lọc trang gần trùng bằng MinHash-LSH-Bloom.</b> Cài đặt ý
 * tưởng của <i>LSHBloom</i> (Khan et al., PVLDB, arXiv:2411.04257): LSH cổ
 * điển giữ mỗi dải (band) trong một bảng băm, tốn bộ nhớ ~ số tài liệu; LSHBloom
 * thay bảng đó bằng một Bloom Filter cho mỗi dải, bộ nhớ ~ hằng số bit trên
 * tài liệu, đổi lại một xác suất dương tính giả có chặn trên.
 *
 * <p><b>Cách hoạt động.</b> Chữ ký MinHash {@code n = bands * rows} giá trị
 * chia thành {@code bands} dải, mỗi dải {@code rows} giá trị liền nhau. Mỗi
 * dải được băm thành một khoá; khoá nào có trong Bloom Filter của dải đó thì
 * thân bài "khớp" với một trang đã thấy. Hai trang Jaccard {@code s} khớp với
 * xác suất {@code 1 - (1 - s^rows)^bands}; ngưỡng xấp xỉ
 * {@code (1/bands)^(1/rows)}. Mặc định 8 dải x 8 hàng: ngưỡng ~ 0,77, bắt
 * 98,9% cặp có s = 0,9 và 3,1% cặp có s = 0,5.
 *
 * <p><b>Vì sao còn kiểm tra tiêu đề.</b> Thân bài lấy từ HTML thường chứa
 * menu, chân trang, khung phát podcast: hai bài khác nhau cùng host có thể
 * khớp thân bài tới 100%. Đo trên kho 10.030 trang: chỉ 150 trong 1.142 trang
 * khớp thân bài là có tiêu đề giống hệt trang đã thấy. Nên một trang chỉ bị
 * coi là gần trùng khi KHỚP CẢ HAI: thân bài (8 dải x 8 hàng) và tiêu đề (4 dải
 * x 3 hàng trên từ đơn, ngưỡng ~ 0,63), mỗi phần có Bloom Filter riêng. Tiêu
 * đề rỗng không bao giờ khớp, để không vứt nhầm.
 *
 * <p>Đặt SAU {@code ContentSeenFilter} (SHA-256, bắt trùng tuyệt đối) vì rẻ
 * hơn nhiều. Thread-safe bằng khoá; {@link BloomFilter} không an toàn đa luồng.
 */
public final class NearDuplicateFilter {

    public static final int DEFAULT_BANDS = 8;
    public static final int DEFAULT_ROWS = 8;
    public static final int TITLE_BANDS = 4;
    public static final int TITLE_ROWS = 3;

    private final MinHasher hasher;
    private final MinHasher titleHasher;
    private final int bands;
    private final int rows;
    private final BloomFilter[] filters;
    private final BloomFilter[] titleFilters;
    private long checked;
    private long duplicates;
    private long bodyOnlyMatches;

    public NearDuplicateFilter(int expectedDocs) {
        this(expectedDocs, DEFAULT_BANDS, DEFAULT_ROWS, 1e-6);
    }

    public NearDuplicateFilter(int expectedDocs, int bands, int rows, double perBandFpr) {
        if (bands <= 0 || rows <= 0) {
            throw new IllegalArgumentException("bands và rows phải > 0");
        }
        this.bands = bands;
        this.rows = rows;
        this.hasher = new MinHasher(bands * rows);
        this.titleHasher = new MinHasher(TITLE_BANDS * TITLE_ROWS);
        this.filters = new BloomFilter[bands];
        for (int i = 0; i < bands; i++) {
            filters[i] = new BloomFilter(Math.max(expectedDocs, 1), perBandFpr);
        }
        this.titleFilters = new BloomFilter[TITLE_BANDS];
        for (int i = 0; i < TITLE_BANDS; i++) {
            titleFilters[i] = new BloomFilter(Math.max(expectedDocs, 1), perBandFpr);
        }
    }

    public MinHasher hasher() {
        return hasher;
    }

    /** Chữ ký tiêu đề (từ đơn) dùng với {@link #seenBefore(long[], long[])}. */
    public long[] titleSignature(String title) {
        return titleHasher.signature(title, 1);
    }

    /** Chỉ so thân bài (không kiểm tra tiêu đề); dùng cho thử nghiệm LSHBloom thuần. */
    public boolean seenBefore(long[] signature) {
        return seenBefore(signature, null);
    }

    /**
     * Kiểm tra rồi ghi nhận. Trả về {@code true} nếu trang này gần trùng với
     * một trang đã thấy; trang gần trùng KHÔNG được ghi vào bộ lọc (để bộ lọc
     * chỉ giữ đại diện của mỗi nhóm trùng).
     *
     * @param signature      chữ ký thân bài từ {@link #hasher()}
     * @param titleSignature chữ ký tiêu đề, hoặc {@code null} để bỏ kiểm tra tiêu đề
     */
    public synchronized boolean seenBefore(long[] signature, long[] titleSignature) {
        checked++;
        String[] keys = new String[bands];
        boolean bodyHit = false;
        for (int b = 0; b < bands; b++) {
            long h = 17;
            for (int r = 0; r < rows; r++) {
                h = MinHasher.mix(h * 31 + signature[b * rows + r]);
            }
            keys[b] = Long.toHexString(h);
            if (filters[b].mightContain(keys[b])) {
                bodyHit = true;
            }
        }

        boolean titleUsable = titleSignature != null && !MinHasher.isEmpty(titleSignature);
        String[] titleKeys = new String[TITLE_BANDS];
        boolean titleHit = false;
        if (titleUsable) {
            for (int b = 0; b < TITLE_BANDS; b++) {
                long h = 29;
                for (int r = 0; r < TITLE_ROWS; r++) {
                    h = MinHasher.mix(h * 31 + titleSignature[b * TITLE_ROWS + r]);
                }
                titleKeys[b] = Long.toHexString(h);
                if (titleFilters[b].mightContain(titleKeys[b])) {
                    titleHit = true;
                }
            }
        }

        boolean dup = bodyHit && (titleSignature == null || titleHit);
        if (bodyHit && !dup) {
            bodyOnlyMatches++;
        }
        if (dup) {
            duplicates++;
            return true;
        }
        for (int b = 0; b < bands; b++) {
            filters[b].add(keys[b]);
        }
        if (titleUsable) {
            for (int b = 0; b < TITLE_BANDS; b++) {
                titleFilters[b].add(titleKeys[b]);
            }
        }
        return false;
    }

    /** Xác suất bắt được một cặp có độ tương tự Jaccard {@code s} (lý thuyết, bỏ qua dương tính giả). */
    public double detectionProbability(double s) {
        return 1.0 - Math.pow(1.0 - Math.pow(s, rows), bands);
    }

    /** Như {@link #detectionProbability} cho tiêu đề. */
    public double titleDetectionProbability(double s) {
        return 1.0 - Math.pow(1.0 - Math.pow(s, TITLE_ROWS), TITLE_BANDS);
    }

    /** Bộ nhớ của các Bloom Filter, tính bằng byte. */
    public long memoryBytes() {
        long bits = 0;
        for (BloomFilter f : filters) {
            bits += f.getNumBits();
        }
        for (BloomFilter f : titleFilters) {
            bits += f.getNumBits();
        }
        return bits / 8;
    }

    public synchronized long checked() {
        return checked;
    }

    public synchronized long duplicates() {
        return duplicates;
    }

    /** Số trang khớp thân bài nhưng KHÁC tiêu đề, được giữ lại. */
    public synchronized long bodyOnlyMatches() {
        return bodyOnlyMatches;
    }
}
