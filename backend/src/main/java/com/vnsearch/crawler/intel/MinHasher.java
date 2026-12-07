package com.vnsearch.crawler.intel;

import java.util.Locale;

/**
 * Chữ ký MinHash của một văn bản: {@code n} giá trị nhỏ nhất của {@code n} hàm
 * băm trên tập "shingle" 3 từ liên tiếp. Xác suất hai chữ ký trùng ở một vị
 * trí bằng đúng độ tương tự Jaccard của hai tập shingle.
 *
 * <p>Hàm băm thứ {@code i} là {@code h_i(x) = mix(x * a_i + b_i)} với
 * {@code a_i}, {@code b_i} sinh từ hạt cố định, nên chữ ký lặp lại được giữa
 * các lần chạy (cần cho việc so sánh nhiều phiên bản của cùng một trang).
 */
public final class MinHasher {

    private final int numHashes;
    private final long[] a;
    private final long[] b;

    public MinHasher(int numHashes) {
        if (numHashes <= 0) {
            throw new IllegalArgumentException("numHashes phải > 0");
        }
        this.numHashes = numHashes;
        this.a = new long[numHashes];
        this.b = new long[numHashes];
        long seed = 0x9E3779B97F4A7C15L;
        for (int i = 0; i < numHashes; i++) {
            seed = mix(seed + 0x9E3779B97F4A7C15L);
            a[i] = seed | 1L; // lẻ => khả nghịch mod 2^64
            seed = mix(seed + 0x9E3779B97F4A7C15L);
            b[i] = seed;
        }
    }

    public int numHashes() {
        return numHashes;
    }

    /** Chữ ký theo shingle 3 từ; văn bản dưới 3 từ cho chữ ký toàn {@link Long#MAX_VALUE}. */
    public long[] signature(String text) {
        return signature(text, 3);
    }

    /**
     * Chữ ký theo shingle {@code shingle} từ (1 hoặc 2 dùng cho tiêu đề ngắn).
     * Từ được tách theo ký tự không phải chữ/số nên dấu câu không làm đổi chữ
     * ký. Văn bản ngắn hơn {@code shingle} từ cho chữ ký toàn
     * {@link Long#MAX_VALUE}; {@link #isEmpty} nhận ra chữ ký đó.
     */
    public long[] signature(String text, int shingle) {
        long[] sig = new long[numHashes];
        java.util.Arrays.fill(sig, Long.MAX_VALUE);
        if (text == null) {
            return sig;
        }
        String[] w = text.toLowerCase(Locale.ROOT).split("[^\\p{L}\\p{N}]+");
        for (int i = 0; i + shingle - 1 < w.length; i++) {
            if (w[i].isEmpty()) {
                continue; // token rỗng do tách ở đầu chuỗi hoặc dấu câu liền nhau
            }
            long x = shingle == 1 ? shingleHash(w[i], "", "")
                    : shingle == 2 ? shingleHash(w[i], w[i + 1], "")
                    : shingleHash(w[i], w[i + 1], w[i + 2]);
            for (int k = 0; k < numHashes; k++) {
                long h = mix(x * a[k] + b[k]);
                if (h < sig[k]) {
                    sig[k] = h;
                }
            }
        }
        return sig;
    }

    /** Chữ ký rỗng: văn bản không có shingle nào. */
    public static boolean isEmpty(long[] sig) {
        return sig.length == 0 || sig[0] == Long.MAX_VALUE;
    }

    /** Ước lượng Jaccard: tỉ lệ vị trí trùng nhau giữa hai chữ ký. */
    public static double similarity(long[] s1, long[] s2) {
        if (s1.length != s2.length) {
            throw new IllegalArgumentException("hai chữ ký khác độ dài");
        }
        int same = 0;
        for (int i = 0; i < s1.length; i++) {
            if (s1[i] == s2[i]) {
                same++;
            }
        }
        return (double) same / s1.length;
    }

    private static long shingleHash(String x, String y, String z) {
        long h = 1125899906842597L;
        for (String s : new String[] {x, y, z}) {
            for (int i = 0; i < s.length(); i++) {
                h = 31 * h + s.charAt(i);
            }
            h = 31 * h + 0x1F;
        }
        return mix(h);
    }

    static long mix(long z) {
        z = (z ^ (z >>> 33)) * 0xff51afd7ed558ccdL;
        z = (z ^ (z >>> 33)) * 0xc4ceb9fe1a85ec53L;
        return z ^ (z >>> 33);
    }
}
