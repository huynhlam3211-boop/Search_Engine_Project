package com.vnsearch.crawler.intel;

import com.vnsearch.datastructure.MinHeap;
import java.util.HashMap;
import java.util.Map;

/**
 * <b>Chặng 8 - lập lịch tải lại theo độ biến động thật.</b> OwlerLite
 * (Zerhoudi et al., WWW Companion 2026, arXiv:2601.17824) phân biệt thay đổi
 * <i>ngữ nghĩa</i> với thay đổi hình thức khi quyết định có làm mới trang hay
 * không. Ở đây "thay đổi ngữ nghĩa" là độ tương tự MinHash giữa hai bản
 * dưới {@value #SAME_THRESHOLD}: quảng cáo, ngày giờ, bình luận không làm
 * trang bị coi là đã đổi.
 *
 * <p><b>Cấu trúc dữ liệu.</b> Một min-heap ({@link MinHeap}) theo thời điểm
 * tải lại kế tiếp, nên {@link #pollDue} là $O(\log n)$ và URL tới hạn sớm
 * nhất luôn ở đỉnh. {@code MinHeap} không có thao tác xoá phần tử bất kỳ, nên
 * khi lịch của một URL đổi ta chèn mục mới và đánh số phiên bản; mục cũ nằm
 * lại trong heap và bị bỏ qua khi lấy ra (xoá lười).
 *
 * <p><b>Chu kỳ.</b> Mỗi URL có chu kỳ riêng: đổi thật thì chia đôi (tối thiểu
 * 1 giờ), không đổi thì nhân 1,5 (tối đa 720 giờ); chu kỳ ban đầu lấy từ
 * {@link DomainReputation#revisitIntervalHours}. Kết quả cũng được nạp ngược
 * vào độ biến động của domain.
 */
public final class RecrawlScheduler {

    public static final double SAME_THRESHOLD = 0.9;
    private static final long HOUR_MS = 3_600_000L;

    private record Entry(String url, long dueMs, int version) {
    }

    private static final class State {
        long[] signature;
        long intervalHours;
        int version;
        String host;
    }

    private final DomainReputation reputation;
    private final MinHeap<Entry> heap = new MinHeap<>((a, b) -> Long.compare(a.dueMs, b.dueMs));
    private final Map<String, State> states = new HashMap<>();

    public RecrawlScheduler(DomainReputation reputation) {
        this.reputation = reputation;
    }

    /** Ghi nhận lần tải đầu tiên của một trang. */
    public synchronized void register(String url, String host, long[] signature, long nowMs) {
        State s = new State();
        s.signature = signature;
        s.host = host;
        s.intervalHours = reputation.revisitIntervalHours(host);
        states.put(url, s);
        push(url, s, nowMs);
    }

    /**
     * Ghi nhận một lần tải lại.
     *
     * @return {@code true} nếu nội dung thay đổi ngữ nghĩa so với bản trước
     */
    public synchronized boolean observe(String url, long[] signature, long nowMs) {
        State s = states.get(url);
        if (s == null) {
            return false;
        }
        boolean changed = MinHasher.similarity(s.signature, signature) < SAME_THRESHOLD;
        if (changed) {
            s.intervalHours = Math.max(DomainReputation.T_MIN_HOURS, s.intervalHours / 2);
        } else {
            s.intervalHours = Math.min(DomainReputation.T_BASE_HOURS,
                    Math.max(s.intervalHours + 1, Math.round(s.intervalHours * 1.5)));
        }
        s.signature = signature;
        reputation.observeChange(s.host, changed);
        push(url, s, nowMs);
        return changed;
    }

    /** URL tới hạn sớm nhất, hoặc {@code null} nếu chưa URL nào tới hạn. */
    public synchronized String pollDue(long nowMs) {
        while (!heap.isEmpty()) {
            Entry top = heap.peek();
            State s = states.get(top.url);
            if (s == null || s.version != top.version) {
                heap.extractMin(); // mục cũ đã bị thay: xoá lười
                continue;
            }
            if (top.dueMs > nowMs) {
                return null;
            }
            heap.extractMin();
            return top.url;
        }
        return null;
    }

    public synchronized long intervalHours(String url) {
        State s = states.get(url);
        return s == null ? -1 : s.intervalHours;
    }

    public synchronized int tracked() {
        return states.size();
    }

    private void push(String url, State s, long nowMs) {
        s.version++;
        heap.insert(new Entry(url, nowMs + s.intervalHours * HOUR_MS, s.version));
    }
}
