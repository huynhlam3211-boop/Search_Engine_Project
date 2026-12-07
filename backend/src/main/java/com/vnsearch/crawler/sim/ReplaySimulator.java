package com.vnsearch.crawler.sim;

import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.datatype.jsr310.JavaTimeModule;
import com.vnsearch.crawler.UrlCanonicalizer;
import com.vnsearch.crawler.frontier.CrawlTask;
import com.vnsearch.crawler.frontier.DefaultPrioritizer;
import com.vnsearch.crawler.frontier.FrontQueues;
import com.vnsearch.crawler.frontier.Prioritizer;
import com.vnsearch.crawler.frontier.QualityPrioritizer;
import com.vnsearch.crawler.frontier.StrictPrioritySelector;
import com.vnsearch.crawler.intel.CrawlIntelligence;
import com.vnsearch.crawler.intel.HostGuard;
import com.vnsearch.model.WebDocument;
import java.io.File;
import java.net.URI;
import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Random;
import java.util.Set;
import java.util.function.IntPredicate;

/**
 * Mô phỏng replay một phiên crawl trên kho đã crawl sẵn, theo cách đánh giá
 * của các bài báo crawl hiện đại: Pezzuti et al. (arXiv:2506.16146) và
 * CRAW4LLM (arXiv:2502.13347) đều crawl "giả" trên một đồ thị web tĩnh, rồi
 * đo harvest rate theo số trang đã tải; ProdCrawl (arXiv:2610.40855) gọi đó
 * là bộ kiểm thử "phát lại được". Ưu điểm: các chính sách chạy trên CÙNG một
 * đồ thị nên so sánh công bằng và lặp lại được, không phụ thuộc mạng.
 *
 * <p>Các chính sách dùng ĐÚNG lớp sản xuất: {@link FrontQueues},
 * {@link DefaultPrioritizer}, {@link QualityPrioritizer},
 * {@link CrawlIntelligence}.
 *
 * <p><b>Giới hạn (phải nói khi báo cáo).</b> (1) Đồ thị chỉ gồm các trang đã
 * có trong kho; kho vốn là kết quả của một lần crawl BFS độ sâu 3 nên cạnh
 * dẫn tới trang chưa crawl bị mất. (2) "Giá trị" là nhãn oracle tính từ nội
 * dung (số từ), chính sách chỉ được thấy nhãn đó của trang đã tải, không thấy
 * của trang chưa tải. (3) Không mô phỏng độ trễ mạng và politeness; kết quả
 * là về THỨ TỰ tải, không phải thông lượng.
 */
public final class ReplaySimulator {

    public enum Policy {
        BFS("BFS (FIFO)"),
        LEGACY("v1: sâu + .vn + backlink"),
        URL_ONLY("v2a: điểm URL"),
        QFIRST("v2b: + chất lượng trang mẹ (QFirst)"),
        QMIN("v2c: + QMin (hạ khi gặp lại)"),
        FULL("v2 đầy đủ: + INDEX + uy tín host + bẫy nhện");

        final String label;

        Policy(String label) {
            this.label = label;
        }
    }

    /** Một nút của đồ thị tĩnh. */
    static final class Node {
        String url;
        String host;
        String title;
        String body;
        int words;
        /** Số từ sau khi bỏ các cụm 3 từ lặp ở >= 20% trang cùng host (menu, chân trang). */
        int mainWords;
        int[] out;
        int depth;
    }

    private final List<Node> nodes = new ArrayList<>();
    private final Map<String, Integer> index = new HashMap<>();

    public ReplaySimulator(List<WebDocument> docs) {
        for (WebDocument d : docs) {
            String url = canon(d.getUrl());
            if (url == null || index.containsKey(url)) {
                continue;
            }
            Node n = new Node();
            n.url = url;
            n.host = hostOf(url);
            n.title = d.getTitle();
            n.body = d.getBodyText() == null ? "" : d.getBodyText();
            n.words = n.body.isBlank() ? 0 : n.body.trim().split("\\s+").length;
            index.put(url, nodes.size());
            nodes.add(n);
        }
        for (int i = 0; i < docs.size(); i++) {
            // docs và nodes lệch nếu có URL trùng; dựng lại theo url
        }
        Map<String, WebDocument> byUrl = new HashMap<>();
        for (WebDocument d : docs) {
            byUrl.putIfAbsent(canon(d.getUrl()), d);
        }
        for (Node n : nodes) {
            WebDocument d = byUrl.get(n.url);
            Set<Integer> targets = new java.util.LinkedHashSet<>();
            if (d != null && d.getOutlinks() != null) {
                for (String link : d.getOutlinks()) {
                    Integer t = index.get(canon(link));
                    if (t != null) {
                        targets.add(t);
                    }
                }
            }
            n.out = targets.stream().mapToInt(Integer::intValue).toArray();
        }
        computeMainWords();
    }

    /**
     * Nhãn oracle độc lập với bộ ước lượng của chính sách: bộ ước lượng chỉ
     * thấy số từ THÔ, còn nhãn này đếm từ sau khi loại boilerplate theo
     * thống kê tài liệu của từng host.
     */
    private void computeMainWords() {
        Map<String, List<Integer>> byHost = new HashMap<>();
        for (int i = 0; i < nodes.size(); i++) {
            byHost.computeIfAbsent(nodes.get(i).host, h -> new ArrayList<>()).add(i);
        }
        for (List<Integer> ids : byHost.values()) {
            Map<Long, Integer> df = new HashMap<>();
            Map<Integer, long[]> shingles = new HashMap<>();
            for (int i : ids) {
                String[] w = nodes.get(i).body.toLowerCase().split("\s+");
                long[] sh = new long[Math.max(0, w.length - 2)];
                for (int k = 0; k < sh.length; k++) {
                    sh[k] = ((long) (w[k] + " " + w[k + 1] + " " + w[k + 2]).hashCode() << 32)
                            ^ (w[k + 1] + w[k + 2]).hashCode();
                }
                shingles.put(i, sh);
                for (long h : new HashSet<>(java.util.Arrays.stream(sh).boxed().toList())) {
                    df.merge(h, 1, Integer::sum);
                }
            }
            double thr = Math.max(3, 0.2 * ids.size());
            for (int i : ids) {
                int keep = 0;
                for (long h : shingles.get(i)) {
                    if (df.get(h) < thr) {
                        keep++;
                    }
                }
                nodes.get(i).mainWords = keep;
            }
        }
    }

    public int size() {
        return nodes.size();
    }

    /** Hạt giống: trang chủ của mỗi host (đường dẫn rỗng hoặc "/"). */
    public List<Integer> seeds() {
        List<Integer> seeds = new ArrayList<>();
        for (int i = 0; i < nodes.size(); i++) {
            try {
                String p = URI.create(nodes.get(i).url).getPath();
                if (p == null || p.isEmpty() || p.equals("/")) {
                    seeds.add(i);
                }
            } catch (Exception ignored) {
                // bỏ qua URL không phân tích được
            }
        }
        return seeds;
    }

    public long valuable(IntPredicate oracle) {
        long c = 0;
        for (int i = 0; i < nodes.size(); i++) {
            if (oracle.test(i)) {
                c++;
            }
        }
        return c;
    }

    boolean mainWordsAtLeast(int i, int w) {
        return nodes.get(i).mainWords >= w;
    }

    /** Kết quả một lần chạy: thứ tự tải, và cờ "trang mới" (không gần trùng trang đã tải trước đó). */
    public record Result(int[] order, boolean[] novel, int exactDup, int nearDup) {
    }

    public Result run(Policy policy, List<Integer> seeds, int budget, long randomSeed) {
        boolean useIntel = policy.ordinal() >= Policy.URL_ONLY.ordinal();
        boolean qfirst = policy.ordinal() >= Policy.QFIRST.ordinal();
        boolean qmin = policy.ordinal() >= Policy.QMIN.ordinal();
        boolean full = policy == Policy.FULL;

        Prioritizer prio = useIntel ? new QualityPrioritizer() : new DefaultPrioritizer();
        FrontQueues front = new FrontQueues(prio.levels(), new StrictPrioritySelector());
        ArrayDeque<Integer> fifo = new ArrayDeque<>();
        CrawlIntelligence intel = new CrawlIntelligence(nodes.size());
        boolean[] seen = new boolean[nodes.size()];
        int[] depth = new int[nodes.size()];
        Map<String, Integer> byUrl = new HashMap<>();
        List<Integer> order = new ArrayList<>();

        List<Integer> shuffled = new ArrayList<>(seeds);
        java.util.Collections.shuffle(shuffled, new Random(randomSeed));
        for (int s : shuffled) {
            seen[s] = true;
            depth[s] = 0;
            enqueue(policy, prio, front, fifo, s, 0, 1.0, byUrl);
        }

        while (order.size() < budget) {
            int cur;
            if (policy == Policy.BFS) {
                Integer x = fifo.pollFirst();
                if (x == null) {
                    break;
                }
                cur = x;
            } else {
                CrawlTask t = front.poll();
                if (t == null) {
                    break;
                }
                cur = byUrl.get(t.url());
                intel.onDequeue(t.url());
            }
            order.add(cur);
            Node n = nodes.get(cur);

            if (useIntel) {
                int links = n.out.length;
                CrawlIntelligence.Assessment a = intel.assess(n.title, n.body, links);
                intel.isNearDuplicate(a); // chỉ đếm, giống cấu hình mặc định của crawler thật
                intel.record(n.url, n.host, a, 0L);
            }

            for (int child : n.out) {
                Node c = nodes.get(child);
                if (seen[child]) {
                    if (qmin && policy != Policy.BFS && policy != Policy.LEGACY) {
                        Double lowered = intel.rediscover(c.url, c.host, depth[child], n.url);
                        if (lowered != null) {
                            int level = prio.levelOf(c.url, c.host, depth[child], 1, lowered);
                            front.demote(c.url, level);
                        }
                    }
                    continue;
                }
                if (full && intel.admit(c.url, c.host) != HostGuard.Verdict.OK) {
                    continue;
                }
                seen[child] = true;
                depth[child] = depth[cur] + 1;
                double score = 0.5;
                if (useIntel) {
                    score = intel.score(c.url, c.host, depth[child], qfirst ? n.url : null);
                }
                enqueue(policy, prio, front, fifo, child, depth[child], score, byUrl);
            }
        }
        return measure(order);
    }

    /** Đo độc lập với chính sách: một bộ lọc riêng, nên mọi chính sách bị chấm cùng thước. */
    private Result measure(List<Integer> order) {
        com.vnsearch.crawler.intel.NearDuplicateFilter meter =
                new com.vnsearch.crawler.intel.NearDuplicateFilter(nodes.size());
        Set<Integer> exact = new HashSet<>();
        boolean[] novel = new boolean[order.size()];
        int exactDup = 0;
        int nearDup = 0;
        for (int i = 0; i < order.size(); i++) {
            Node n = nodes.get(order.get(i));
            boolean ex = !exact.add(n.body.hashCode() * 31 + n.body.length());
            boolean near = meter.seenBefore(meter.hasher().signature(n.body), meter.titleSignature(n.title));
            novel[i] = !near;
            if (ex) {
                exactDup++;
            } else if (near) {
                nearDup++;
            }
        }
        return new Result(order.stream().mapToInt(Integer::intValue).toArray(), novel, exactDup, nearDup);
    }

    private void enqueue(Policy policy, Prioritizer prio, FrontQueues front,
                         ArrayDeque<Integer> fifo, int node, int depth, double score,
                         Map<String, Integer> byUrl) {
        Node n = nodes.get(node);
        if (policy == Policy.BFS) {
            fifo.addLast(node);
            return;
        }
        byUrl.put(n.url, node);
        int level = policy.ordinal() >= Policy.URL_ONLY.ordinal()
                ? prio.levelOf(n.url, n.host, depth, 1, score)
                : prio.levelOf(n.url, n.host, depth, 1);
        front.add(new CrawlTask(n.url, n.host, depth, score), level);
    }

    // ───────────────────────── báo cáo ─────────────────────────

    /** Harvest rate tại các mốc. */
    static double[] harvest(Result r, IntPredicate oracle, int[] marks) {
        int[] order = r.order();
        double[] hr = new double[marks.length];
        int good = 0;
        int m = 0;
        for (int i = 0; i < order.length && m < marks.length; i++) {
            if (r.novel()[i] && oracle.test(order[i])) {
                good++;
            }
            while (m < marks.length && i + 1 == marks[m]) {
                hr[m++] = (double) good / (i + 1);
            }
        }
        return hr;
    }

    /** Số trang phải tải để gom đủ {@code target} trang giá trị; -1 nếu không đủ. */
    static int fetchesToCollect(Result r, IntPredicate oracle, int target) {
        int[] order = r.order();
        int good = 0;
        for (int i = 0; i < order.length; i++) {
            if (r.novel()[i] && oracle.test(order[i]) && ++good == target) {
                return i + 1;
            }
        }
        return -1;
    }

    public static void main(String[] args) throws Exception {
        String path = args.length > 0 ? args[0] : "data/crawled-documents.json";
        int budget = args.length > 1 ? Integer.parseInt(args[1]) : 4000;
        int repeats = args.length > 2 ? Integer.parseInt(args[2]) : 10;

        ObjectMapper mapper = new ObjectMapper()
                .registerModule(new JavaTimeModule())
                .configure(DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES, false);
        List<WebDocument> docs = mapper.readValue(new File(path),
                mapper.getTypeFactory().constructCollectionType(List.class, WebDocument.class));
        ReplaySimulator sim = new ReplaySimulator(docs);
        List<Integer> seeds = sim.seeds();
        System.out.printf("Kho: %d trang, %d hạt giống (trang chủ), ngân sách %d trang, %d lần chạy%n",
                sim.size(), seeds.size(), budget, repeats);

        int[] marks = {250, 500, 1000, 2000, budget};
        int[][] oracles = {{500}, {1000}};
        for (int[] o : oracles) {
            int minWords = o[0];
            IntPredicate oracle = i -> sim.mainWordsAtLeast(i, minWords);
            long total = sim.valuable(oracle);
            System.out.printf("%n== Nhãn giá trị: bài >= %d từ  (%d/%d trang = %.1f%% kho; đó là harvest rate của tải ngẫu nhiên) ==%n",
                    minWords, total, sim.size(), 100.0 * total / sim.size());
            System.out.printf("%-44s", "Chính sách");
            for (int m : marks) {
                System.out.printf("  HR@%-5d", m);
            }
            System.out.printf("  %-12s%n", "tốc độ vs BFS");

            double[] bfsMarks = null;
            int bfsToTarget = -1;
            int target = (int) Math.min(1000, total / 2);
            for (Policy p : Policy.values()) {
                double[] sum = new double[marks.length];
                double[] dupSum = new double[2];
                double toTarget = 0;
                int ok = 0;
                for (int r = 0; r < repeats; r++) {
                    Result res = sim.run(p, seeds, budget, 1000 + r);
                    dupSum[0] += res.exactDup();
                    dupSum[1] += res.nearDup();
                    double[] hr = harvest(res, oracle, marks);
                    for (int k = 0; k < marks.length; k++) {
                        sum[k] += hr[k];
                    }
                    int f = fetchesToCollect(res, oracle, target);
                    if (f > 0) {
                        toTarget += f;
                        ok++;
                    }
                }
                System.out.printf("%-44s", p.label);
                for (int k = 0; k < marks.length; k++) {
                    System.out.printf("  %6.1f%% ", 100 * sum[k] / repeats);
                }
                double avg = ok == repeats ? toTarget / repeats : -1;
                if (p == Policy.BFS) {
                    bfsToTarget = (int) avg;
                }
                String speed = avg < 0 ? "không đạt" : String.format("%.0f trang (x%.2f)", avg,
                        bfsToTarget > 0 ? bfsToTarget / avg : 1.0);
                System.out.printf("  %s  [trùng: %.0f chính xác + %.0f gần trùng / %d trang]%n", speed,
                        dupSum[0] / repeats, dupSum[1] / repeats, budget);
            }
            System.out.printf("(tốc độ = số trang phải tải để gom %d bài giá trị)%n", target);
        }
    }

    private static String canon(String url) {
        try {
            return UrlCanonicalizer.canonicalize(url);
        } catch (Exception e) {
            return null;
        }
    }

    private static String hostOf(String url) {
        try {
            String h = URI.create(url).getHost();
            return h == null ? url : h;
        } catch (Exception e) {
            return url;
        }
    }
}
