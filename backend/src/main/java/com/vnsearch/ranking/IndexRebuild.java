package com.vnsearch.ranking;

import com.vnsearch.crawler.ContentStorage;
import com.vnsearch.index.IndexPersistence;
import com.vnsearch.index.InvertedIndex;
import com.vnsearch.index.VietnameseTokenizer;
import com.vnsearch.query.CandidateResolver;
import com.vnsearch.query.QueryParser;
import com.vnsearch.service.IndexBuilder;
import java.util.List;
import java.util.Map;

/** Offline rebuild from stored metadata/body. Never crawls or contacts the network. */
public final class IndexRebuild {
    private IndexRebuild() { }
    public static void main(String[] args) throws Exception {
        if (args.length != 2) throw new IllegalArgumentException("Usage: IndexRebuild <corpus.json> <output-index.json>");
        VietnameseTokenizer tokenizer = new VietnameseTokenizer();
        InvertedIndex index = new IndexBuilder(tokenizer).build(ContentStorage.loadFromJson(args[0]));
        IndexPersistence.save(index, args[1]);
        System.out.printf("Rebuilt v%d: %d documents -> %s%n", InvertedIndex.FORMAT_VERSION, index.getTotalDocs(), args[1]);
        QueryParser parser = new QueryParser(tokenizer);
        QueryParser.ParsedQuery query = parser.parse("bóng đá");
        // Old default scorer on unchanged legacy merged postings is a reproducible baseline.
        RelevanceScorer oldScorer = new ScorerFactory("tfidf", 1.2, .75, .30, .10, 0).create(
                new PageRankService().computePageRank(index.getAllDocuments()).scores());
        print("BEFORE (legacy retrieval + TF-IDF/title/PageRank; recency omitted)",
                parser.buildAst(query).evaluate(index), query, index, oldScorer);
        print("AFTER (field retrieval + BM25F)", CandidateResolver.resolve(index, query).candidateDocIds(),
                query, index, new BM25FScorer());
    }

    private static void print(String label, List<Integer> candidates, QueryParser.ParsedQuery query,
                              InvertedIndex index, RelevanceScorer scorer) {
        var resolved = CandidateResolver.resolve(index, query);
        System.out.println(label + "; candidates=" + candidates.size());
        for (var result : new ResultRanker().rank(candidates, resolved.queryTermFrequency(), index,
                scorer, Map.of(), 5, query.normalizedText())) {
            System.out.printf("  %.6f | %s | %s%n", result.finalScore(), result.document().getTitle(), result.document().getUrl());
        }
    }
}
