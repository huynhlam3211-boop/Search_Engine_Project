package com.vnsearch.ranking;

import com.vnsearch.index.VietnameseTokenizer;
import java.net.URLDecoder;
import java.nio.charset.StandardCharsets;
import java.text.Normalizer;
import java.util.List;
import java.util.Locale;
import java.util.regex.Pattern;

/** Canonical syllable text supplements dictionary segmentation for phrase/alias lookup. */
public final class SearchText {
    private static final Pattern SEPARATORS = Pattern.compile("[^\\p{L}\\p{N}]+");
    private SearchText() { }

    public static String normalize(String text) {
        if (text == null) return "";
        return SEPARATORS.matcher(Normalizer.normalize(text, Normalizer.Form.NFC)
                .toLowerCase(Locale.ROOT)).replaceAll(" ").trim();
    }

    public static List<String> syllables(String text) {
        String normalized = normalize(text);
        return normalized.isEmpty() ? List.of() : List.of(normalized.split(" "));
    }

    public static String fold(String text) {
        return VietnameseTokenizer.stripDiacritics(text);
    }

    public static boolean hasDiacritics(String text) {
        if (text == null || text.isEmpty()) return false;
        String normalized = normalize(text);
        return !normalized.equals(fold(normalized));
    }

    /**
     * Vietnamese-aware syllable compatibility for accent-insensitive fallback:
     * - If the query contains Vietnamese diacritics (user has accented input on),
     *   every syllable (including ngang-tone syllables like "giao", "da", "an")
     *   matches exact or literally unaccented ("món"->"mon", "giao"->"giao"),
     *   NEVER a differently-accented word ("môn", "giáo", "đã", "ăn").
     * - If the entire query is unaccented (e.g. "giao thong ha noi"), every syllable
     *   matches any accented form.
     */
    public static boolean syllableMatchesSmart(String docSyllable, String querySyllable,
                                               boolean queryHasDiacritics) {
        if (docSyllable.equals(querySyllable)) return true;
        String foldedQuery = fold(querySyllable);
        if (!queryHasDiacritics) {
            return fold(docSyllable).equals(foldedQuery);
        }
        return docSyllable.equals(foldedQuery);
    }

    public static boolean equalsPhraseSmart(List<String> docSyllables, List<String> querySyllables,
                                            boolean queryHasDiacritics) {
        if (querySyllables.isEmpty() || docSyllables.size() != querySyllables.size()) return false;
        for (int i = 0; i < querySyllables.size(); i++) {
            if (!syllableMatchesSmart(docSyllables.get(i), querySyllables.get(i), queryHasDiacritics)) return false;
        }
        return true;
    }

    public static boolean containsPhraseSmart(List<String> docSyllables, List<String> querySyllables,
                                              boolean queryHasDiacritics) {
        if (querySyllables.isEmpty() || docSyllables.size() < querySyllables.size()) return false;
        int limit = docSyllables.size() - querySyllables.size();
        for (int start = 0; start <= limit; start++) {
            boolean match = true;
            for (int i = 0; i < querySyllables.size(); i++) {
                if (!syllableMatchesSmart(docSyllables.get(start + i), querySyllables.get(i), queryHasDiacritics)) {
                    match = false;
                    break;
                }
            }
            if (match) return true;
        }
        return false;
    }

    public static boolean containsAllTermsSmart(List<String> docSyllables, List<String> queryTerms,
                                                boolean queryHasDiacritics) {
        if (queryTerms.isEmpty()) return false;
        for (String q : queryTerms) {
            boolean found = false;
            for (String d : docSyllables) {
                if (syllableMatchesSmart(d, q, queryHasDiacritics)) {
                    found = true;
                    break;
                }
            }
            if (!found) return false;
        }
        return true;
    }

    public static String urlText(String url) {
        if (url == null) return "";
        try { return URLDecoder.decode(url.replace("+", "%2B"), StandardCharsets.UTF_8); }
        catch (IllegalArgumentException malformedEscape) { return url; }
    }

    public static boolean containsPhrase(String text, String phrase) {
        return !phrase.isEmpty() && (" " + text + " ").contains(" " + phrase + " ");
    }
}
