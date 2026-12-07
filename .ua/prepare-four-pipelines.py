from pathlib import Path
import re
root=Path(__file__).resolve().parent.parent
learning=root/'.ua/learning'
combined=(learning/'02-indexing-query-and-ranking.md').read_text(encoding='utf-8')
crawl=(learning/'01-crawling-and-backend.md').read_text(encoding='utf-8')
def sections(text):
    parts=re.split(r'(?=^## \d+\.)',text,flags=re.M)
    return {int(re.match(r'## (\d+)\.',p)[1]):p for p in parts if p.startswith('## ')}
c=sections(crawl);s=sections(combined)
overview='These lessons follow actual source declarations and call paths. Examples are source/test-derived walkthroughs, not live-crawl or benchmark claims. Follow each linked method in source; supporting data structures are explained within its pipeline.\n\n'
def write(name,title,intro,parts,exercises):
    text='# '+title+'\n\n'+intro+'\n\n'+overview+''.join(parts)+'\n## Practice: beginner to advanced\n\n'+exercises+'\n'
    (learning/name).write_text(text,encoding='utf-8')
write('01-crawling-pipeline.md','1. Crawling pipeline',
      'Goal: trace one URL until it becomes a saved WebDocument with text and outlinks. Begin with the CLI entry, then workers, then concurrency and scheduling.',
      [c[i] for i in [3,4,5,6,7,9]],
      '1. Follow MultiDomainCrawlRunner.main into CrawlerService.crawl. Identify the real externally wired entry; facade crawl methods have no controller route in this checkout.\n2. Trace workerLoop → processPage for a successful page and a duplicate body.\n3. Draw front queues, host back queues, and the ready heap for two hosts.\n4. Explain synchronized URL check-and-add versus the concurrent content-fingerprint set.\n5. Read the existing UrlFrontierTest and InProcessCrawlEventBusTest; explain delayed hosts and subscriber failure isolation.\n6. Analyze checkpoint snapshot size and why corpus persistence and derived-index persistence are different operations.')
write('02-indexing-pipeline.md','2. Indexing pipeline',
      'Goal: trace a saved document into term keys, sorted postings, frequencies, positional arrays, and the persisted index.',
      [s[i] for i in [2,3,4]],
      '1. Draw the index maps for two documents using the explicit Posting examples in source.\n2. Trace both InvertedIndex.addDocument overloads and explain increasing IDs.\n3. Fill MaxWeightSegmenter best/trace arrays for a test-supplied dictionary.\n4. Distinguish term frequency, document frequency, document length, and positional alias memory.\n5. Trace CompressedPostings.of → VByteCodec → toPostings; distinguish disk encoding from live query storage.\n6. Derive build time including sorting, text normalization, compression, and bounded parallel batches. Read InvertedIndexTest, MaxWeightSegmenterTest and CompressedPostingsTest as executable specifications.')
write('03-query-processing-pipeline.md','3. Query processing pipeline',
      'Goal: trace a raw query into ParsedQuery, an actual QueryNode tree, filtered candidates, and the original positive query-frequency map.',
      [s[5]],
      '1. Start at SearchController.search and SearchEngineFacade.search; take the cache-miss branch.\n2. Read QueryParser.parse and buildAst. List supported syntax without assuming a general Boolean grammar.\n3. Hand-merge two sorted posting lists, then follow AndNode and PhraseNode to their actual merger calls.\n4. Trace positional phrase checks and explain normalized positions after stopword removal.\n5. Trace an empty implicit AND through CandidateResolver.relaxAndRetry, retaining phrase/OR/exclusion/site constraints.\n6. Explain why first-10000 document truncation can change the best possible ranking. Use QueryParserTest, QueryAstTest and CandidateResolverTest to check these behaviors.')
write('04-ranking-algorithms.md','4. Ranking algorithms',
      'Goal: compare the exact TF-IDF and BM25 implementations, trace decorators, compute PageRank, and understand top-N selection plus snippets.',
      [s[i] for i in [6,7,8]],
      '1. Read ScorerFactory.createBase and the checked-in properties; TF-IDF is the default, BM25 is configurable.\n2. Compute one score using the exact test fixture and identify query-frequency handling.\n3. Trace prepare once per query and score once per candidate.\n4. Derive the PageRank/title/recency multipliers in decorator order.\n5. Draw the incoming CSR graph and one power-iteration step, including dangling mass.\n6. Explain MinHeap.topK and the ranker\'s separate O(C) scored-candidate list.\n7. Follow page 3,size10: select up to30, generate selected snippets, then slice10.\n8. Read TfIdfScorerTest, BM25ScorerTest, PageRankServiceTest, ScorerDecoratorTest and ResultRankerTest; distinguish correctness assertions from measured retrieval quality.')
roadmap='''# CocCoc-Plus — lộ trình học 4 pipeline

Phạm vi học: **Crawling → Indexing → Query processing → Ranking**. Backend và cấu trúc dữ liệu được dùng làm ngữ cảnh khi cần; Electron không nằm trong lộ trình này. Bốn chương chi tiết giữ thuật ngữ và diễn giải tiếng Anh để đối chiếu trực tiếp với source; tour và ghi chú từng file hướng dẫn bằng tiếng Việt.

## Cách học

Đi hết một lượt từ đầu vào đến đầu ra trước, rồi mới quay lại từng thuật toán. Ở mỗi phương thức, ghi ba điều: dữ liệu nhận vào, dữ liệu trả ra/thay đổi, và phương thức được gọi tiếp theo. Các liên kết trỏ đến declaration thật trong checkout. Ví dụ minh họa được phân biệt với kết quả chạy test; không có số đo benchmark mới được suy ra từ comment.

| Thứ tự | Chương | Câu hỏi phải trả lời được |
|---|---|---|
| 1 | [Crawling pipeline](01-crawling-pipeline.md) | Một URL trở thành tài liệu có nội dung và outlinks như thế nào? |
| 2 | [Indexing pipeline](02-indexing-pipeline.md) | Tài liệu trở thành term, posting và vị trí xuất hiện như thế nào? |
| 3 | [Query processing pipeline](03-query-processing-pipeline.md) | Chuỗi người dùng nhập trở thành tập docId ứng viên như thế nào? |
| 4 | [Ranking algorithms](04-ranking-algorithms.md) | Các ứng viên được chấm điểm, chọn top-N và tạo snippet như thế nào? |

```mermaid
flowchart LR
  U[Seed URLs] --> C[CrawlerService.crawl]
  C --> D[WebDocument corpus]
  D --> B[IndexBuilder.build]
  B --> I[InvertedIndex]
  Q[Raw query] --> P[QueryParser.parse]
  P --> R[CandidateResolver.resolve]
  I --> R
  R --> K[ResultRanker.rank]
  I --> K
  K --> O[Top-N, snippets, page]
```

## 1. Crawling — từ cơ bản đến nâng cao

**Bước đầu:** đọc `MultiDomainCrawlRunner.main` → `CrawlerService.crawl` → `workerLoop` → `processPage`. Đầu vào là seed URL/corpus cũ; đầu ra là tập `WebDocument`. Query tìm kiếm không tự crawl web.

**Hiểu luồng:** theo URL qua frontier, robots/downloader, parser, kiểm tra ngôn ngữ, chống trùng nội dung và lưu tài liệu. Sau đó `publishPage` gọi đồng bộ các consumer như `UrlExtractorService.onPage`; outlinks quay lại quá trình khám phá URL.

**Hiểu thuật toán:** phân biệt Bloom filter cho URL, tập fingerprint SHA-256 cho nội dung, FIFO theo mức ưu tiên và host, min-heap theo thời điểm host được truy cập tiếp. Đọc `UrlSeenFilter.markSeenIfNew` để thấy vì sao kiểm tra-và-ghi phải cùng một khóa.

**Nâng cao:** giải thích cooldown, giới hạn frontier, worker đang hoạt động, checkpoint và tiếp tục corpus cũ. Chi phí mạng không được gộp thành một hằng số O(1); chuẩn hóa/băm URL phụ thuộc độ dài chuỗi. `BackQueues.refillFrom` có thể chuyển nhiều task trong một lượt, nên không thể gán toàn bộ `nextUrl` bằng một thao tác heap đơn lẻ.

**Tự kiểm tra:** một trang trùng URL khác với trùng nội dung ở đâu? Một subscriber lỗi có chặn subscriber sau không? Lệnh crawl ngoài tiến trình và `SearchEngineFacade.startCrawl` có cùng đường hoàn tất không? Trong checkout hiện tại, các controller không cung cấp route crawl/reindex; các phương thức facade đó là API Java nội bộ.

## 2. Indexing — hiểu bất biến trước tối ưu

**Bước đầu:** đọc `WebDocument`, `Posting`, `SearchIndex`, rồi `IndexBuilder.build`. `docId` được cấp lại liên tục trong mỗi index; nó không phải định danh URL bền vững.

**Hiểu luồng:** `indexableText` ghép title + description + body; tokenizer chuẩn hóa/tách từ; `addDocument` gom positions theo term rồi append một posting cho mỗi cặp term/document. Body được nén và lưu riêng khỏi metadata.

**Hiểu thuật toán:** `MaxWeightSegmenter.segment` dùng quy hoạch động trên vị trí âm tiết và `SyllableTrie`, không phải chỉ lấy từ dài nhất tham lam. Sau đó đối chiếu token có dấu/không dấu và token position. Index và query phải dùng tokenizer tương thích.

**Nâng cao:** giải thích vì sao insertion phải theo docId tăng; vì sao tokenization có thể song song trong batch512 nhưng insertion tuần tự; vì sao `getTermFrequency` binary-search posting list. `CompressedPostings`/`VByteCodec` phục vụ lưu đĩa; khi load, posting được giải mã về cấu trúc thông thường.

**Tự kiểm tra:** bộ nhớ phải tính vocabulary, metadata, posting objects, tất cả positions và compressed body bytes. O(số cặp term/document) là chưa đủ. Build còn có sort O(N log N), xử lý văn bản và nén; parallelism không làm biến mất tổng công việc.

## 3. Query processing — parser → AST → candidates

**Bước đầu:** theo `SearchEngineFacade.search` vào `QueryParser.parse`, rồi `CandidateResolver.resolve`. Tách rõ truy hồi ứng viên và chấm điểm.

**Hiểu luồng:** `ParsedQuery` chứa các phần query; `buildAst` dựng các `TermNode`, `AndNode`, `OrNode`, `NotNode`, `PhraseNode` thực tế. Cây evaluate trên index, rồi áp `DomainFilter` và `MaxCandidatesFilter`.

**Hiểu thuật toán:** hand-trace `PostingListMerger.intersect/union` trên docId đã sắp xếp. Phrase cần kiểm tra các positions liên tiếp. Positions mô tả token đã chuẩn hóa/loại stopword và văn bản ghép các field, không phải vị trí ký tự nguyên bản.

**Nâng cao:** nếu implicit AND rỗng, `relaxAndRetry` bỏ term không tồn tại rồi term phổ biến, giữ ràng buộc explicit; map tần suất positive query gốc vẫn dùng cho scoring. Cap10000 lấy theo docId trước ranking có thể loại tài liệu vốn đạt điểm cao.

**Tự kiểm tra:** galloping helpers tồn tại nhưng call path AST hiện tại dùng danh sách docId và two-pointer intersections. Đừng suy từ tên helper rằng đường HTTP đang dùng nó. Parser cũng không phải bộ xử lý Boolean tổng quát có ngoặc tùy ý.

## 4. Ranking — công thức thật và chi phí thật

**Bước đầu:** đọc `ScorerFactory.createBase` và cấu hình: TF-IDF là mặc định; BM25 có thể chọn bằng cấu hình. `RelevanceScorer.prepare` tạo scorer gắn với query, rồi `score(docId)` chạy cho từng ứng viên.

**Hiểu thuật toán:** đối chiếu chính xác TF/IDF/norm của `TfIdfScorer` và saturation/length normalization của `BM25Scorer`. BM25 hiện tại dùng tập query keys, không nhân giá trị query frequency giống TF-IDF.

**Hiểu tín hiệu:** factory bọc base bằng PageRank, title, recency khi bật và có dữ liệu. Các decorator dùng hệ số nhân. `PageRankService.computePageRank` chạy khi làm mới derived state, với sparse incoming matrix, dangling mass và power iteration; không tính lại toàn đồ thị cho mỗi query.

**Nâng cao:** `ResultRanker.rank` lưu điểm của C ứng viên, chọn top-K qua `MinHeap.topK`, rồi mới giải nén body/tạo snippet. Heap dùng O(K), nhưng ranker vẫn giữ O(C) scored list. Facade yêu cầu `topN=page*size` trước khi cắt trang; trang3,size10 có thể sinh30 snippets rồi trả10.

**Tự kiểm tra:** tính tay một fixture của `BM25ScorerTest`, một lượt PageRank và top3 của `MinHeap.main`. Giải thích chi phí O(I(N+E)) cho PageRank sau setup, O(C log(K+1)+K log(K+1)) cho chọn/xuất thứ tự, cộng scoring và snippet work.

## Tra cứu và kiểm chứng

[Danh mục class/function/method](symbol-catalog.md) là bản tra cứu từ graph đã review, không phải thứ tự đọc. [Ghi chú cấu trúc dữ liệu](04-data-structures.md) giải thích chi tiết các chi phí được dùng trong bốn pipeline. Graph giữ inventory toàn repo từ lượt scan đã hoàn thành, nhưng tour tập trung vào bốn pipeline theo phạm vi mới.

Phân tích dựa trên commit `38ad80ab5f6199dc5541f589ff06789998da81b2` và working tree lúc bắt đầu. Đã chạy141 test backend chọn lọc cho query/postings/ranking/frontier/events;73 test frontend đã chạy trước khi thu gọn phạm vi. Kết quả cuối và kiểm tra hash source nằm trong `.ua/validation-report.json`. Không sửa application source. Call edges là quan hệ tĩnh có bằng chứng, không phải runtime trace đầy đủ của mọi callback/interface dispatch.
'''
(learning/'00-start-here.md').write_text(roadmap,encoding='utf-8')
print('Prepared four focused pipeline chapters and roadmap.')
