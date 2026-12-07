# Sơ đồ Crawler v1 của CocCoc Plus (THIẾT KẾ CŨ)

> **Đây là thiết kế cũ (v1).** Bản đang chạy chính thức là **CocCoc Crawl v2**, mô tả trong [`README.md`](README.md). v1 dựa trên mô hình kinh điển Mercator và Manning mục 20.2.3: ưu tiên theo độ sâu, đuôi `.vn` và backlink, lọc trùng tuyệt đối bằng SHA-256, giãn cách cố định 1000 ms cho mọi host. Tài liệu này được giữ lại để đối chiếu; mã tương ứng còn lại trong `DefaultPrioritizer` (dùng làm đường cơ sở trong bộ mô phỏng).

Một hình duy nhất, gộp đầy đủ bốn ảnh mẫu (`1 (1).png` … `1 (4).png`): URL Frontier với front queue và back queue, luồng crawl cơ bản, và Extension Module. Nhãn, con số và thứ tự khối lấy từ mã nguồn thật trong `backend/src/main/java/com/vnsearch/crawler/`. Chỗ nào mã khác ảnh mẫu thì có ghi chú ngay dưới hình.

Cài đặt: [`UrlFrontier.java`](../../backend/src/main/java/com/vnsearch/crawler/frontier/UrlFrontier.java), [`DefaultPrioritizer.java`](../../backend/src/main/java/com/vnsearch/crawler/frontier/DefaultPrioritizer.java), [`FrontQueues.java`](../../backend/src/main/java/com/vnsearch/crawler/frontier/FrontQueues.java), [`WeightedRandomSelector.java`](../../backend/src/main/java/com/vnsearch/crawler/frontier/WeightedRandomSelector.java), [`BackQueues.java`](../../backend/src/main/java/com/vnsearch/crawler/frontier/BackQueues.java), [`CrawlerService.java`](../../backend/src/main/java/com/vnsearch/crawler/CrawlerService.java) (`workerLoop()`, `processPage()`), [`bus/`](../../backend/src/main/java/com/vnsearch/crawler/bus/), [`modular/`](../../backend/src/main/java/com/vnsearch/crawler/modular/).

```mermaid
flowchart TB
    seed(["seed URLs"])

    subgraph FRONTIER["URL Frontier (UrlFrontier, một lock chung, tối đa 500.000 URL)"]
        direction TB
        input(["input URLs<br/>addUrl(url, depth, backlinks)"])
        prio["Prioritizer<br/>DefaultPrioritizer"]

        subgraph FQ["5 hàng đợi trước (FrontQueues), f1 ưu tiên cao nhất"]
            direction LR
            f1["f1<br/>mức 0"]
            f2["f2<br/>mức 1"]
            fd["f3, f4"]
            fn["f5<br/>mức 4"]
        end

        fsel["Front queue selector<br/>WeightedRandomSelector<br/>trọng số 2^(4-mức) = 16:8:4:2:1"]
        router["Back queue router<br/>refillFrom()"]
        mapping[("Mapping Table<br/>hostToQueue: host → b_i")]

        subgraph BQ["128 hàng đợi sau (BackQueues), mỗi hàng một host, FIFO"]
            direction LR
            b1["b1"]
            b2["b2"]
            bd["..."]
            bn["b128"]
        end

        bsel["Back queue selector<br/>poll(now)<br/>min-heap theo availableAt, cách 1000 ms mỗi host"]
    end

    subgraph WORKERS["Worker threads (ExecutorService, CrawlConfig.threadCount())"]
        direction TB
        w1["Worker thread 1"]
        w2["Worker thread 2"]
        wd["..."]
        wn["Worker thread N"]
    end

    robots{"robots.txt cho phép?<br/>isAllowedByRobots"}
    downloader["HTML Downloader"]
    dns["DNS Resolver"]
    parser["Content Parser"]
    lang{"Language Filter<br/>chỉ giữ vi và en"}
    cseen{"Content Seen?<br/>SHA-256 của body"}
    cstore[("Content Storage")]
    bus(["CrawlEventBus<br/>publishPage(PageEvent)<br/>in-process hoặc Kafka"])

    subgraph EXT["Extension Module (Modular Services)"]
        direction TB
        png["PNG Downloader<br/>ImageDownloadService"]
        linkx["Link Extractor<br/>UrlExtractorService"]
        monitor["Web Monitor<br/>CrawlAnalyticsService"]
    end

    istore[("Image Store<br/>/api/images")]
    prom[("Prometheus")]
    ufilter["URL Filter"]
    useen{"URL Seen?<br/>Bloom filter"}
    ustore[("URL Storage")]

    drop0(["vứt"])
    drop1(["vứt"])
    drop2(["vứt"])
    drop3(["vứt"])

    %% Frontier
    seed --> input
    input --> prio
    prio --> f1
    prio --> f2
    prio --> fn
    f1 --> fsel
    f2 --> fsel
    fn --> fsel
    fsel -->|"output URLs"| router
    router <--> mapping
    router --> b1
    router --> b2
    router --> bn
    b1 --> bsel
    b2 --> bsel
    bn --> bsel
    bsel --> w1
    bsel --> w2
    bsel --> wn

    %% Crawl cơ bản
    w1 --> robots
    w2 --> robots
    wn --> robots
    robots -->|"không"| drop0
    robots -->|"có"| downloader
    downloader <--> dns
    downloader --> parser
    parser --> lang
    lang -->|"không phải vi/en"| drop1
    lang -->|"vi/en"| cseen
    cseen -->|"Yes: trùng nội dung"| drop2
    cseen -->|"No: trang mới"| cstore
    cstore --> bus

    %% Extension Module
    bus --> png
    bus --> linkx
    bus --> monitor
    png -->|"ImageFound"| istore
    png -->|"ImageFound"| monitor
    monitor --> prom
    linkx -->|"OutlinksExtracted"| cstore
    linkx --> ufilter
    ufilter --> useen
    useen <--> ustore
    useen -->|"Yes: đã gặp"| drop3
    useen -->|"No: DiscoveredUrl"| input
```

Khác ảnh mẫu, theo mã:

**URL Frontier**

- Prioritizer chấm mức theo công thức: `mức = độ sâu`, trừ 1 nếu host đuôi `.vn`, trừ 1 nếu `knownBacklinks >= 5`, rồi kẹp vào `[0, 4]`. Seed (độ sâu 0, backlink 10) luôn rơi vào mức 0.
- Front queue selector mặc định là `WeightedRandomSelector`: chọn ngẫu nhiên có trọng số `2^(4 - mức)` trong các mức còn URL, nên mức thấp vẫn được lấy dần, không bị bỏ đói. Có sẵn `StrictPrioritySelector` (luôn lấy mức nhỏ nhất còn hàng) để so sánh.
- Back queue router (`refillFrom`) chỉ chạy khi có hàng đợi sau rỗng. Nó lấy URL từ front queue; nếu host đã có chủ trong Mapping Table thì trả URL về đúng hàng đợi của host đó, nếu chưa thì gán host vào hàng đợi rỗng. Khi một hàng đợi cạn và được gán host khác, host cũ bị xoá khỏi bảng.
- Số hàng đợi sau mặc định là 128 (`DEFAULT_BACK_QUEUE_COUNT`), không phải `n` tuỳ ý. Mapping Table là `Map<String,Integer>` trong bộ nhớ.
- Back queue selector là một min-heap `ready` xếp theo `availableAt[slot]`. Mỗi lần lấy một URL, hàng đợi đó bị khoá thêm `POLITENESS_DELAY_MS = 1000` ms, nên một host không bị tải nhanh hơn 1 URL/giây. Khi chưa hàng đợi sau nào tới giờ, `nextUrl()` ngủ tối đa 50 ms rồi thử lại.
- Frontier giới hạn 500.000 URL (`DEFAULT_MAX_SIZE`); vượt thì URL bị bỏ và được đếm vào `droppedDueToCapacity`.

**Luồng crawl**

- Có thêm khối Language Filter (`LanguageFilter`) giữa Content Parser và Content Seen?. Trang ngoại ngữ bị vứt tại đó và không bóc liên kết.
- Content Seen? đứng trước Link Extractor, nên trang trùng nội dung bị vứt mà không tốn công bóc liên kết.
- `ContentSeenFilter` giữ tập vân tay SHA-256 trong bộ nhớ, còn `ContentStorage.save()` ghi tài liệu. Dòng chảy là Content Seen? rồi mới đến Content Storage (ảnh mẫu vẽ hai chiều).
- URL Seen? ↔ URL Storage là hai chiều thật: `markSeenIfNew()` ghi URL mới ra `UrlStorage`, và `replayFromStorage()` nạp lại lúc bắt đầu phiên.
- Kiểm tra robots.txt (`isAllowedByRobots`) chạy ngay sau khi worker lấy task khỏi frontier.

**Extension Module**

| Ô trong ảnh mẫu | Lớp thật |
| --- | --- |
| PNG Downloader | `ImageDownloadService` |
| Link Extractor | `UrlExtractorService` |
| Web Monitor | `CrawlAnalyticsService` |

- Sau Content Storage, crawler chỉ làm một việc: `bus.publishPage(PageEvent)`. Ba service không được gọi thẳng mà nhận sự kiện qua bus. Chế độ mặc định là `InProcessCrawlEventBus` (gọi hàm đồng bộ); chế độ nhiều tiến trình thay bằng bus Kafka.
- URL Filter và URL Seen? chạy bên trong `UrlExtractorService`, không nằm trong crawler. URL qua được cả hai thì phát `DiscoveredUrl` lên bus, và `CrawlerService.acceptDiscoveredUrl()` đưa nó vào frontier.
- Mũi tên Link Extractor → Content Storage là `OutlinksExtracted`: danh sách liên kết được ghi ngược vào tài liệu (dữ liệu cho PageRank).
- PNG Downloader tìm thẻ `<img>`, phát `ImageFound`. Mặc định `downloadEnabled = false` nên ảnh chỉ được ghi nhận (URL, alt), không tải byte về. Ảnh vào `ImageStore` để phục vụ `/api/images`, và `CrawlAnalyticsService` đếm ảnh.
- Web Monitor là `CrawlAnalyticsService`: số liệu Micrometer (kích thước trang, số trang theo ngôn ngữ và host, độ sâu lớn nhất, số ảnh), đẩy ra Prometheus.
