# Học pipeline tìm kiếm của VnSearch

Tài liệu này theo luồng tìm kiếm văn bản của dự án CocCoc-Plus. Đọc từ trên xuống, sau đó dùng ví dụ ở cuối để đặt breakpoint trong VS Code.

## 1. Hai luồng gặp nhau ở chỉ mục

```mermaid
flowchart TD
    A["Corpus đã crawl"] --> B["IndexBuilder và tokenizer"]
    B --> C["Chỉ mục đảo"]
    D["Query từ Electron"] --> E["QueryParser và CandidateResolver"]
    C --> E
    E --> F["Ứng viên và tần suất từ truy vấn"]
    F --> G["ResultRanker và scorer"]
    C --> G
    G --> H["Kết quả theo trang"]
```

| Khâu | Câu hỏi cần trả lời | Đầu ra |
| --- | --- | --- |
| Index | Mỗi term xuất hiện trong tài liệu nào, tại vị trí nào? | Posting list và thống kê tài liệu |
| Query | Tài liệu nào thỏa điều kiện tìm kiếm? | Danh sách docId ứng viên, tần suất term trong query và các term đã bỏ nếu có |
| Ranking | Trong các ứng viên, tài liệu nào nên đứng trước? | Kết quả theo điểm, kèm tiêu đề, URL và đoạn trích |

## 2. Index — từ tài liệu đến posting list

Đọc [IndexBuilder.java](../backend/src/main/java/com/vnsearch/service/IndexBuilder.java), [VietnameseTokenizer.java](../backend/src/main/java/com/vnsearch/index/VietnameseTokenizer.java) và [InvertedIndex.java](../backend/src/main/java/com/vnsearch/index/InvertedIndex.java).

1. `IndexBuilder.build` sắp tài liệu theo `docId` tăng dần. Với corpus lớn, tokenizer chạy song song theo lô, sau đó kết quả được đưa vào index theo thứ tự docId.
2. `InvertedIndex.indexableText` ghép tiêu đề, mô tả meta và nội dung bài. Tokenizer chuẩn hóa Unicode NFC, chuyển về chữ thường và dùng phân đoạn trọng số tối đa với quy hoạch động để nhận diện từ ghép tiếng Việt. Một token có term, bản không dấu và vị trí.
3. `addDocument` nhóm các vị trí theo term. Mỗi cặp **term và tài liệu** sinh một `Posting(docId, termFrequency, positions)`. Bản không dấu được thêm ở cùng vị trí khi khác term gốc.
4. Posting được nối vào cuối danh sách của term. Vì docId đi vào theo thứ tự tăng dần, posting list đã có thứ tự để giao, hợp và tìm nhị phân. Phần thân bài được lưu nén riêng để dựng snippet.

Ví dụ giả lập sau tokenizer, dùng vị trí bắt đầu từ 0.

| docId | Dãy token giả lập |
| --- | --- |
| 1 | laptop, pin, laptop |
| 2 | laptop, gaming |
| 3 | pin, sạc |
| 4 | gaming, chuột |

| Term | Posting list dưới dạng docId, TF, vị trí | DF |
| --- | --- | ---: |
| laptop | (1, 2, [0, 2]), (2, 1, [0]) | 2 |
| pin | (1, 1, [1]), (3, 1, [0]) | 2 |
| gaming | (2, 1, [1]), (4, 1, [0]) | 2 |

**TF** đếm số lần term xuất hiện trong một tài liệu. **DF** đếm số tài liệu chứa term. Ví dụ `laptop` có TF = 2 trong tài liệu 1 và DF = 2 trên cả bộ dữ liệu.

### Vì sao crawl xong vẫn có thể thấy chỉ mục cũ?

[SearchEngineFacade.loadCorpus](../backend/src/main/java/com/vnsearch/service/SearchEngineFacade.java) ưu tiên nạp tệp chỉ mục đã lưu nếu đọc được và có tài liệu. Khi cần dựng lại, backend thử corpus đã crawl trước rồi mới tới seed mẫu. `APP_CRAWLER_DATA_PATH` chọn tệp nguồn, còn `APP_INDEX_PATH` chọn tệp chỉ mục đọc và ghi. [IndexPersistence.java](../backend/src/main/java/com/vnsearch/index/IndexPersistence.java) phụ trách lưu và nạp chỉ mục. Sau khi đổi chỉ mục, facade tính lại PageRank, dựng lại bộ gợi ý và tạo cache tìm kiếm mới.

Trong lần chạy với bộ crawl mới của bạn, backend dùng `data/crawled-multi.json` và `data/index-crawled-20261128-2109.json`. API `/api/health` đã báo **11.058 tài liệu**. Con số này mô tả phiên chạy đó.

## 3. Query — từ ô tìm kiếm đến ứng viên

Điểm vào phía backend là [SearchController.search](../backend/src/main/java/com/vnsearch/controller/SearchController.java) qua `GET /api/search?q=...`. `SearchEngineFacade.search` bỏ khoảng trắng ở hai đầu và kiểm tra cache LRU theo query, trang và kích thước trang. Khi cache miss, facade gọi parser rồi resolver.

| Cú pháp | Cách mã nguồn xử lý |
| --- | --- |
| `laptop pin` | AND ngầm định giữa các term sau tokenize |
| `"laptop pin"` | Cụm từ phải khớp ở các vị trí token liên tiếp |
| `laptop OR gaming` | Hợp các nhánh trong nhóm OR. Viết `OR` in hoa |
| `laptop -gaming` | Loại ứng viên có term `gaming` |
| `laptop site:vnexpress.net` | Lọc host chính xác hoặc tên miền con của `vnexpress.net` |

[QueryParser.java](../backend/src/main/java/com/vnsearch/query/QueryParser.java) tách cụm trong dấu nháy, toán tử và bộ lọc domain thành `ParsedQuery`. `buildAst` tạo cây có gốc AND và các node term, phrase, OR, NOT. Cú pháp OR hiện tại nối các mục kế cận tách theo khoảng trắng trước khi tokenize từng nhánh. Khi học OR, hãy bắt đầu với hai lựa chọn một từ như ví dụ trong bảng.

[CandidateResolver.java](../backend/src/main/java/com/vnsearch/query/CandidateResolver.java) đánh giá cây trên index. Hai posting list tăng dần có thể giao hoặc hợp bằng hai con trỏ. Cụm từ dùng thêm vị trí để xác nhận thứ tự và tính liền kề. Sau đó resolver áp dụng bộ lọc domain và giới hạn mặc định 10.000 ứng viên trước ranking.

Nếu kết quả rỗng, resolver có thể bỏ các term AND ngầm định không có trong corpus, rồi thử bỏ dần term phổ biến hơn theo DF. Các ràng buộc phrase, OR, loại trừ và domain vẫn được áp dụng. Khi nới lỏng thành công, response trả `droppedTerms` và scorer vẫn nhận tần suất term của query gốc.

> Dùng cùng tokenizer lúc dựng index và lúc parse query. Khi index lưu term `máy_tính`, parser cần tạo được cùng term để tra posting list đó.

### Lần theo một query từ đầu đến cuối

Dùng truy vấn sau với một corpus **giả lập** để có thể tự tính từng bước:

```text
"laptop pin" gaming OR office -cũ site:example.com
```

| docId | Host | Dãy token theo thứ tự |
| ---: | --- | --- |
| 1 | news.example.com | laptop, pin, gaming |
| 2 | example.com | laptop, phụ, pin, office |
| 3 | example.com | laptop, pin, office, cũ |
| 4 | other.example | laptop, pin, office |
| 5 | example.com | laptop, pin, office |

#### Bước 1 — Nhận chuỗi và kiểm tra cache

Frontend gọi `GET /api/search` với tham số `q`. Controller nhận thêm `page` và `size`. Trang mặc định là 1 và được giới hạn từ 1 đến 1.000. Kích thước trang mặc định là 20. Nếu kích thước nằm ngoài 1–100, controller dùng 20.

Trong `SearchEngineFacade.search`, khóa cache gồm chuỗi đã trim và chuyển về chữ thường, số trang và kích thước trang. Cache hit trả luôn response cũ. Cache miss mới chạy parser và các bước bên dưới. Khi đặt breakpoint ở parser, hãy dùng query hoặc số trang chưa có trong cache.

#### Bước 2 — Tách toán tử và tokenize

`QueryParser.parse` lấy phần trong ngoặc kép ra trước, rồi nhận diện `site:`, `OR` và dấu `-` ở phần còn lại. Sau đó parser tokenize các nhóm bằng cùng tokenizer với index. Với giả định tokenizer cho ra đúng các token trong bảng, kết quả là:

| Trường của `ParsedQuery` | Giá trị |
| --- | --- |
| `mustTerms` | `[]` |
| `phrases` | `[[laptop, pin]]` |
| `orGroups` | `[[gaming, office]]` |
| `excludedTerms` | `[cũ]` |
| `siteFilter` | `example.com` |

Parser ghép các mục OR kề nhau theo khoảng trắng. Vì vậy với từ ghép tiếng Việt, nên xem `ParsedQuery` thực tế nếu cần biết chính xác code đã nhận những nhánh nào. `OR` được nhận diện khi viết in hoa. Nếu chỉ có `-cũ` hoặc `site:example.com`, AST trả `null` do thiếu mệnh đề khẳng định và resolver trả danh sách rỗng.

#### Bước 3 — Dựng cây và đọc posting list

```mermaid
flowchart TD
    A["AND"] --> P["PHRASE laptop pin"]
    A --> O["OR"]
    A --> N["NOT cũ"]
    O --> G["TERM gaming"]
    O --> F["TERM office"]
```

`siteFilter` được giữ trong `ParsedQuery` để dùng sau khi đánh giá cây. Với một term đơn, posting list cho biết term có trong những tài liệu nào. Giao và hợp xử lý các docId đã sắp xếp bằng hai con trỏ. Ví dụ khi giao `[1, 3, 5]` với `[2, 3, 5]`, con trỏ ở 1 tiến lên trước, rồi con trỏ ở 2 tiến lên. Khi cả hai gặp 3, ghi 3 và tiến cả hai. Kết quả là `[3, 5]`. Chi phí một lần merge là O(m + n) với hai danh sách dài m và n.

#### Bước 4 — Tính ứng viên theo từng điều kiện

| Phép tính | docId còn lại | Vì sao |
| --- | --- | --- |
| Giao posting list của `laptop` và `pin` trong PhraseNode | `[1, 2, 3, 4, 5]` | Cả năm tài liệu đều chứa hai term |
| Kiểm tra vị trí cho cụm `"laptop pin"` | `[1, 3, 4, 5]` | Tài liệu 2 có vị trí 0 và 2. Nếu `laptop` ở 0, `pin` phải ở 1 |
| Hợp posting list của `gaming` và `office` | `[1, 2, 3, 4, 5]` | Tài liệu 1 khớp nhánh đầu, các tài liệu còn lại khớp nhánh sau |
| AND giữa phrase và OR | `[1, 3, 4, 5]` | Lấy phần giao của hai tập dương |
| Áp dụng `-cũ` | `[1, 4, 5]` | Trừ tài liệu 3 |
| Áp dụng `site:example.com` | `[1, 5]` | Chấp nhận host đúng và tên miền con. Tài liệu 4 bị loại |
| Giới hạn ứng viên | `[1, 5]` | Chưa chạm mức mặc định 10.000 |

Bảng trình bày các phép tính theo thứ tự dễ đọc. Trong code, `AndNode` ưu tiên các node dương có **kích thước ước tính nhỏ nhất**, rồi mới trừ các node NOT. Nếu kết quả trung gian đã rỗng, nó có thể dừng phép giao sớm.

#### Bước 5 — Xử lý trường hợp không có ứng viên

Giả sử bổ sung từ bắt buộc `xyzabc` vào query trên và corpus không chứa từ này. Lần đánh giá đầu tiên rỗng vì posting list của `xyzabc` rỗng. Resolver bỏ term AND ngầm định có DF = 0 rồi thử lại. Khi tìm được ứng viên, nó trả `[1, 5]` và `droppedTerms = [xyzabc]`.

Nếu mọi term bắt buộc đều có trong index mà kết quả vẫn rỗng, resolver thử bỏ dần term AND ngầm định có DF cao hơn trước. Cụm từ, nhóm OR, từ loại trừ và domain tiếp tục ràng buộc từng lần thử. Ví dụ nếu cả `gaming` và `office` đều vắng mặt, bỏ `xyzabc` vẫn không làm nhóm OR khớp được.

#### Bước 6 — Bàn giao cho ranking và trả response

Với truy vấn ban đầu, resolver trả hai docId `[1, 5]` và tần suất query `{laptop: 1, pin: 1, gaming: 1, office: 1}`. Term loại trừ và tên miền không đi vào bảng tần suất. Nếu truy vấn được nới lỏng, bảng tần suất vẫn được tính từ các term dương của query gốc.

Đến đây `[1, 5]` đang theo thứ tự docId. `ResultRanker` chấm điểm để quyết định thứ tự hiển thị. Facade lấy phần kết quả của trang yêu cầu và trả kèm số ứng viên, thời gian xử lý và `droppedTerms`. Muốn biết một bài **có vào tập ứng viên hay không**, xem resolver. Muốn biết **vì sao bài đó đứng ở vị trí hiện tại**, xem scorer và ranker.


## 4. Ranking — từ ứng viên đến kết quả đầu trang

Đọc [ResultRanker.java](../backend/src/main/java/com/vnsearch/ranking/ResultRanker.java), [ScorerFactory.java](../backend/src/main/java/com/vnsearch/ranking/ScorerFactory.java) và [application.properties](../backend/src/main/resources/application.properties).

### Điểm liên quan cơ sở

- **TF-IDF cosine** là mặc định. Với TF > 0, code dùng `1 + log10(TF)` và `IDF = log10(N / DF)`, trong đó N là số tài liệu. Tích vô hướng giữa vector query và vector tài liệu được chia cho tích hai độ dài vector. Trong ví dụ, `laptop` có IDF = log10(4/2) ≈ 0,301. Trọng số term này trong tài liệu 1 là `(1 + log10(2)) × 0,301 ≈ 0,392` trước khi chuẩn hóa cosine.
- **BM25** là lựa chọn khác qua `APP_RANKING_SCORER=bm25` khi biến này được truyền vào môi trường backend. Với thiết lập mặc định `k1=1.2` và `b=0.75`, tần suất term tăng điểm theo mức bão hòa và điểm có điều chỉnh theo độ dài tài liệu so với độ dài trung bình. Xem [BM25Scorer.java](../backend/src/main/java/com/vnsearch/ranking/BM25Scorer.java).

### Tín hiệu bổ sung và top-K

`ScorerFactory` bọc scorer cơ sở bằng các lớp tăng điểm khi tín hiệu tương ứng có dữ liệu và trọng số dương:

| Tín hiệu | Trọng số mặc định | Ý nghĩa |
| --- | ---: | --- |
| PageRank | 0,30 | Uy tín dựa trên đồ thị liên kết giữa các tài liệu, chuẩn hóa bằng log trước khi dùng |
| Khớp tiêu đề | 0,10 | Tỷ lệ khớp với tiêu đề theo các tiếng trong query |
| Độ mới | 0,20 | Chuẩn hóa thời điểm crawl giữa mốc sớm nhất và muộn nhất có dữ liệu |

Mỗi lớp nhân điểm đang có với `1 + trọng_số × tín_hiệu_chuẩn_hóa`. Ví dụ giả lập với điểm cơ sở 0,40 và ba tín hiệu lần lượt 0,50, 1,00, 0,25 thì điểm cuối là `0,40 × 1,15 × 1,10 × 1,05 ≈ 0,5313`. PageRank được tính lại khi chỉ mục được làm mới. Scorer áp dụng giá trị đã tính cho từng ứng viên.

`ResultRanker.rank` chuẩn bị scorer một lần cho query, chấm các ứng viên rồi lấy top-K bằng `MinHeap`. Với C ứng viên, bước chọn top-K có chi phí O(C log K) khi K ≥ 2. Ranker dựng snippet cho các kết quả đã chọn. Facade lấy phần tương ứng với trang yêu cầu, ví dụ trang 2 cỡ 10 cần top 20 trước khi lấy hạng 11–20. Trường tổng trong response đếm số ứng viên mà resolver trả về, trước khi phân trang.

## 5. Tự lần theo code trên VS Code

Khi backend đang chạy, thử từ terminal:

```bat
curl.exe -s "http://localhost:8080/api/health"
curl.exe -sG "http://localhost:8080/api/search" --data-urlencode "q=laptop OR gaming" --data "page=1" --data "size=5"
```

Nếu chạy hoặc attach debugger vào backend Java, đặt breakpoint lần lượt ở `SearchEngineFacade.search`, `QueryParser.parse`, `CandidateResolver.resolve` và `ResultRanker.rank`. Quan sát `normalizedQuery`, `parsed`, `candidateDocIds`, `queryTermFrequency` và `finalScore`. Dùng một query mới nếu cache đã có kết quả cho query, trang và kích thước trang đang thử. Để xem dữ liệu đi vào index, đặt breakpoint ở `InvertedIndex.addDocument` khi backend thực sự dựng lại chỉ mục.

**Bài tự kiểm tra.** Với bảng giả lập ở trên, tính ứng viên cho `laptop pin`, `"laptop pin"`, `laptop OR gaming` và `laptop -gaming`. Đáp án theo thứ tự là `[1]`, `[1]`, `[1, 2, 4]` và `[1]`. Sau đó đổi cụm thành `"pin laptop"`. Tài liệu 1 vẫn khớp vì có `pin` ở vị trí 1 và lần xuất hiện thứ hai của `laptop` ở vị trí 2.

**Test để đọc tiếp.** Tìm `InvertedIndexTest`, `QueryParserTest`, `CandidateResolverTest`, `TfIdfScorerTest`, `BM25ScorerTest` và `ResultRankerTest` trong `backend/src/test/java/com/vnsearch`.

