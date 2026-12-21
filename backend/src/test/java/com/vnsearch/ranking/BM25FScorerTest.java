package com.vnsearch.ranking;

import com.vnsearch.index.FieldIndex;
import com.vnsearch.index.IndexPersistence;
import com.vnsearch.index.InvertedIndex;
import com.vnsearch.model.WebDocument;
import com.vnsearch.query.CandidateResolver;
import com.vnsearch.query.QueryParser;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import java.nio.file.Path;
import java.nio.file.Files;
import java.text.Normalizer;
import java.util.List;
import java.util.Map;
import static org.junit.jupiter.api.Assertions.*;

class BM25FScorerTest {
    private final QueryParser parser = new QueryParser();
    private final BM25FScorer scorer = new BM25FScorer();
    private static WebDocument doc(int id, String title, String description, String body) {
        WebDocument doc = new WebDocument();
        doc.setDocId(id); doc.setTitle(title); doc.setMetaDescription(description); doc.setBodyText(body);
        doc.setUrl("https://test.local/" + id);
        return doc;
    }
    private InvertedIndex index(WebDocument... docs) {
        InvertedIndex index = new InvertedIndex();
        for (WebDocument doc : docs) index.addDocument(doc);
        return index;
    }
    private List<ResultRanker.RankedResult> rank(InvertedIndex index, String raw, RelevanceScorer scorer) {
        var query = parser.parse(raw);
        var resolved = CandidateResolver.resolve(index, query);
        return new ResultRanker().rank(resolved.candidateDocIds(), resolved.queryTermFrequency(), index,
                scorer, Map.of(), 20, query.normalizedText());
    }
    private BM25FScorer.Breakdown explain(InvertedIndex index, String raw, int id) {
        var query = parser.parse(raw);
        return scorer.prepareDetails(query.normalizedText(), CandidateResolver.resolve(index, query).queryTermFrequency(), index).explain(id);
    }
    private InvertedIndex football() {
        return index(doc(0, "Tin tức bóng đá hôm nay", "", "bóng đá ".repeat(5) + "thông tin ".repeat(95)),
                doc(1, "Tổng hợp tin tức thể thao", "", "bóng đá ".repeat(30) + "thông tin ".repeat(70)),
                doc(2, "Lịch thi đấu bóng đá", "", "bóng đá ".repeat(3) + "thông tin ".repeat(97)),
                doc(3, "Bóng đá", "", "bóng đá " + "thông tin ".repeat(99)),
                doc(4, "Nấu ăn", "", "thông tin ".repeat(100)));
    }

    @Test void requiredFootballOrderAndMeasuredBaseline() {
        InvertedIndex index = football();
        var query = parser.parse("bóng đá");
        var legacy = CandidateResolver.resolveConjunctive(index, query, true);
        var before = new ResultRanker().rank(parser.buildAst(query).evaluate(index), legacy.queryTermFrequency(),
                index, new ScorerFactory("tfidf",1.2,.75,0,.1,0).create(Map.of()), Map.of(),20,query.normalizedText());
        var after = rank(index, "bóng đá", scorer);
        assertEquals(3, after.get(0).document().getDocId());
        assertEquals(java.util.Set.of(0,2), java.util.Set.of(after.get(1).document().getDocId(), after.get(2).document().getDocId()));
        assertEquals(1, after.get(3).document().getDocId());
        assertEquals(1, before.get(0).document().getDocId());
        System.out.println("[football fixture] BEFORE=" + before.stream().map(r -> r.document().getDocId() + ":" + r.finalScore()).toList());
        System.out.println("[football fixture] AFTER=" + after.stream().map(r -> r.document().getDocId() + ":" + r.finalScore()).toList());
    }
    @Test void titleOnlyAndMetaOnlyAreCandidates() {
        var index = index(doc(0,"Bóng đá", "", ""), doc(1,"Khác", "Bóng đá", ""), doc(2,"Khác", "", "bóng đá"));
        assertEquals(List.of(0,1,2), rank(index,"bóng đá",scorer).stream().map(r -> r.document().getDocId()).toList());
        assertTrue(explain(index,"bóng đá",1).description() > 0);
        assertEquals(0, explain(index,"bóng đá",1).body());
    }
    @Test void bodyStuffingNeverExceedsFieldBudgetOrTitlePhrase() {
        var index = index(doc(0,"Tin bóng đá", "", ""), doc(1,"Thể thao", "", "bóng đá ".repeat(20000)));
        assertEquals(0, rank(index,"bóng đá",scorer).get(0).document().getDocId());
        assertTrue(explain(index,"bóng đá",1).body() <= .15);
    }
    @Test void titleMatchHierarchyUsesFullQueryOrder() {
        var index = index(doc(0,"Bóng đá hôm nay", "", ""), doc(1,"Tin bóng đá hôm nay mới", "", ""),
                doc(2,"Hôm nay có bóng đá", "", ""), doc(3,"Bóng đá", "", "hôm nay"), doc(4,"Thể thao","","bóng đá hôm nay"));
        assertEquals(List.of(0,1,2,3,4),rank(index,"bóng đá hôm nay",scorer).stream().map(r -> r.document().getDocId()).toList());
    }
    @Test void repeatedTitleWordsCannotFakeAllQueryTokens() {
        var index = index(doc(0,"bóng bóng bóng", "", "đá hôm nay"));
        assertEquals(1,explain(index,"bóng đá hôm nay",0).tier());
    }
    @Test void unicodeAndCaseHaveIdenticalScores() {
        var index = football();
        assertEquals(rank(index,"bóng đá",scorer),rank(index,Normalizer.normalize("BÓNG ĐÁ",Normalizer.Form.NFD),scorer));
    }
    @Test void unaccentedQueryFindsAccentedTitlesAndPrefersLiteralMatch() {
        var index = index(doc(0,"Bóng đá", "", ""), doc(1,"bong da", "", ""));
        assertEquals(List.of(1,0),rank(index,"bong da",scorer).stream().map(r -> r.document().getDocId()).toList());
        assertEquals(List.of(0,1),rank(index,"bóng đá",scorer).stream().map(r -> r.document().getDocId()).toList());
    }
    @Test void accentFallbackCanBeDisabledForRetrievalAndScoring() {
        var index = index(doc(0,"bong da", "", ""),doc(1,"Bóng đá", "", ""));
        var query = parser.parse("bóng đá");
        assertEquals(List.of(1),CandidateResolver.resolve(index,query,false).candidateDocIds());
        var strict = new BM25FScorer(new RankingSettings(.6,.2,.15,.05,false,.5,false),1.2,.75);
        assertEquals(0,strict.prepare(query.normalizedText(),Map.of("bóng_đá",1),index).score(0));
    }
    @Test void quotedPhrasesPreserveStopwordsAndCannotCrossFields() {
        var index = index(doc(0,"sách và xe", "", ""),doc(1,"sách xe", "", ""),doc(2,"sách", "xe", ""));
        assertEquals(List.of(0),CandidateResolver.resolve(index,parser.parse("\"sách và xe\"")).candidateDocIds());
        assertEquals(List.of(1),CandidateResolver.resolve(index,parser.parse("\"sách xe\"")).candidateDocIds());
    }
    @Test void missingMetadataAndEmptyQueriesAreSafe() {
        var index = index(doc(0,null,null,"bóng đá"),doc(1,null,null,null));
        assertEquals(1,rank(index,"bóng đá",scorer).size());
        for (String query : new String[]{null,"","   ","!!!"}) assertTrue(rank(index,query,scorer).isEmpty());
        assertEquals(0,scorer.score(Map.of(),0,index));
    }
    @Test void longBodyIsLengthNormalized() {
        var index = index(doc(0,"", "", "bóng đá"),doc(1,"", "", "bóng đá " + "thông tin ".repeat(20000)));
        assertTrue(explain(index,"bóng đá",0).body() > explain(index,"bóng đá",1).body());
    }
    @Test void urlOnlyMatchIsRetrievedIncludingPercentEncodedVietnamese() {
        var doc = doc(0,"", "", ""); doc.setUrl("https://test.local/b%C3%B3ng-%C4%91%C3%A1");
        var index = index(doc);
        assertEquals(1,rank(index,"bóng đá",scorer).size());
        assertTrue(explain(index,"bóng đá",0).url() > 0);
    }
    @Test void tiesUseAscendingDocIdRegardlessOfCandidateOrder() {
        var index = index(doc(0,"Bóng đá","",""),doc(1,"Bóng đá","",""));
        var query = parser.parse("bóng đá"); var resolved = CandidateResolver.resolve(index,query);
        var ranked = new ResultRanker().rank(List.of(1,0),resolved.queryTermFrequency(),index,scorer,Map.of(),1,query.normalizedText());
        assertEquals(0,ranked.get(0).document().getDocId());
    }
    @Test void fieldStateAndRankingSurvivePersistence(@TempDir Path temp) throws Exception {
        var index = football(); String file = temp.resolve("index.json").toString(); IndexPersistence.save(index,file);
        var loaded = IndexPersistence.load(file);
        assertEquals(rank(index,"bóng đá",scorer).stream().map(ResultRanker.RankedResult::finalScore).toList(),
                rank(loaded,"bóng đá",scorer).stream().map(ResultRanker.RankedResult::finalScore).toList());
        for (var field : FieldIndex.Field.values()) assertEquals(index.fieldIndex().averageLength(field),loaded.fieldIndex().averageLength(field));
        loaded.addDocument(doc(5,"Bóng đá","",""));
        assertEquals(6,loaded.getTotalDocs());
    }
    @Test void oldFormatIsRejectedWithRebuildInstruction(@TempDir Path temp) throws Exception {
        Path file = temp.resolve("old.json"); IndexPersistence.save(football(),file.toString());
        Files.writeString(file,Files.readString(file).replace("\"version\":4","\"version\":3"));
        assertThrows(java.io.IOException.class,() -> IndexPersistence.load(file.toString()));
    }
    @Test void fieldWeightsAreConfigurableAndNormalized() {
        assertArrayEquals(new double[]{.6,.2,.15,.05},new RankingSettings(60,20,15,5,true,.5,false).weights(),1e-10);
        var index = index(doc(0,"","bóng đá",""),doc(1,"","","bóng đá"));
        var bodyFirst = new BM25FScorer(new RankingSettings(0,0,1,0,true,.5,false),1.2,.75);
        // Field weights cannot override the structural description-phrase tier.
        assertEquals(0,rank(index,"bóng đá",bodyFirst).get(0).document().getDocId());
        assertThrows(IllegalArgumentException.class,() -> new RankingSettings(0,0,0,0,true,.5,false));
    }
    @Test void pageRankAndRecencyCannotReverseTitleHierarchy() {
        var index = football();
        var boosted = new ScorerFactory("bm25f",1.2,.75,100,.1,100).create(Map.of(1,1.0),Map.of(1,1000L));
        assertEquals(3,rank(index,"bóng đá",boosted).get(0).document().getDocId());
        assertEquals(1,rank(index,"bóng đá",boosted).get(3).document().getDocId());
    }
    @Test void candidatesBeyondOldLimitRemainEligible() {
        InvertedIndex index = new InvertedIndex();
        for (int i=0; i<10001; i++) index.addDocument(doc(i,"","","bóng đá"));
        index.addDocument(doc(10001,"Bóng đá","",""));
        assertEquals(10002,CandidateResolver.resolve(index,parser.parse("bóng đá")).candidateDocIds().size());
        assertEquals(10001,rank(index,"bóng đá",scorer).get(0).document().getDocId());
    }
    @Test void originalPositivePhraseKeepsQuotedTextInOrder() {
        assertEquals("bóng đá hôm nay", parser.parse("\"bóng đá\" hôm nay site:test.local -laptop").normalizedText());
        var index = index(doc(0, "Bóng đá hôm nay", "", ""));
        assertEquals(5, explain(index, "\"bóng đá\" hôm nay", 0).tier());
    }
    @Test void queryPathUsesPostingsWithoutCorpusOrBodyScan() {
        InvertedIndex index = new InvertedIndex() {
            @Override public Map<Integer, WebDocument> getAllDocuments() { throw new AssertionError("Corpus scan"); }
            @Override public String getBodyText(int id) { throw new AssertionError("Body decompression during ranking"); }
        };
        index.addDocument(doc(0, "Bóng đá", "", ""));
        var query = parser.parse("bóng đá");
        var resolved = CandidateResolver.resolve(index, query);
        assertEquals(List.of(0), resolved.candidateDocIds());
        assertTrue(scorer.prepare(query.normalizedText(), resolved.queryTermFrequency(), index).score(0) > 8);
    }
    @Test void defaultFactoryUsesBm25F() { assertInstanceOf(BM25FScorer.class,new ScorerFactory().createBase()); }

    @Test void descriptionPhraseOutranksPartialTitleAndBodyStuffing() {
        var index = index(doc(0,"bóng","",""), doc(1,"","bóng đá",""),
                doc(2,"","","bóng đá ".repeat(20000)), doc(3,"đá và bóng","",""));
        assertEquals(List.of(3,1),rank(index,"bóng đá",scorer).subList(0,2).stream().map(r -> r.document().getDocId()).toList());
        assertEquals(2,explain(index,"bóng đá",1).tier());
    }

    @Test void standardKeywordUnionRetainsPartialMatchesInEveryField() {
        var a = doc(3,"","",""); a.setUrl("https://test.local/da");
        var index = index(doc(0,"bóng","",""),doc(1,"","đá",""),doc(2,"","","bóng"),a,
                doc(4,"Bóng đá","",""));
        assertEquals(List.of(0,1,2,3,4),CandidateResolver.resolve(index,parser.parse("bóng đá")).candidateDocIds());
        assertEquals(4,rank(index,"bóng đá",scorer).get(0).document().getDocId());
    }

    @Test void phrasesRequireWordBoundariesAndRetainStopwords() {
        var index = index(doc(0,"bóng đám","",""),doc(1,"bóng đá","",""),doc(2,"và","",""));
        assertEquals(1,explain(index,"bóng đá",0).tier());
        assertEquals(5,explain(index,"bóng đá",1).tier());
        assertEquals(List.of(2),CandidateResolver.resolve(index,parser.parse("và")).candidateDocIds());
    }

    @Test void allRequestedQueriesUseSameGenericTierRules() {
        for (String raw : List.of("bóng đá","công nghệ","trí tuệ nhân tạo","kinh tế Việt Nam","thời tiết")) {
            var index = index(doc(0,raw,"",""),doc(1,"Tin " + raw,"",""),doc(2,"",raw,""),doc(3,"","",raw.repeat(100)));
            assertEquals(List.of(0,1,2,3),rank(index,raw,scorer).stream().map(r -> r.document().getDocId()).toList());
        }
    }

    @Test void diagnosticsNeverScanCorpusOrDecompressBodies() {
        var index = new InvertedIndex() {
            @Override public Map<Integer,WebDocument> getAllDocuments() { throw new AssertionError("corpus scan"); }
            @Override public String getBodyText(int id) { throw new AssertionError("body scan"); }
        };
        index.addDocument(doc(0,"Bóng đá","",""));
        index.addDocument(doc(1,"Bóng đá","",""));
        var query = parser.parse("bóng đá");
        var report = com.vnsearch.service.SearchDiagnostics.explain("bóng đá",query,
                CandidateResolver.resolve(index,query),index,scorer,true,List.of(0),1,1);
        assertEquals(2,report.get("candidateCountBeforeFiltering"));
        assertEquals(2,report.get("candidateCountAfterFiltering"));
        assertTrue(report.get("documents").toString().contains("outside requested page"));
    }

    @Test void multiWordAccentedQueryRejectsSingleCommonWordAndCrossDiacriticNoise() {
        var index = index(
                doc(0, "Tin tức TP HCM 24h mới nhất, báo Sài Gòn mới hàng ngày", "", "Cập nhật tin tức mỗi ngày."),
                doc(1, "Cựu trưởng công an phường bỏ trốn", "", "Công an điều tra vụ án ngày 15 tháng 10."),
                doc(2, "Hành động lạ của thủ môn Lào", "", "Thủ môn bắt bóng trong ngày thi đấu."),
                doc(3, "Thực đơn món ăn mỗi ngày cho gia đình", "", "Gợi ý các món ăn mỗi ngày ngon dễ làm."),
                doc(4, "50 món ăn gia đình dễ làm", "", "Tổng hợp công thức nấu các món ăn ngon."),
                doc(5, "mon an moi ngay cho gia dinh", "", "thuc don mon an moi ngay de lam"));

        var ranked = rank(index, "món ăn mỗi ngày", scorer);
        var ids = ranked.stream().map(r -> r.document().getDocId()).toList();
        assertEquals(List.of(3, 5, 4), ids);
        assertFalse(ids.contains(0), "Single common syllable 'ngày' + cross-diacritic 'mới' must not match");
        assertFalse(ids.contains(1), "Unrelated 'công an' + 'ngày' must not match accented 'món ăn mỗi ngày'");
        assertFalse(ids.contains(2), "Cross-diacritic 'thủ môn' must not match 'món'");
    }

    @Test void unaccentedMultiWordQueryStillFindsAccentedVietnameseDocuments() {
        var index = index(
                doc(0, "Thực đơn món ăn mỗi ngày cho gia đình", "", "Gợi ý món ăn ngon mỗi ngày."),
                doc(1, "Tin tức thể thao quốc tế", "", "Giải bóng đá châu Âu."));

        var ranked = rank(index, "mon an moi ngay", scorer);
        assertEquals(List.of(0), ranked.stream().map(r -> r.document().getDocId()).toList());
    }

    @Test void crossDiacriticWordsDoNotMatchAccentedQueryTierOrScore() {
        var index = index(
                doc(0, "Môn an", "", "Môn học an toàn"),
                doc(1, "Món ăn", "", "Công thức nấu món ăn ngon"));

        assertEquals(1, explain(index, "món ăn", 0).tier());
        assertEquals(5, explain(index, "món ăn", 1).tier());
        assertEquals(1, rank(index, "món ăn", scorer).get(0).document().getDocId());
    }

    @Test void adjacentBigramProximityOutranksScatteredTerms() {
        var index = index(
                doc(0, "Gợi ý thực đơn gia đình", "", "Đây là món canh cho gia đình vị ngon cuối ngày."),
                doc(1, "Gợi ý thực đơn gia đình", "", "Tổng hợp các món ngon cho bữa cơm mỗi ngày."));

        var ranked = rank(index, "món ngon mỗi ngày", scorer);
        assertEquals(List.of(1, 0), ranked.stream().map(r -> r.document().getDocId()).toList());
    }

    @Test void compoundWordHomNayAloneCannotMatchHomNayAnGi() {
        var index = index(
                doc(0, "Cứ bảo không biết hôm nay ăn gì, xem 15 mâm cơm ngon", "", "Bếp Eva gợi ý hôm nay ăn gì cho gia đình."),
                doc(1, "Tin bóng đá Việt Nam - Lịch thi đấu, bảng xếp hạng hôm nay", "", "Lịch thi đấu V-League hôm nay rất hấp dẫn."),
                doc(2, "Video - Clip tin tức nhanh, nóng 24h mới nhất hôm nay", "", "Cư dân mong điều gì hôm nay."),
                doc(3, "Ngày hôm qua", "", "Hôm nay là ngày nghỉ lễ cùng gia đình."),
                doc(4, "Gợi ý thực đơn cơm trưa", "", "Hôm nay nấu món gì để cả nhà ăn ngon miệng."));

        var ranked = rank(index, "hôm nay ăn gì", scorer);
        var ids = ranked.stream().map(r -> r.document().getDocId()).toList();
        assertEquals(List.of(0, 4), ids);
        assertFalse(ids.contains(1), "Football page with only 'hôm nay' must not match 'hôm nay ăn gì'");
        assertFalse(ids.contains(2), "News video page with only 'hôm nay' + stopword 'gì' must not match");
        assertFalse(ids.contains(3), "Story page with only 'hôm nay' must not match");
    }

    @Test void giaVangHomNayRejectsSportsAndRanksGoldPhraseAboveScatteredMatches() {
        var index = index(
                doc(0, "Giá Vàng Hôm Nay: PNJ, SJC, DOJI mới nhất", "", "Giá vàng hôm nay SJC tăng mạnh."),
                doc(1, "Giá vàng | VOV.VN", "", "Giá vàng thế giới. Giá vàng hôm nay 26/11 tăng mạnh."),
                doc(2, "Tin bóng đá Việt Nam - Lịch thi đấu, bảng xếp hạng hôm nay", "",
                        "Đánh giá đội tuyển hôm nay, trọng tài rút thẻ vàng trong hiệp hai."),
                doc(3, "Thể thao - tin tức mới nhất, lịch thi đấu hôm nay", "", "Tin tức thể thao hôm nay cập nhật liên tục."),
                doc(4, "Thị trường tài chính sáng thứ hai", "", "Cập nhật giá vàng hôm nay tại PNJ và DOJI ổn định."));

        var ranked = rank(index, "giá vàng hôm nay", scorer);
        var ids = ranked.stream().map(r -> r.document().getDocId()).toList();
        assertFalse(ids.contains(3), "Sports page without 'giá' and 'vàng' must be excluded");
        // Real gold articles (0, 1, 4) must ALL outrank the sports page (2) that only
        // incidentally mentions "đánh giá" + "thẻ vàng" alongside "hôm nay" in its title.
        assertEquals(List.of(0, 1, 4), ids.subList(0, 3));
    }

    @Test void unaccentedTier1QueryIsNotHijackedByEnglishWordsOrUrlSlugs() {
        var englishDoc = doc(0, "HANIFF 2026 positions Vietnamese cinema", "", "Cinema can grow and don new styles.");
        englishDoc.setUrl("https://en.test.local/thuc-don-giam-can-cinema");
        var weatherDoc = doc(1, "Miền Bắc đón không khí lạnh, thời tiết giảm thấp", "", "Nhiệt độ giảm mạnh.");
        weatherDoc.setUrl("https://test.local/don-khong-khi-lanh-giam-thap-can");
        var realDoc = doc(2, "Nữ MC ăn đủ 3 bữa, giảm cân sau 6 tuần", "", "Thực đơn giảm cân an toàn cho mọi người.");
        var index = index(englishDoc, weatherDoc, realDoc);

        var ranked = rank(index, "thuc don giam can", scorer);
        assertEquals(2, ranked.get(0).document().getDocId());
    }

    @Test void ngangToneSyllableInAccentedQueryDoesNotMatchDifferentAccent() {
        var index = index(
                doc(0, "Giáo dục - Chuyên trang thông tin 1000 năm Thăng Long - Hà Nội", "", "Tin giáo dục Hà Nội."),
                doc(1, "Hà Nội xây dựng hệ sinh thái giao thông thông minh", "", "Giao thông Hà Nội cải thiện."));

        assertEquals(1, explain(index, "giao thông Hà Nội", 0).tier());
        assertEquals(3, explain(index, "giao thông Hà Nội", 1).tier());
        assertEquals(List.of(1), rank(index, "giao thông Hà Nội", scorer).stream().map(r -> r.document().getDocId()).toList());
    }

    @Test void compoundWordRequiresAdjacencyInMultiWordQueries() {
        var index = index(
                doc(0, "Dấu hiệu bệnh thận thường gặp", "", "Người bệnh thường đi tiểu đêm và viêm đường tiết niệu."),
                doc(1, "Kiểm soát bệnh tiểu đường tại nhà", "", "Chế độ ăn cho người bệnh tiểu đường rất quan trọng."),
                doc(2, "Nỗi sợ AI không dừng ở chuyện mất việc làm", "", "Nhiều người làm việc quên ngủ vì lo lắng cách trị stress."));

        assertEquals(List.of(1), rank(index, "bệnh tiểu đường", scorer).stream().map(r -> r.document().getDocId()).toList());
        assertTrue(rank(index, "cách trị mất ngủ", scorer).isEmpty());
    }
}
