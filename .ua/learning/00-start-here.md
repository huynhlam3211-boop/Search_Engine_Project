# CocCoc-Plus — lộ trình học 4 pipeline

Phạm vi học: **Crawling → Indexing → Query processing → Ranking**. Backend và cấu trúc dữ liệu được dùng làm ngữ cảnh khi cần; Electron không nằm trong lộ trình này. Bốn chương chi tiết giữ thuật ngữ và diễn giải tiếng Anh để đối chiếu trực tiếp với source; tour và ghi chú từng file hướng dẫn bằng tiếng Việt.

## Cách học

Đi hết một lượt từ đầu vào đến đầu ra trước, rồi mới quay lại từng thuật toán. Ở mỗi phương thức, ghi ba điều: dữ liệu nhận vào, dữ liệu trả ra/thay đổi, và phương thức được gọi tiếp theo. Các liên kết trỏ đến declaration thật trong checkout. Ví dụ minh họa được phân biệt với kết quả chạy test; không có số đo benchmark mới được suy ra từ comment.

| Thứ tự | Chương | Câu hỏi phải trả lời được |
|---|---|---|
| 1 | [Crawling pipeline](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/.ua/learning/01-crawling-pipeline.md>) | Một URL trở thành tài liệu có nội dung và outlinks như thế nào? |
| 2 | [Indexing pipeline](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/.ua/learning/02-indexing-pipeline.md>) | Tài liệu trở thành term, posting và vị trí xuất hiện như thế nào? |
| 3 | [Query processing pipeline](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/.ua/learning/03-query-processing-pipeline.md>) | Chuỗi người dùng nhập trở thành tập docId ứng viên như thế nào? |
| 4 | [Ranking algorithms](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/.ua/learning/04-ranking-algorithms.md>) | Các ứng viên được chấm điểm, chọn top-N và tạo snippet như thế nào? |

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

[Danh mục class/function/method](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/.ua/learning/symbol-catalog.md>) là bản tra cứu từ graph đã review, không phải thứ tự đọc. [Ghi chú cấu trúc dữ liệu](<C:/Users/ThinkPad/Desktop/2026 kì 1/DSA/project/CocCoc-Plus/.ua/learning/04-data-structures.md>) giải thích chi tiết các chi phí được dùng trong bốn pipeline. Graph giữ inventory toàn repo từ lượt scan đã hoàn thành, nhưng tour tập trung vào bốn pipeline theo phạm vi mới.

Phân tích dựa trên commit `38ad80ab5f6199dc5541f589ff06789998da81b2` và working tree lúc bắt đầu. Đã chạy141 test backend chọn lọc cho query/postings/ranking/frontier/events;73 test frontend đã chạy trước khi thu gọn phạm vi. Kết quả cuối và kiểm tra hash source nằm trong `.ua/validation-report.json`. Không sửa application source. Call edges là quan hệ tĩnh có bằng chứng, không phải runtime trace đầy đủ của mọi callback/interface dispatch.
