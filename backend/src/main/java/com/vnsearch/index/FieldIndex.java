package com.vnsearch.index;

import com.vnsearch.model.WebDocument;
import com.vnsearch.ranking.SearchText;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/** Positional, field-separated Vietnamese syllable postings. No stopword removal:
 * phrase verification must preserve words and positions from the source. */
public final class FieldIndex {
    public enum Field { TITLE, DESCRIPTION, BODY, URL }
    private final Map<String, List<Posting>> postings = new LinkedHashMap<>();
    private final Map<Integer, int[]> lengths = new LinkedHashMap<>();
    private final long[] totals = new long[Field.values().length];

    private static String key(Field field, String term, boolean folded) {
        return field.name() + (folded ? "|fold|" : "|exact|") + term;
    }

    public void add(WebDocument document) {
        String[] texts = {document.getTitle(), document.getMetaDescription(), document.getBodyText(),
                SearchText.urlText(document.getUrl())};
        int[] sizes = new int[texts.length];
        for (Field field : Field.values()) {
            List<String> syllables = SearchText.syllables(texts[field.ordinal()]);
            sizes[field.ordinal()] = syllables.size();
            totals[field.ordinal()] += syllables.size();
            Map<String, List<Integer>> positions = new LinkedHashMap<>();
            for (int i = 0; i < syllables.size(); i++) {
                String term = syllables.get(i);
                positions.computeIfAbsent(key(field, term, false), unused -> new ArrayList<>()).add(i);
                positions.computeIfAbsent(key(field, SearchText.fold(term), true), unused -> new ArrayList<>()).add(i);
            }
            positions.forEach((term, values) -> postings.computeIfAbsent(term, unused -> new ArrayList<>())
                    .add(new Posting(document.getDocId(), values.size(), values.stream().mapToInt(Integer::intValue).toArray())));
        }
        lengths.put(document.getDocId(), sizes);
    }

    public List<Posting> postings(Field field, String term, boolean folded) {
        return postings.getOrDefault(key(field, term, folded), List.of());
    }

    private Posting posting(Field field, String term, int docId, boolean folded) {
        List<Posting> list = postings(field, term, folded);
        int low = 0, high = list.size() - 1;
        while (low <= high) {
            int mid = (low + high) >>> 1;
            int id = list.get(mid).docId();
            if (id == docId) return list.get(mid);
            if (id < docId) low = mid + 1; else high = mid - 1;
        }
        return null;
    }

    public int frequency(Field field, String term, int docId, boolean folded) {
        Posting posting = posting(field, term, docId, folded);
        return posting == null ? 0 : posting.termFrequency();
    }

    public int length(Field field, int docId) {
        int[] sizes = lengths.get(docId);
        return sizes == null ? 0 : sizes[field.ordinal()];
    }

    public double averageLength(Field field) {
        return lengths.isEmpty() ? 0 : (double) totals[field.ordinal()] / lengths.size();
    }

    public boolean matchesPhrase(String text, int docId, boolean folded) {
        List<String> terms = SearchText.syllables(folded ? SearchText.fold(text) : text);
        if (terms.isEmpty()) return false;
        for (Field field : Field.values()) {
            int[][] positions = new int[terms.size()][];
            boolean present = true;
            for (int i = 0; i < terms.size(); i++) {
                Posting posting = posting(field, terms.get(i), docId, folded);
                if (posting == null) { present = false; break; }
                positions[i] = posting.positions();
            }
            if (!present) continue;
            for (int start : positions[0]) {
                boolean match = true;
                for (int i = 1; i < terms.size(); i++) {
                    if (Arrays.binarySearch(positions[i], start + i) < 0) { match = false; break; }
                }
                if (match) return true;
            }
        }
        return false;
    }

    /** Compressed with the project's existing handwritten delta/VByte codec. */
    public record Data(Map<String, CompressedPostings> postings, Map<Integer, int[]> lengths) { }

    public Data exportData() {
        Map<String, CompressedPostings> compressed = new LinkedHashMap<>();
        postings.forEach((term, values) -> compressed.put(term, CompressedPostings.of(values)));
        return new Data(compressed, lengths);
    }

    public static FieldIndex importData(Data data) {
        if (data == null) throw new IllegalArgumentException("Missing field index; rebuild from corpus");
        FieldIndex result = new FieldIndex();
        data.postings().forEach((term, values) -> result.postings.put(term, values.toPostings()));
        result.lengths.putAll(data.lengths());
        result.lengths.values().forEach(sizes -> {
            for (int i = 0; i < sizes.length; i++) result.totals[i] += sizes[i];
        });
        return result;
    }
}
