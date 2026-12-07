package com.vnsearch.service;

import com.vnsearch.crawler.ContentStorage;
import com.vnsearch.index.IndexPersistence;
import com.vnsearch.index.VietnameseTokenizer;
import com.vnsearch.model.WebDocument;
import com.vnsearch.ranking.PageRankService;
import com.vnsearch.ranking.ScorerFactory;
import com.vnsearch.storage.IndexSource;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import org.springframework.test.util.ReflectionTestUtils;

import java.nio.file.Path;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

class CorpusSelectionTest {
    @TempDir Path temp;

    private WebDocument doc(String title, String url) {
        var doc = new WebDocument();
        doc.setTitle(title); doc.setUrl(url); doc.setBodyText("");
        return doc;
    }

    private SearchEngineFacade facade(IndexBuilder builder) {
        var facade = new SearchEngineFacade(new VietnameseTokenizer(),builder,mock(SuggestionService.class),
                mock(CrawlJobManager.class),new ScorerFactory(),new PageRankService());
        ReflectionTestUtils.setField(facade,"indexDataPath",temp.resolve("index.json").toString());
        ReflectionTestUtils.setField(facade,"crawledDataPath",temp.resolve("crawled-documents.json").toString());
        ReflectionTestUtils.setField(facade,"fallbackDataPath",temp.resolve("crawled-multi.json").toString());
        ReflectionTestUtils.setField(facade,"seedDataPath",temp.resolve("seed.json").toString());
        ReflectionTestUtils.setField(facade,"cacheSize",10);
        return facade;
    }

    @Test void multiDomainCorpusReplacesNonemptySeedIndexAndFreshIndexIsReused() throws Exception {
        var builder = spy(new IndexBuilder(new VietnameseTokenizer()));
        var seed = List.of(doc("Old seed","https://seed.local/"));
        ContentStorage.saveToJson(seed,temp.resolve("seed.json").toString());
        IndexPersistence.save(builder.build(seed),temp.resolve("index.json").toString());
        var corpus = List.of(doc("Bóng đá","https://a.local/"), doc("Tin bóng đá","https://b.local/"));
        java.nio.file.Files.writeString(temp.resolve("crawled-documents.json"), "[  ]\n");
        ContentStorage.saveToJson(corpus,temp.resolve("crawled-multi.json").toString());
        var first = facade(builder);
        first.init();
        assertEquals(2,first.getIndexedDocumentCount());
        assertEquals("Bóng đá",first.search("bóng đá",1,10).results().get(0).title());
        assertTrue(IndexSource.matches(temp.resolve("index.json").toString(),temp.resolve("crawled-multi.json").toString()));
        clearInvocations(builder);
        var second = facade(builder);
        second.init();
        assertEquals(2,second.getIndexedDocumentCount());
        verify(builder,never()).build(anyList());

        // Updating the same source invalidates an otherwise valid v4 index.
        ContentStorage.saveToJson(List.of(doc("Thời tiết","https://c.local/")),temp.resolve("crawled-multi.json").toString());
        var third = facade(builder);
        third.init();
        assertEquals(1,third.getIndexedDocumentCount());
        assertEquals("Thời tiết",third.search("thời tiết",1,10).results().get(0).title());
        verify(builder).build(anyList());
    }

    @Test void reindexUsesSameMultiDomainFallbackAndClearsSearchCache() throws Exception {
        ContentStorage.saveToJson(List.of(doc("Bóng đá","https://a.local/")),temp.resolve("crawled-multi.json").toString());
        var facade = facade(new IndexBuilder(new VietnameseTokenizer()));
        facade.init();
        assertEquals(1,facade.search("bóng đá",1,10).totalResults());
        ContentStorage.saveToJson(List.of(doc("Thời tiết","https://b.local/")),temp.resolve("crawled-multi.json").toString());
        facade.reindex();
        assertEquals(0,facade.search("bóng đá",1,10).totalResults());
        assertEquals(1,facade.search("thời tiết",1,10).totalResults());
    }
}
