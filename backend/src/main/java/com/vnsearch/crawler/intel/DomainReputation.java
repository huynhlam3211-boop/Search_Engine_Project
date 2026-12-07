package com.vnsearch.crawler.intel;

import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

/**
 * <b>Chặng 4a - uy tín và độ biến động của từng domain.</b> Theo hệ thống
 * Domain Reputation của Garapati &amp; Alam (arXiv:2611.27743):
 * <pre>
 *   s_j(t) = (1 - alpha) * s_j(t-1) + alpha * q_t           alpha = 0,1
 *   T_revisit(j) = max(T_min, T_base * (1 - min(v_j, v_max) / v_max))
 * </pre>
 * {@code q_t} là chất lượng của trang vừa tải, {@code v_j} là độ biến động
 * (tần suất nội dung thật sự đổi giữa hai lần tải, đo bằng MinHash). Trung
 * bình mũ giữ ổn định trước một vài trang bất thường nhưng vẫn theo kịp khi
 * domain đổi chất lượng.
 */
public final class DomainReputation {

    public static final double ALPHA = 0.1;
    public static final double NEUTRAL = 0.5;
    public static final double V_MAX = 0.8;
    public static final long T_MIN_HOURS = 1;
    public static final long T_BASE_HOURS = 720;

    private static final class State {
        double reputation = NEUTRAL;
        double volatility = 0.0;
        long pages;
    }

    private final Map<String, State> hosts = new ConcurrentHashMap<>();

    public void observeQuality(String host, double quality) {
        State s = hosts.computeIfAbsent(host, h -> new State());
        synchronized (s) {
            s.reputation = (1 - ALPHA) * s.reputation + ALPHA * quality;
            s.pages++;
        }
    }

    /** {@code changed} = nội dung thật sự đổi giữa hai lần tải liên tiếp. */
    public void observeChange(String host, boolean changed) {
        State s = hosts.computeIfAbsent(host, h -> new State());
        synchronized (s) {
            s.volatility = (1 - ALPHA) * s.volatility + ALPHA * (changed ? 1.0 : 0.0);
        }
    }

    public double reputation(String host) {
        State s = hosts.get(host);
        if (s == null) {
            return NEUTRAL;
        }
        synchronized (s) {
            return s.reputation;
        }
    }

    public double volatility(String host) {
        State s = hosts.get(host);
        if (s == null) {
            return 0.0;
        }
        synchronized (s) {
            return s.volatility;
        }
    }

    /** Khoảng giữa hai lần tải lại dự kiến, tính bằng giờ. */
    public long revisitIntervalHours(String host) {
        double v = Math.min(volatility(host), V_MAX);
        double hours = T_BASE_HOURS * (1.0 - v / V_MAX);
        return Math.max(T_MIN_HOURS, Math.round(hours));
    }

    public int hostCount() {
        return hosts.size();
    }
}
