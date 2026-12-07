package com.vnsearch.ranking;

import com.vnsearch.index.FieldIndex;
import com.vnsearch.index.SearchIndex;
import com.vnsearch.model.WebDocument;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import java.util.ArrayList;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;

/** Bounded field-weighted BM25 variant: saturate/normalize each field before summing.
 * Unlike a single saturation after pooled TF, body repetition cannot consume title's budget. */
public final class BM25FScorer implements RelevanceScorer {
    private static final Logger log = LoggerFactory.getLogger(BM25FScorer.class);
    private final RankingSettings settings;
    private final double k1, b;
    private final double[] weights;
    private final Map<Integer, Double> pageRank;
    private final Map<Integer, Long> crawledAt;
    private final double beta, delta, maxPageRank;
    private final long newest;

    public BM25FScorer() { this(new RankingSettings(), 1.2, .75); }
    public BM25FScorer(RankingSettings settings, double k1, double b) {
        this(settings, k1, b, Map.of(), Map.of(), 0, 0);
    }
    public BM25FScorer(RankingSettings settings, double k1, double b,
                       Map<Integer, Double> pageRank, Map<Integer, Long> crawledAt,
                       double beta, double delta) {
        if (!Double.isFinite(k1) || k1 <= 0 || !Double.isFinite(b) || b < 0 || b > 1
                || !Double.isFinite(beta) || beta < 0 || !Double.isFinite(delta) || delta < 0)
            throw new IllegalArgumentException("Invalid BM25F/supplemental parameters");
        this.settings = settings; this.weights = settings.weights();
        this.k1 = k1; this.b = b; this.pageRank = pageRank; this.crawledAt = crawledAt;
        this.beta = beta; this.delta = delta;
        this.maxPageRank = pageRank.values().stream().mapToDouble(Double::doubleValue).max().orElse(0);
        this.newest = crawledAt.values().stream().mapToLong(Long::longValue).max().orElse(0);
    }

    public record Breakdown(double title, double description, double body, double url,
                            int tier, boolean exactAccents, double fieldScore,
                            double qualityScore, double finalScore) { }

    @Override public double score(Map<String, Integer> query, int docId, SearchIndex index) {
        return prepare(query, index).score(docId);
    }
    @Override public DocumentScorer prepare(Map<String, Integer> query, SearchIndex index) {
        // Compatibility for callers without raw text: term insertion order is NOT a phrase.
        return prepare("", query, index);
    }
    @Override public DocumentScorer prepare(String original, Map<String, Integer> query, SearchIndex index) {
        Prepared prepared = prepareDetails(original, query, index);
        return docId -> {
            Breakdown result = prepared.explain(docId);
            if (settings.debug()) log.info("ranking title={} titleScore={} metaScore={} contentScore={} urlScore={} tier={} finalScore={}",
                    index.getDocument(docId) == null ? "" : index.getDocument(docId).getTitle(),
                    result.title(), result.description(), result.body(), result.url(), result.tier(), result.finalScore());
            return result.finalScore();
        };
    }

    public Prepared prepareDetails(String original, Map<String, Integer> query, SearchIndex index) {
        if (index.fieldIndex() == null) throw new IllegalArgumentException("BM25F requires field postings; rebuild the index");
        LinkedHashSet<String> terms = new LinkedHashSet<>();
        for (String term : query.keySet()) terms.addAll(SearchText.syllables(term));
        if (!original.isBlank()) terms.addAll(SearchText.syllables(original));
        List<String> sorted = new ArrayList<>(terms);
        sorted.sort(String::compareTo); // stable floating-point summation across JVMs/query maps
        double[] idfs = new double[sorted.size()];
        double sum = 0;
        SearchIndex candidates = index.forCandidates(settings.accentInsensitive());
        for (int i = 0; i < sorted.size(); i++) {
            idfs[i] = BM25Scorer.idf(index.getTotalDocs(), candidates.getDocumentFrequency(sorted.get(i)));
            sum += idfs[i];
        }
        return new Prepared(index, sorted, idfs, sum, SearchText.normalize(original));
    }

    public final class Prepared {
        private final SearchIndex index;
        private final List<String> terms;
        private final double[] idfs;
        private final double idfSum;
        private final String phrase;
        private Prepared(SearchIndex index, List<String> terms, double[] idfs, double idfSum, String phrase) {
            this.index = index; this.terms = terms; this.idfs = idfs; this.idfSum = idfSum; this.phrase = phrase;
        }
        public Breakdown explain(int docId) {
            WebDocument document = index.getDocument(docId);
            if (document == null || terms.isEmpty() || idfSum == 0) return new Breakdown(0,0,0,0,0,false,0,0,0);
            FieldIndex fields = index.fieldIndex();
            double[] scores = new double[weights.length];
            for (FieldIndex.Field field : FieldIndex.Field.values()) {
                double avg = fields.averageLength(field);
                double norm = k1 * (1 - b + b * fields.length(field, docId) / Math.max(1, avg));
                double score = 0;
                for (int i = 0; i < terms.size(); i++) {
                    int exact = fields.frequency(field, terms.get(i), docId, false);
                    double value = saturate(exact, norm);
                    if (settings.accentInsensitive()) {
                        int folded = fields.frequency(field, SearchText.fold(terms.get(i)), docId, true);
                        value = Math.max(value, settings.accentDiscount() * saturate(folded, norm));
                    }
                    score += idfs[i] * value;
                }
                scores[field.ordinal()] = weights[field.ordinal()] * score / idfSum;
            }
            double relevance = scores[0] + scores[1] + scores[2] + scores[3];
            // Quality is a tie-breaker AFTER field relevance, never a multiplier of it.
            double pr = maxPageRank <= 0 ? 0 : Math.max(0, Math.min(1, pageRank.getOrDefault(docId, 0.0) / maxPageRank));
            double ageDays = Math.max(0, ((double) newest - crawledAt.getOrDefault(docId, 0L)) / 86_400_000.0);
            double recency = crawledAt.containsKey(docId) ? Math.exp(-ageDays / 30.0) : 0;
            String title = SearchText.normalize(document.getTitle());
            String description = SearchText.normalize(document.getMetaDescription());
            int exactTier = tier(title, description, phrase, terms);
            int foldedTier = settings.accentInsensitive()
                    ? tier(SearchText.fold(title), SearchText.fold(description), SearchText.fold(phrase),
                            terms.stream().map(SearchText::fold).toList()) : 0;
            int tier = Math.max(exactTier, foldedTier);
            if (relevance == 0 && tier <= 1) return new Breakdown(0,0,0,0,0,false,0,0,0);
            boolean exactAccents = exactTier >= foldedTier;
            // For tier 1, determine accent precision from postings, without reading body text.
            if (tier <= 1) {
                exactAccents = false;
                for (FieldIndex.Field field : FieldIndex.Field.values()) {
                    for (String term : terms) {
                        if (fields.frequency(field, term, docId, false) > 0) exactAccents = true;
                    }
                }
            }
            // Disjoint score bands encode the lexicographic tier/precision order for API clients.
            // MinHeap still compares the separate fields explicitly.
            double fieldScore = (exactAccents ? 1 : 0) + relevance;
            double finalScore = tier * 2.0 + fieldScore;
            return new Breakdown(scores[0], scores[1], scores[2], scores[3], tier, exactAccents,
                    fieldScore, beta * pr + delta * recency, finalScore);
        }
    }

    private static double saturate(int frequency, double norm) {
        return frequency == 0 ? 0 : frequency / (frequency + norm);
    }
    private static int tier(String title, String description, String phrase, List<String> queryTerms) {
        if (!phrase.isEmpty() && title.equals(phrase)) return 5;
        if (SearchText.containsPhrase(title, phrase)) return 4;
        Set<String> titleTerms = Set.copyOf(SearchText.syllables(title));
        Set<String> uniqueQuery = Set.copyOf(queryTerms);
        long count = uniqueQuery.stream().filter(titleTerms::contains).count();
        if (count == uniqueQuery.size() && count > 0) return 3;
        if (SearchText.containsPhrase(description, phrase)) return 2;
        return 1;
    }
    @Override public String name() { return "BM25F (strict tiers v2; 60/20/15/5 configurable fields)"; }
}
