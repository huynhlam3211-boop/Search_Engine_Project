package com.vnsearch.index;

import com.vnsearch.model.WebDocument;
import com.vnsearch.query.PostingListMerger;
import com.vnsearch.ranking.SearchText;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;

/** Query-local adapter: resolves dictionary terms through positional syllable postings.
 * This avoids context-dependent segmentation/accent aliases dropping metadata matches. */
public final class FieldCandidateIndex implements SearchIndex {
    private final SearchIndex source;
    private final FieldIndex fields;
    private final boolean accentInsensitive;
    private final Map<String, List<Posting>> cache = new java.util.HashMap<>();

    public FieldCandidateIndex(SearchIndex source, boolean accentInsensitive) {
        this.source = source;
        this.fields = source.fieldIndex();
        this.accentInsensitive = accentInsensitive;
    }

    @Override public List<Posting> getPostings(String term) {
        return cache.computeIfAbsent(term, this::lookup);
    }

    private List<Posting> lookup(String term) {
        List<Integer> intersection = null;
        for (String syllable : SearchText.syllables(term)) {
            List<Integer> union = List.of();
            for (FieldIndex.Field field : FieldIndex.Field.values()) {
                union = PostingListMerger.union(union, PostingListMerger.docIdsOf(fields.postings(field, syllable, false)));
                if (accentInsensitive) union = PostingListMerger.union(union,
                        PostingListMerger.docIdsOf(fields.postings(field, SearchText.fold(syllable), true)));
            }
            intersection = intersection == null ? union : PostingListMerger.intersect(intersection, union);
            if (intersection.isEmpty()) return List.of();
        }
        if (intersection == null) return List.of();
        List<Posting> result = new ArrayList<>(intersection.size());
        for (int docId : intersection) result.add(new Posting(docId, 1, new int[0]));
        return result;
    }

    @Override public boolean matchesPhrase(List<String> terms, String original, int docId) {
        String phrase = original == null ? String.join(" ", terms).replace('_', ' ') : original;
        return fields.matchesPhrase(phrase, docId, false)
                || (accentInsensitive && fields.matchesPhrase(phrase, docId, true));
    }
    @Override public PostingCursor cursor(String term) { return PostingCursor.of(getPostings(term)); }
    @Override public int getDocumentFrequency(String term) { return getPostings(term).size(); }
    @Override public int getTermFrequency(String term, int docId) { return source.getTermFrequency(term, docId); }
    @Override public int[] getPositions(String term, int docId) { return source.getPositions(term, docId); }
    @Override public String getBodyText(int docId) { return source.getBodyText(docId); }
    @Override public WebDocument getDocument(int docId) { return source.getDocument(docId); }
    @Override public int getTermCount() { return source.getTermCount(); }
    @Override public int getDocLength(int docId) { return source.getDocLength(docId); }
    @Override public double getAverageDocLength() { return source.getAverageDocLength(); }
    @Override public int getTotalDocs() { return source.getTotalDocs(); }
    @Override public Map<Integer, WebDocument> getAllDocuments() { return source.getAllDocuments(); }
    @Override public FieldIndex fieldIndex() { return fields; }
}
