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

    /**
     * Smart Vietnamese accent alias lookup:
     * when the query contains diacritics, even ngang-tone syllables (e.g. "giao", "da", "an")
     * only alias to literally unaccented postings (folded=false) so "giao" never matches "giáo"
     * and "da" never matches "đã"; when the entire query is unaccented, match all accented forms.
     */
    public List<Posting> aliasPostings(Field field, String syllable, boolean queryHasDiacritics) {
        String folded = SearchText.fold(syllable);
        return postings(field, folded, !queryHasDiacritics);
    }

    public List<Posting> aliasPostings(Field field, String syllable) {
        return aliasPostings(field, syllable, SearchText.hasDiacritics(syllable));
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

    public int aliasFrequency(Field field, String syllable, int docId, boolean queryHasDiacritics) {
        String folded = SearchText.fold(syllable);
        return frequency(field, folded, docId, !queryHasDiacritics);
    }

    public int aliasFrequency(Field field, String syllable, int docId) {
        return aliasFrequency(field, syllable, docId, SearchText.hasDiacritics(syllable));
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
            if (matchesPhraseInField(field, terms, docId, folded)) return true;
        }
        return false;
    }

    public boolean matchesPhraseSmart(String text, int docId, boolean queryHasDiacritics) {
        List<String> terms = SearchText.syllables(text);
        if (terms.isEmpty()) return false;
        for (Field field : Field.values()) {
            if (matchesPhraseInFieldSmart(field, terms, docId, queryHasDiacritics)) return true;
        }
        return false;
    }

    public boolean matchesPhraseSmart(String text, int docId) {
        return matchesPhraseSmart(text, docId, SearchText.hasDiacritics(text));
    }

    public boolean matchesPhraseInField(Field field, List<String> terms, int docId, boolean folded) {
        if (terms.isEmpty()) return false;
        int[][] positions = new int[terms.size()][];
        for (int i = 0; i < terms.size(); i++) {
            Posting posting = posting(field, terms.get(i), docId, folded);
            if (posting == null) return false;
            positions[i] = posting.positions();
        }
        return hasAdjacentSequence(positions);
    }

    public boolean matchesPhraseInFieldSmart(Field field, List<String> terms, int docId,
                                             boolean queryHasDiacritics) {
        if (terms.isEmpty()) return false;
        int[][] positions = new int[terms.size()][];
        for (int i = 0; i < terms.size(); i++) {
            String term = terms.get(i);
            String folded = SearchText.fold(term);
            if (!queryHasDiacritics) {
                Posting p = posting(field, folded, docId, true);
                if (p == null) return false;
                positions[i] = p.positions();
            } else if (term.equals(folded)) {
                Posting exact = posting(field, term, docId, false);
                if (exact == null) return false;
                positions[i] = exact.positions();
            } else {
                Posting exact = posting(field, term, docId, false);
                Posting unaccented = posting(field, folded, docId, false);
                if (exact == null && unaccented == null) return false;
                positions[i] = mergeSortedPositions(
                        exact == null ? null : exact.positions(),
                        unaccented == null ? null : unaccented.positions());
            }
        }
        return hasAdjacentSequence(positions);
    }

    public boolean matchesPhraseInFieldSmart(Field field, List<String> terms, int docId) {
        return matchesPhraseInFieldSmart(field, terms, docId,
                terms.stream().anyMatch(SearchText::hasDiacritics));
    }

    private static boolean hasAdjacentSequence(int[][] positions) {
        for (int start : positions[0]) {
            boolean match = true;
            for (int i = 1; i < positions.length; i++) {
                if (Arrays.binarySearch(positions[i], start + i) < 0) {
                    match = false;
                    break;
                }
            }
            if (match) return true;
        }
        return false;
    }

    private static int[] mergeSortedPositions(int[] a, int[] b) {
        if (a == null || a.length == 0) return b == null ? new int[0] : b;
        if (b == null || b.length == 0) return a;
        int[] out = new int[a.length + b.length];
        int i = 0, j = 0, k = 0;
        while (i < a.length && j < b.length) {
            if (a[i] < b[j]) out[k++] = a[i++];
            else if (b[j] < a[i]) out[k++] = b[j++];
            else { out[k++] = a[i++]; j++; }
        }
        while (i < a.length) out[k++] = a[i++];
        while (j < b.length) out[k++] = b[j++];
        return k == out.length ? out : Arrays.copyOf(out, k);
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
