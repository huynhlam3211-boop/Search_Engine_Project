# CocCoc-Plus search investigation — 7 December 2026

The four-result failure was caused primarily by loading the wrong corpus. The live backend on port 8080 loaded `data/index.json`, containing the 40-document VnExpress seed, while the actual local crawl was `data/crawled-multi.json` with 11,058 documents. The server's default source filename was `data/crawled-documents.json`, which did not exist. Startup returned immediately for any nonempty index, without checking its corpus provenance. A separate 11,058-document `index-bm25f.json` existed but was never selected by the running server.

There were no exact `bóng đá` title or description matches in those 40 documents. Ranking changes could not recover the missing pages. The original live API response is preserved in [api-before.json](api-before.json). The original backend PID was 37292, launched by Maven PID 22400; both were replaced. [runtime-before.json](runtime-before.json) records their command lines. A release JAR from 28 November also existed, so verification used a newly packaged JAR and an explicit process identity.

The final backend is PID **21416**, serving port **8080**, using the **11,058-document v4 index** at `backend/data/index.json` and scorer `BM25F (strict tiers v2; 60/20/15/5 configurable fields)`. Its API diagnostics identify the scorer, process, index, and corpus. [runtime-rebuild.log](runtime-rebuild.log) records the initial rebuild; [runtime-after.log](runtime-after.log) records the final restart loading the persisted index in about 8.4 seconds, without rebuilding. Build hashes and test results are in [build-and-tests.json](build-and-tests.json).

**Offline corpus audit**

Counts use NFC, case-insensitive normalization and complete phrase boundaries, retaining accents. Hostnames have a leading `www.` removed; the hostname count includes subdomains and does not mean 53 independent publishers. Index snapshots are derived copies, so their document counts should not be added to the raw corpus count.

| Stored source / snapshot | Documents | Hostnames | Title phrase | Description phrase | Body phrase |
| --- | ---: | ---: | ---: | ---: | ---: |
| `seed-documents.json` | 40 | 4 | 0 | 0 | 1 |
| `crawled-multi.json` | 11,058 | 53 | 24 | 37 | 919 |
| Original active `index.json`, v4 | 40 | 4 | 0 | 0 | 1 |
| Unused `index-bm25f.json`, v4 | 11,058 | 53 | 24 | 37 | 919 |
| `index-crawled-20261128-2109.json`, v3 | 11,058 | 53 | 24 | 37 | 919 |
| `index-crawled-local.json`, v3 | 1,028 | 47 | 0 | 3 | 88 |
| `index.json.bak`, v3 | 40 | 4 | 0 | 0 | 1 |
| Final active `index.json`, v4 | 11,058 | 53 | 24 | 37 | 919 |

The audit ran before replacement of the active index. [corpus-audit.json](corpus-audit.json) includes every source, hostname distribution, missing fields, and five representative titles/URLs per matching category. Examples actually found in the raw crawl:

| Matching field | Stored title | Stored URL |
| --- | --- | --- |
| Title | Nhận định bóng đá - Soi kèo, tỷ lệ, dự đoán kết quả hôm nay | https://thanhnien.vn/the-thao/du-doan-bong-da.htm |
| Title | Trực tiếp bóng đá - Link xem và tường thuật bóng đá trực tuyến | https://vietnamnet.vn/the-thao/xem-truc-tiep-bong-da |
| Description | Lịch thi đấu bóng đá \| VOV.VN | https://english.vov.vn/the-thao/lich-thi-dau-bong-da |
| Description | Tin chuyển nhượng bóng đá mới nhất - Thông tin thị trường | https://thanhnien.vn/the-thao/tin-chuyen-nhuong.htm |
| Body | TP Hồ Chí Minh lấy mẫu ADN, tìm danh tính liệt sỹ | https://www.vietnamplus.vn/tp-ho-chi-minh-thap-hy-vong-tim-lai-danh-tinh-liet-sy-bang-giam-dinh-adn-post1147839.vnp |
| Body | Tin tức, bài hát, video clip mới về âm nhạc - Tuổi Trẻ Online | https://tuoitre.vn/giai-tri/am-nhac.htm |

Body-only examples illustrate retained sidebar/related-news text. Their body mentions do not establish article relevance and must not outrank title matches.

**Runtime pipeline and exact code locations**

Paths below are relative to the repository root. Java classes are under `backend/src/main/java/com/vnsearch/`.

| Stage | File / method | Observed behavior |
| --- | --- | --- |
| Query submission | `desktop-app/src/renderer/src/components/AddressBar.tsx`: `handleSubmit`; `NewTabPage.tsx`: `runSearch`; `store/searchViewStore.ts`: `runSearch` | Stores the requested query in the web search view. |
| Frontend HTTP | `desktop-app/src/renderer/src/components/SearchResultList.tsx`; `lib/searchApi.ts`: `search`, `getJson` | Calls `http://localhost:8080/api/search?q=...&page=...&size=10`. |
| REST | `controller/SearchController.java`: `search` | Validates pagination and passes optional `debug` to the facade. |
| Orchestration/cache | `service/SearchEngineFacade.java`: `search` | Parses, retrieves, ranks, paginates; debug bypasses LRU reads/writes. Reindex/restart refresh the LRU. |
| Normalization | `ranking/SearchText.java`: `normalize`, `syllables`, `fold`; `index/VietnameseTokenizer.java`: `tokenize` | NFC, lowercase, Unicode letter/number boundaries; accent folding includes `đ` → `d`. |
| Parsing | `query/QueryParser.java`: `parse`, `buildAst` | Dictionary query token for football is `bóng_đá`; original normalized positive phrase remains `bóng đá`. |
| Index lookup | `index/FieldIndex.java`: `postings`, `frequency`, `matchesPhrase`; `FieldCandidateIndex.java`: `lookup` | Separate title/description/body/decoded-URL positions and lengths; exact and accent-folded postings. |
| Candidate retrieval | `query/CandidateResolver.java`: `resolve`, `resolveConjunctive`; `query/PostingListMerger.java`: `union`, `intersect` | Standard keyword syllables union across all fields. Explicit quoted/boolean/site/exclusion syntax retains its constraints. Sorted posting merges deduplicate IDs. |
| Ranking | `ranking/BM25FScorer.java`: `prepareDetails`, `Prepared.explain`, `tier`; `ranking/ResultRanker.java`: `rank` | Assigns tier, computes field scores, scores every candidate, then uses the handwritten `MinHeap.topK`. |
| Snippets | `ranking/SnippetBuilder.java`: `build`; `QuerySyllables.java` | Decompresses only selected top-K bodies. Syllable highlighting explains separate `<mark>bóng</mark>` and `<mark>đá</mark>` tags; these tags do not indicate how phrase retrieval works. |
| Rendering | `desktop-app/src/renderer/src/lib/searchApi.ts`: `normalizeResult`, `search`; `components/SearchResultList.tsx` | Maps response DTOs and renders `response.results.map` in server order. No additional web-result sort, score transform, or relevance filter. |

The crawler is not failing to collect all relevant titles: 24 already exist locally. `crawler/MultiDomainCrawlRunner.main` defaults to `data/crawled-multi.json`, schedules Vietnamese/English seeds through the existing frontier/domain/depth/page rules, and persists via `ContentStorage.saveToJson`. `crawler/ContentParser.parse` extracts URL, HTML title, description (`meta[name=description]`, falling back to `og:description`), and cleaned body. `model/WebDocument` stores those fields. The filename mismatch and early index return disconnected that corpus from serving.

**Implemented changes**

| Files / methods changed in this investigation | Purpose |
| --- | --- |
| `service/SearchEngineFacade.java`: `loadCorpus`, `buildStoreChain`, `persistIndex`, `reindex`, crawl callback, `search`, `getStats` | Select configured crawl → multi-domain fallback → seed before accepting an index; bind persisted index to source; consistent reindex behavior; opt-in diagnostics and identity. |
| `storage/IndexSource.java`: `fingerprint`, `matches`, `save` | Startup-only absolute-source-path/size/modification-time manifest. Missing or changed source identity forces rebuild; this does not hash corpus contents on each request. |
| `storage/JsonDocumentStore.java`: `path`, `hasDocuments` | Peek only at the JSON array header to skip empty sources without loading the corpus or repeatedly invalidating a fallback index. |
| `index/IndexPersistence.java`: `save` | Write to a temporary sibling and replace the index atomically where supported; do not destroy a good index on a failed write. |
| `query/CandidateResolver.java`: `resolve`, `resolveConjunctive` | Keep partial standard-keyword matches across all fields; retain stopwords for standard lookup; preserve advanced query constraints. The existing candidate cap remains disconnected. |
| `ranking/BM25FScorer.java`: `Prepared.explain`, `tier`; `RankingSettings.java`; `ranking/ResultRanker.java`: `rank` | Explicit requested tiers 5/4/3/2/1, weighted saturated/length-normalized fields, accent priority, quality tie-breaker, deterministic document-ID tie-breaker. |
| `service/SearchDiagnostics.java`: `explain`; `controller/SearchController.java`: `search`; `model/SearchResponse.java` | Optional JSON diagnostics; regular response retains existing fields and omits diagnostics. |
| `application.properties`, `.gitignore` | Configurable multi-domain fallback, field weights, debug mode; ignore local source manifests. |
| Backend and frontend test files; `scripts/` audit/capture/verification/evidence tools | Regression coverage and reproducible offline/live evidence. |

This work reuses the previous field-aware v4 implementation (`FieldIndex`, `FieldCandidateIndex`, `SearchIndex`, original-positive-text parsing, and index serialization). Those files were already present as local changes when the investigation began. Existing unrelated Electron launcher and other workspace edits were preserved.

There is no production corpus scan. Retrieval reads query posting lists; ranking reads candidate metadata and term frequencies. Bodies are decompressed only to generate top-K snippets. Tests make `getAllDocuments()` and body decompression throw during retrieval/scoring/diagnostics to enforce that boundary. The standalone audit and runtime verification scripts intentionally read the corpus once offline.

Each field preserves syllable positions independently, including stopwords. `bóng đá` is represented by positional `bóng` and `đá` postings in each field, alongside the legacy dictionary token stream (`bóng_đá` when segmented together). Exact phrases use adjacent positions, retain order, and cannot bridge title/description/body boundaries. They do not require a separate posting for every possible phrase. Percent-encoded Vietnamese URL tokens are decoded before field indexing. Existing v3 snapshots are not silently loaded as v4.

Ranking uses tier 5 for normalized exact title, 4 for title phrase, 3 for all title tokens, 2 for description phrase, and 1 for other relevant matches. The field weights default to 60/20/15/5. For each field, term frequency is saturated with `tf / (tf + k1 * (1 - b + b * length / averageLength))`; IDF-weighted field values are normalized and summed. Folded term contributions are discounted by 0.5. Within a tier, an exact-accent precision band precedes the bounded weighted field sum. The comparator is tier → accent-aware field score → existing PageRank/recency quality → ascending document ID. Quality does not multiply relevance or override tiers. The API scalar encodes these bands as `2 * tier + fieldScore`; individual contributions remain visible in diagnostics.

**Actual before/after API results**

Before, `bóng đá` returned four documents, all on `vnexpress.net`; the first was “Hành động lạ của thủ môn Lào khi thua Malaysia - Báo VnExpress Thể thao” (score 0.1190784583). None of the four titles contained the phrase. The after response starts with:

| Position | Stored title | Tier | API score | URL |
| --- | --- | ---: | ---: | --- |
| 1 | Bóng đá | 5 | 11.6807370419 | https://www.vietnamplus.vn/thethao/bongda |
| 2 | Trực tiếp bóng đá - Link xem và tường thuật bóng đá trực tuyến | 4 | 9.6760963102 | https://vietnamnet.vn/the-thao/xem-truc-tiep-bong-da |
| 3 | Bóng đá Việt Nam - Tin tức bóng đá trong nước cập nhật liên tục 24h | 4 | 9.6582824943 | https://vietnamnet.vn/the-thao/bong-da-viet-nam |

The first document is ID 4145. Weighted contributions: title 0.4166357919, description 0.1332870933, body 0.1308141567, URL 0; exact accents true; field score 1.6807370419 including the precision band; quality tie-breaker 0.2185236172. Every one of the 24 literal title-phrase documents survived retrieval.

| Query | Before results | After candidates | Literal title-phrase documents | Current first title |
| --- | ---: | ---: | ---: | --- |
| bóng đá | 4 | 8,410 | 24 | Bóng đá |
| công nghệ | 14 | 8,492 | 166 | Công nghệ |
| trí tuệ nhân tạo | 1 | 8,676 | 11 | Trí tuệ nhân tạo - Tuổi Trẻ Online |
| kinh tế Việt Nam | 9 | 9,088 | 2 | Kinh tế Việt Nam 10 tháng: Tăng tốc hướng tới mục tiêu 10% |
| thời tiết | 7 | 6,931 | 7 | Thời tiết – dự báo thời tiết hôm nay và ngày mai - Tuổi Trẻ Online |

Counts are not a relevance guarantee: standard search now keeps any query-token match, including accent aliases. An exact phrase exists in far fewer documents. Large candidate totals are especially affected by common syllables, sidebar text, and folded `đá`/`da` variants.

For `bóng đá`, per-field candidate unions are title **282**, description **1,533**, body **8,396**, URL **241**; these overlap. Deduplicated candidates before and after filtering are **8,410**. There is no score threshold, candidate cap, or pre-ranking top-K. A constrained real request, `"bóng đá" site:vietnamnet.vn`, narrows 8,410 posting-union candidates to **10**, with explicit site/boolean/phrase exclusion reasons. The page boundary is reported separately as “outside requested page after ranking.”

[api-after.json](api-after.json) preserves returned results and page explanations for all five queries. The complete actual responses, including every field posting-match ID and all candidate explanations, are losslessly compressed in [api-after-full.json.gz](api-after-full.json.gz). [runtime-verification.json](runtime-verification.json) records live comparisons, pagination checks, all title-match eligibility checks, uppercase/NFD equivalence, unaccented-query checks, and constrained-query exclusion examples.

**Executed checks**

- `backend/.\mvnw.cmd test`: **551 tests, 0 failures, 0 errors, 0 skipped; BUILD SUCCESS**. This includes 26 BM25F regression tests, corpus selection/freshness/reindex/cache tests, and real HTTP API integration tests. Nested JUnit test cases are counted from `<testcase>` records in the evidence collector.
- `backend/.\mvnw.cmd -q -DskipTests package`: passed after releasing the Windows lock on the running JAR. Final SHA-256 is recorded in `build-and-tests.json`.
- `desktop-app/npm.cmd test -- --run src/renderer/src/lib/searchApi.test.ts`: **13 passed**, including preservation of backend order despite higher secondary quality for a later result.
- `desktop-app/npm.cmd run build`: both TypeScript projects and Electron/Vite production bundles passed.
- `node scripts/verify-search-runtime.mjs`: real HTTP checks passed for all five requested queries, normal versus debug response equality, page sizes 10/100, page 2, full-candidate comparator ordering, every literal title-phrase document remaining eligible, uppercase/NFD, unaccented forms, and site constraints.
- `git diff --check`: passed.

Tests cover exact/title phrase/all-title tiers, title-only/description-only/body-only/URL-only retrieval, description priority over partial title, stuffing, 10,002 candidates with the exact title at the last ID, no corpus/body scan during scoring, field persistence, phrase boundaries and stopwords, NFC/NFD/case, accent fallback and disabling it, weight validation, deterministic ties, PageRank/recency bounds, and all five generic query strings. The legacy TF-IDF fixture baseline still puts the stuffed body first; the fixed scorer puts the exact title first. The real before/after snapshots above are the evidence for the production change.

**Rebuild, recrawl, and remaining limits**

The active index was rebuilt from the existing corpus once and successfully reused after restart. No recrawl is required to restore these relevant titles, and the corpus and old snapshots were retained. The source manifest intentionally uses file metadata; a file changed while preserving its exact path, size, and modification time would require an explicit reindex.

The corpus still has 87 missing titles, 681 missing descriptions, and 75 missing bodies, plus related-link/sidebar text and English pages. Improving those pages would require targeted extraction work or recrawling, independently of this fix. Broad partial/folded candidate unions can include weak matches; the strict tiers protect the leading results. Debug payloads explain every query candidate and can be large; normal requests omit them.

Electron's source path and preserved server order were verified, its existing four-result screen was observed, and its production build passed. Updated visual verification could not be completed because desktop input repeatedly interrupted automation and the Electron window was minimized. No claim is made that the refreshed UI was visually verified. Resubmitting a query is necessary to replace a response already held in React state; the backend LRU has been reset and normal live requests are verified. The separate image preloader still points at the configured primary crawl filename; its missing-image-store startup message is outside this web-search fix.

To reproduce from the repository root, run `node scripts/capture-search-api.mjs after`, then `node scripts/verify-search-runtime.mjs`. Enable detailed diagnostics using `/api/search?q=b%C3%B3ng%20%C4%91%C3%A1&debug=true`, or `app.ranking.debug=true` globally. Run the corpus audit only offline, for example `node --max-old-space-size=4096 scripts/audit-search-corpus.mjs "bóng đá" backend/data/crawled-multi.json`. The audit output describes the files at the time it runs; the saved initial audit preserves the original small-index finding.
