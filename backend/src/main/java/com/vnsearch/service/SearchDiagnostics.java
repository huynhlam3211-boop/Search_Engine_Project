package com.vnsearch.service;

import com.vnsearch.index.FieldIndex;
import com.vnsearch.index.SearchIndex;
import com.vnsearch.query.CandidateResolver;
import com.vnsearch.query.PostingListMerger;
import com.vnsearch.query.QueryParser;
import com.vnsearch.query.filter.CandidateFilter;
import com.vnsearch.query.filter.DomainFilter;
import com.vnsearch.ranking.BM25FScorer;
import com.vnsearch.ranking.RelevanceScorer;
import com.vnsearch.ranking.SearchText;

import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;

/** Opt-in explanations built only from query postings and candidate metadata. No corpus/body scan. */
public final class SearchDiagnostics {
    private SearchDiagnostics() { }

    public static Map<String, Object> explain(String original, QueryParser.ParsedQuery parsed,
            CandidateResolver.ResolvedQuery resolved, SearchIndex index, RelevanceScorer scorer,
            boolean folded, List<Integer> pageIds, int page, int size) {
        Map<String, Object> report = new LinkedHashMap<>();
        report.put("originalQuery", original == null ? "" : original);
        report.put("normalizedQuery", parsed.normalizedText());
        report.put("queryTokens", List.copyOf(resolved.queryTermFrequency().keySet()));
        report.put("dictionaryTokens", parsed.mustTerms());
        report.put("scorer", scorer.name());
        report.put("indexedDocuments", index.getTotalDocs());
        Set<String> terms = new LinkedHashSet<>();
        resolved.queryTermFrequency().keySet().forEach(t -> terms.addAll(SearchText.syllables(t)));
        Map<String, List<Integer>> matches = new LinkedHashMap<>();
        List<Integer> before = List.of();
        FieldIndex fields = index.fieldIndex();
        boolean queryHasDiacritics = SearchText.hasDiacritics(parsed.normalizedText());
        if (fields != null) {
            for (FieldIndex.Field field : FieldIndex.Field.values()) {
                List<Integer> ids = List.of();
                for (String term : terms) {
                    ids = PostingListMerger.union(ids, PostingListMerger.docIdsOf(fields.postings(field, term, false)));
                    if (folded) ids = PostingListMerger.union(ids,
                            PostingListMerger.docIdsOf(fields.aliasPostings(field, term, queryHasDiacritics)));
                }
                matches.put(field.name().toLowerCase(java.util.Locale.ROOT), ids);
                before = PostingListMerger.union(before, ids);
            }
        }
        report.put("fieldIndexMatches", matches);
        report.put("fieldIndexMatchCounts", matches.entrySet().stream().collect(java.util.stream.Collectors.toMap(
                Map.Entry::getKey, e -> e.getValue().size(), (a,b) -> a, LinkedHashMap::new)));
        report.put("candidateCountBeforeFiltering", before.size());
        report.put("candidateCountAfterFiltering", resolved.candidateDocIds().size());
        report.put("candidateLimit", "none; top-K is applied after scoring every candidate");
        report.put("minimumScoreThreshold", "none");
        report.put("droppedTerms", resolved.droppedTerms());
        report.put("page", page);
        report.put("pageSize", size);
        Set<Integer> eligible = Set.copyOf(resolved.candidateDocIds());
        Set<Integer> displayed = Set.copyOf(pageIds);
        DomainFilter domain = new DomainFilter();
        var context = new CandidateFilter.FilterContext(index, parsed);
        SearchIndex candidateIndex = index.forCandidates(folded);
        BM25FScorer.Prepared prepared = scorer instanceof BM25FScorer bm ? bm.prepareDetails(
                parsed.normalizedText(), resolved.queryTermFrequency(), index) : null;
        List<Map<String, Object>> documents = new ArrayList<>();
        for (int id : before) {
            var doc = index.getDocument(id);
            Map<String, Object> entry = new LinkedHashMap<>();
            entry.put("docId", id);
            entry.put("title", doc == null ? "" : doc.getTitle());
            entry.put("url", doc == null ? "" : doc.getUrl());
            String reason = null;
            if (doc == null) reason = "missing document metadata";
            else if (!eligible.contains(id)) {
                if (domain.isApplicable(context) && domain.apply(List.of(id), context).isEmpty()) reason = "site filter";
                else {
                    for (String term : parsed.excludedTerms()) {
                        if (java.util.Collections.binarySearch(PostingListMerger.docIdsOf(candidateIndex.getPostings(term)), id) >= 0) {
                            reason = "excluded query term: " + term;
                            break;
                        }
                    }
                    if (reason == null) {
                        reason = parsed.phrases().isEmpty() && parsed.orGroups().isEmpty()
                                && parsed.excludedTerms().isEmpty() && parsed.siteFilter() == null
                                ? "insufficient query term coverage"
                                : "does not satisfy required boolean terms or quoted phrase";
                    }
                }
            } else if (!displayed.contains(id)) reason = "outside requested page after ranking";
            entry.put("eligible", eligible.contains(id));
            entry.put("returned", displayed.contains(id));
            entry.put("excludedReason", reason);
            if (prepared != null) entry.put("scores", prepared.explain(id));
            documents.add(entry);
        }
        report.put("documents", documents);
        return report;
    }
}
