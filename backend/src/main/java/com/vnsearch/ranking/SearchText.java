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

    public static String urlText(String url) {
        if (url == null) return "";
        try { return URLDecoder.decode(url.replace("+", "%2B"), StandardCharsets.UTF_8); }
        catch (IllegalArgumentException malformedEscape) { return url; }
    }

    public static boolean containsPhrase(String text, String phrase) {
        return !phrase.isEmpty() && (" " + text + " ").contains(" " + phrase + " ");
    }
}
