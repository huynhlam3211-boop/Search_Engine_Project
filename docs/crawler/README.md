# CocCoc Crawl v2

**Đây là thiết kế đang chạy chính thức.** Thiết kế cũ nằm ở [`v1-thiet-ke-cu.md`](v1-thiet-ke-cu.md). Cơ sở khoa học: tám bài từ 2024 trở lại đây, liệt kê trong [`papers/README.md`](papers/README.md).

## 1. Vì sao làm lại

v1 là frontier hai tầng kiểu Mercator. Nó chạy đúng, nhưng có bốn điểm yếu:

| Điểm yếu của v1 | Bằng chứng | v2 xử lý ở |
|---|---|---|
| Mức ưu tiên chỉ theo độ sâu, `.vn`, backlink. Backlink luôn bằng 1 với liên kết mới (`CrawlerService`), nên thực tế chỉ còn độ sâu | `DefaultPrioritizer` | Chặng 1, 2, 3 |
| Chỉ bắt trùng **tuyệt đối** (SHA-256). Trang chỉ khác bình luận hay ngày giờ vẫn được lưu | Bộ lọc gần trùng gắn cờ 636/10.030 trang (6,3%) kho hiện có, nhưng chỉ 1 trong 14 mẫu xem tay là bản sao thật (mục 4) | Chặng 5 (chỉ gắn cờ) |
| Chống bẫy nhện chỉ bằng độ sâu tối đa 3 | `UrlFilter` | Chặng 6 |
| Giãn cách cố định 1000 ms, bỏ qua `Crawl-delay`; không bao giờ tải lại trang | `RobotsTxtParser`, `BackQueues` | Chặng 7, 8 |

## 2. Pipeline

Một URL đi qua chín chặng. Mỗi chặng có đúng một lớp chịu trách nhiệm và đúng một paper làm cơ sở.

```mermaid
flowchart TB
    seed(["seed URLs"]) --> disc

    subgraph DISC["A. KHÁM PHÁ: quyết định có nhận URL và nhận với ưu tiên nào"]
        direction TB
        disc["URL Extractor<br/>bóc liên kết"] --> filt["URL Filter + URL Seen<br/>(giữ nguyên từ v1)"]
        filt --> s6{"6. HostGuard<br/>bẫy nhện, ngân sách host<br/>host uy tín cao: 1,5x<br/>host kém: 0,5x"}
        s6 -- loại --> drop1(["bỏ"])
        s6 --> s1["1. UrlFeatureScorer<br/>điểm từ chuỗi URL<br/>arXiv:2611.27743"]
        s1 --> s2["2. PriorityModel<br/>0,40 URL + 0,35 chất lượng mẹ<br/>+ 0,25 uy tín host<br/>arXiv:2506.16146 (QFirst)"]
        filt -. "URL đã gặp, đang chờ" .-> qmin["2'. QMin<br/>mẹ mới kém hơn thì hạ mức<br/>FrontQueues.demote, O(1) lười"]
    end

    s2 --> fq
    qmin -.-> fq

    subgraph FRONTIER["B. FRONTIER: 5 front queue theo điểm, 128 back queue theo host"]
        direction TB
        fq["QualityPrioritizer<br/>điểm thành mức 0 đến 4"] --> bq["BackQueues<br/>mỗi host một hàng đợi, min-heap theo availableAt"]
        s7["7. Politeness thích ứng<br/>max(1000 ms, Crawl-delay, 2 x độ trễ đo được)<br/>trần 10 s"] -.-> bq
    end

    bq --> dl

    subgraph FETCH["C. TẢI VÀ ĐÁNH GIÁ"]
        direction TB
        dl["robots.txt, HTML Downloader, DNS, Parser"] --> lang{"Language Filter<br/>vi, en"}
        lang --> sha{"Content Seen<br/>SHA-256, trùng tuyệt đối"}
        sha --> s5{"5. NearDuplicateFilter<br/>MinHash 64 hàm, 8 dải x 8 hàng<br/>một Bloom Filter mỗi dải<br/>arXiv:2411.04257"}
        s5 -- gần trùng --> drop2(["vứt, không bóc liên kết"])
        s5 --> s3["3. Đánh giá trang<br/>HeuristicQualityEstimator<br/>PageTypeClassifier INDEX hoặc CONTENT<br/>arXiv:2505.06972"]
    end

    s3 --> store[("Content Storage")]
    s3 --> s4["4. DomainReputation<br/>EMA alpha = 0,1<br/>arXiv:2611.27743"]
    s3 -. "chất lượng và loại trang<br/>cho liên kết con kế thừa" .-> s2
    s4 -. "uy tín host" .-> s2
    s4 -. "uy tín host" .-> s6
    s3 --> s8["8. RecrawlScheduler<br/>min-heap theo giờ tải lại<br/>đổi thật thì chia đôi chu kỳ<br/>arXiv:2601.17824"]
    store --> bus(["CrawlEventBus<br/>in-process hoặc Kafka"])
    bus --> disc
```

Chặng 9 (đo đạc) không nằm trên đường đi của URL: [`ReplaySimulator`](../../backend/src/main/java/com/vnsearch/crawler/sim/ReplaySimulator.java) phát lại kho đã crawl để so các chính sách (mục 4).

### Vòng đời một URL, tóm tắt một câu mỗi chặng

| # | Chặng | Làm gì | Lớp | Cấu trúc dữ liệu | Paper |
|---|---|---|---|---|---|
| 1 | Chấm điểm URL | Chỉ nhìn chuỗi URL, trả về điểm trong (0,1). Slug dài là bài viết, `/tag/`, `?a=&b=&c=` là rác | `UrlFeatureScorer` | sigmoid của tổng trọng số | 2611.27743 |
| 2 | Lan truyền chất lượng | Con kế thừa chất lượng của trang mẹ. QMin: gặp lại từ mẹ kém hơn thì hạ | `PriorityModel`, `CrawlIntelligence` | `ConcurrentHashMap` url → điểm | 2506.16146, 2502.13347 |
| 3 | Đánh giá trang | Chất lượng 0..1 và loại INDEX/CONTENT | `HeuristicQualityEstimator`, `PageTypeClassifier` | tập từ khác nhau | 2505.06972 |
| 4 | Uy tín domain | Trung bình mũ chất lượng các trang đã tải của host | `DomainReputation` | `ConcurrentHashMap` host → trạng thái | 2611.27743 |
| 5 | Lọc gần trùng | Bắt trang chỉ khác bình luận, quảng cáo | `MinHasher`, `NearDuplicateFilter` | **8 Bloom Filter**, chữ ký MinHash | 2411.04257 |
| 6 | Bẫy nhện, ngân sách host | Loại URL dài, quá nhiều tham số, đoạn đường dẫn lặp; giới hạn số URL mỗi host theo uy tín | `HostGuard` | bộ đếm nguyên tử theo host | (thực hành, xem README mục 5) |
| 7 | Politeness thích ứng | Giãn cách riêng cho từng host | `RobotsTxtParser`, `BackQueues.setHostDelay` | map host → độ trễ | Mercator, mở rộng |
| 8 | Lập lịch tải lại | Trang nào tới hạn tải lại trước | `RecrawlScheduler` | **min-heap**, xoá lười | 2601.17824, 2611.27743 |
| 9 | Đo đạc | Phát lại kho, đo harvest rate | `ReplaySimulator` | `FrontQueues` thật | 2506.16146, 2610.40855 |

Năm cấu trúc dữ liệu cốt lõi của đồ án DSA trong v2: **min-heap** (back queue và lịch tải lại), **Bloom Filter** (URL đã thấy, và 8 bộ lọc LSH), **hàng đợi nhiều mức** (front queue), **bảng băm** (ngân sách, uy tín, ánh xạ host sang hàng đợi), **LRU cache** (DNS).

## 3. Những gì thay đổi trong mã

- Mặc định `UrlFrontier` dùng `QualityPrioritizer` (không còn cờ bật tắt); `CrawlerService` luôn chạy chín chặng.
- `CrawlTask` có thêm trường `score`; `Prioritizer` có thêm hàm mặc định theo điểm, nên mọi bộ xếp mức cũ vẫn chạy.
- `FrontQueues.demote` hạ mức **lười**: ghi nhận $O(1)$, thực hiện khi URL tới lượt, tránh quét hàng đợi.
- `UrlExtractorService` báo cho `CrawlerService` khi gặp lại một liên kết đã thấy (trước đây bị bỏ lặng lẽ), để QMin có dữ liệu.
- `RobotsTxtParser` đọc `Crawl-delay`; `BackQueues` giữ giãn cách riêng từng host, không bao giờ thấp hơn 1000 ms.
- Giữ nguyên: `DefaultPrioritizer` (làm đường cơ sở v1), toàn bộ bus sự kiện, Kafka, Extension Module.

## 4. Kết quả đo, và những gì KHÔNG chứng minh được

Chạy: `java -cp target/classes;<classpath> com.vnsearch.crawler.sim.ReplaySimulator data/crawled-documents.json 4000 5`
(10.030 trang, 47 hạt giống là trang chủ, ngân sách 4.000 trang, 5 lần chạy với thứ tự hạt giống khác nhau.)

**Nhãn giá trị** là "nội dung chính từ 500 từ trở lên **và** là trang mới". Nội dung chính đếm sau khi bỏ cụm 3 từ lặp ở trên 20% số trang cùng host (menu, chân trang). Nhãn này độc lập với bộ ước lượng của chính sách, vốn chỉ thấy số từ thô. Tải ngẫu nhiên cho 75,4%.

| Chính sách | HR@250 | HR@1000 | HR@2000 | HR@4000 | Số trang để gom 1000 bài | Gần trùng trong 4000 trang |
|---|---|---|---|---|---|---|
| BFS | 77,0% | 69,8% | 72,0% | 74,7% | 1374 | 308 |
| **v1** (sâu + .vn + backlink) | 77,0% | 75,5% | 79,2% | 74,5% | 1284 | 310 |
| v2a (chỉ điểm URL) | 77,3% | 78,7% | 80,5% | 80,8% | 1257 | 111 |
| v2b (+ chất lượng mẹ) | 77,9% | 73,9% | 76,0% | 76,6% | 1323 | 222 |
| v2c (+ QMin) | 79,9% | 76,8% | 77,4% | 77,1% | 1305 | 215 |
| **v2 đầy đủ** | 79,9% | 76,8% | 77,4% | 77,1% | 1305 | 215 |

**Đọc kết quả cho đúng:**

1. **Thứ tự tải: v2 không hơn v1 một cách có ý nghĩa trên kho này.** Chênh lệch nằm trong khoảng ±5 điểm phần trăm, cùng cỡ với nhiễu giữa các lần chạy (đường BFS tự dao động từ 70% tới 77%). Không có bằng chứng cho "gấp nhiều lần" về harvest rate, và không nên nói thế khi thuyết trình.
2. **Vì sao ít chỗ cải thiện:** kho đã được lọc sẵn (ngôn ngữ, robots, trần theo host) nên tải ngẫu nhiên đã đạt 75%. Các bài báo đo trên web sống hoặc ClueWeb22 với hàng trăm triệu trang, nhiều rác hơn nhiều.
3. **Kết quả bất lợi cho giả thuyết lan truyền chất lượng:** v2b (thêm chất lượng trang mẹ) **kém hơn** v2a (chỉ điểm URL) ở HR@1000 đến HR@4000. Với bộ ước lượng bằng luật hình thức, chất lượng mẹ không dự đoán được chất lượng con trên kho này. Bài Pezzuti et al. dùng mô hình thần kinh đã huấn luyện, nên kết quả không chuyển sang được một cách tự động. Trọng số của `PriorityModel` đặt tay, **không** tinh chỉnh trên dữ liệu đánh giá.
4. **Lọc gần trùng: chỉ là gắn cờ, chưa chứng minh được lợi ích.** Bộ lọc (MinHash 8x8 kèm điều kiện trùng tiêu đề) gắn cờ 636/10.030 trang (6,3%) của kho; chỉ 143 trong số đó có cùng tiêu đề. Xem tay 14 mẫu: 1 bản sao thật, 3 bài khác nhau bị khớp nhầm, 10 trang khuôn mẫu hay chuyên mục. Vì vậy mặc định **chỉ gắn cờ, không bỏ trang** (`dropNearDuplicates=false`). Ước tính trước đây "12,7% gần trùng làm bẩn chỉ mục" đã **rút lại**. Số trùng tuyệt đối trong kho là 0.

**Giới hạn phép đo:** đồ thị chỉ gồm các trang đã có trong kho (kho là kết quả của một lần BFS độ sâu 3, nên cạnh tới trang chưa crawl bị mất); không mô phỏng độ trễ mạng nên đo thứ tự tải chứ không đo thông lượng; chưa có khoảng tin cậy.

**Chưa đo, chỉ kiểm thử đơn vị:** bẫy nhện (`HostGuard`), `Crawl-delay`, politeness thích ứng, lịch tải lại. Các tính năng này chặn lỗi hay sự cố trên web thật, mà kho tĩnh không có, nên harvest rate không đo được chúng.

## 5. Điều cần nói thật khi bảo vệ

- Chặng 6 (`HostGuard`) và chặng 7 (hệ số 2 nhân độ trễ) là **kỹ thuật thực hành, không lấy từ bài nào** trong tám bài. Các ngưỡng (300 ký tự, 5 tham số, 12 đoạn, lặp 3 lần) đặt tay.
- Bộ ước lượng chất lượng và phân loại trang là **luật hình thức**, không phải LLM như trong bài gốc.
- Chưa có cải thiện nào chứng minh được bằng số liệu: thứ tự tải nằm trong nhiễu, lọc gần trùng mới ở mức gắn cờ. Điểm mạnh thật là kiến trúc, khả năng đo lại được và tính trung thực của kết quả.

## 6. Kiểm thử

546 test đều qua (`./mvnw -o test`), trong đó có 22 test mới ở `intel/IntelComponentsTest`, `frontier/FrontierV2Test` và `RobotsTxtParserTest`. Test bắt được một con số sai trong chú thích của chính mình (xác suất bắt cặp có độ tương tự 0,5 là 3,1%, không phải 1,6%).
