# Giải thích đầy đủ Hình 4: sơ đồ Crawler

Hình 4 trong báo cáo (`docs/report/search_engine_knowledge_vi.tex`, mục "Thu thập trang") vẽ **cách chương trình tự đi đọc hàng nghìn trang web** để lấy dữ liệu cho máy tìm kiếm. Chương trình này gọi là *crawler* (con nhện web). Ta đi theo đường của một URL, từ trên xuống dưới. Hình có hai nửa:

| Phần | Hỏi câu gì | Mục trong file này |
|---|---|---|
| **Nửa trên: URL Frontier** | Tải URL nào trước, và lúc nào? | Bước 1 đến 6 |
| **Nửa dưới: worker và Extension Module** | Tải về rồi xử lý ra sao, link mới đi đâu? | Bước 7 đến 21 |

---

# Nửa trên của Hình 4: URL Frontier

![Sơ đồ URL Frontier](<1 (4).png>)

Đây là bộ phận quyết định crawler **tải trang nào trước, trang nào sau, và tải lúc nào**.

---

## Ví dụ đời thường

Bạn là quản lý một công ty giao hàng. Mỗi ngày có hàng nghìn đơn đổ về, và bạn có vài chục shipper. Bạn phải lo hai việc:

1. **Đơn gấp đi trước.** Đơn của khách VIP được ưu tiên.
2. **Không làm phiền một khách quá nhiều.** Không thể để 10 shipper cùng gõ cửa một nhà trong 1 phút, người ta sẽ chặn cửa.

Hai việc này **mâu thuẫn nhau**. Nếu chỉ lo việc 1, có lúc tất cả đơn gấp lại cùng về một nhà. Vì vậy hình chia thành **hai tầng**:

- **Nửa trên** lo việc 1: xếp theo độ quan trọng.
- **Nửa dưới** lo việc 2: giữ lịch sự với từng website.

---

## Nửa trên: xếp theo độ quan trọng

### 1. input URLs

URL đi vào từ trên cùng. Đó là các địa chỉ ban đầu (*seed*) và các liên kết mới nhặt được từ trang vừa tải.

Khi vào (`UrlFrontier.addUrl`), URL được làm ba việc:

- **Chuẩn hoá** (`UrlCanonicalizer`): bỏ phần `#...`, viết thường tên miền, v.v. Nhờ đó `VnExpress.net/a#top` và `vnexpress.net/a` được coi là một.
- **Bỏ nếu đã có trong hàng** (tập `enqueued`).
- **Bỏ nếu hàng đã đầy**: tối đa **500.000 URL**, quá thì URL mới bị vứt và được đếm lại.

### 2. Prioritizer: người chấm điểm

Mỗi URL được chấm xem nó đáng tải tới mức nào, rồi được xếp vào một trong các hàng **f1, f2, …, fn**:

- **f1** là làn VIP, quan trọng nhất.
- **fn** là làn thường.

Trong code có **5 làn** (`FrontQueues`).

**Điểm được tính thế nào.** Việc chấm điểm diễn ra trước khi URL vào frontier, trong `CrawlIntelligence.score`. Điểm là tổng có trọng số của ba thứ (`PriorityModel`):

```
điểm = 0,40 × điểm của chuỗi URL
     + 0,35 × chất lượng trang mẹ        (trang chứa link này; chưa biết thì 0,5)
     + 0,25 × uy tín của website
     + 0,08 nếu trang mẹ là trang chuyên mục và điểm URL ≥ 0,6
     − 0,03 × độ sâu
```

- **Điểm của chuỗi URL** (`UrlFeatureScorer`) chỉ nhìn vào chữ trong URL, không cần tải trang. Ví dụ đường dẫn giống bài báo thì cộng điểm, giống trang đăng nhập hay tag thì trừ. Kết quả nằm trong (0, 1), 0,5 là trung tính.
- Ý tưởng "trang mẹ tốt thì con cũng tốt" gọi là **QFirst**.

Sau đó `QualityPrioritizer` đổi điểm thành làn:

| Điểm | Làn |
|---|---|
| ≥ 0,60 | f1 |
| ≥ 0,50 | f2 |
| ≥ 0,42 | f3 |
| ≥ 0,35 | f4 |
| còn lại | f5 |


### 3. Front queue selector: người chọn làn

Nếu lúc nào cũng chọn f1 thì làn thường sẽ phải chờ mãi, tức là bị **bỏ đói**. Vì vậy bộ chọn (`WeightedRandomSelector`) **bốc ngẫu nhiên nhưng nghiêng về làn VIP**, theo tỉ lệ:

```
f1 : f2 : f3 : f4 : f5  =  16 : 8 : 4 : 2 : 1
```

Cứ khoảng 31 lần bốc thì có 16 lần lấy ở f1, 8 lần ở f2, và giảm dần như vậy. f5 vẫn được đi 1 lần nên không bị bỏ quên. Làn nào rỗng thì không được tính vào tỉ lệ.

Kết quả ra là **output URLs**: một dòng URL đã được sắp theo độ quan trọng.

---

## Nửa dưới: chia theo website, giữ lịch sự

### 4. Back queue router và Mapping Table: người phân loại theo website

Router nhìn URL xem nó thuộc **website nào** (*host*), ví dụ `vnexpress.net` hay `tuoitre.vn`. Mỗi website được giao **riêng một hàng** trong số b1, b2, …, bn. Trong code có 128 hàng (`BackQueues`).

**Mapping Table** là cuốn sổ ghi kiểu *"vnexpress đang ở hàng b3, tuoitre ở hàng b7"*. Nhờ cuốn sổ này, một URL vnexpress đến sau sẽ vào đúng hàng b3 và không lạc sang hàng khác.

> **Quy tắc quan trọng:** một hàng b chỉ chứa URL của **một** website.

Có 128 hàng nhưng có thể có hơn 128 website. Khi một hàng hết URL, nó được trả lại và có thể giao cho website khác. URL của các website chưa có hàng thì chờ ở nửa trên. Router chỉ kéo URL xuống khi còn hàng trống (`refillFrom`).

### 5. Back queue selector: người canh đồng hồ

Mỗi hàng b ghi một mốc giờ: *"website này được ghé lại lúc mấy giờ"*. Sau mỗi lần tải một trang, worker đặt lại thời gian chờ của website đó (*politeness thích ứng*):

```
thời gian chờ = lớn nhất của ( Crawl-delay trong robots.txt ,  2 × thời gian tải trang vừa rồi )
                nhưng phần "2 × thời gian tải" không quá 10 giây
                và tổng không bao giờ dưới 1 giây
```

- Bình thường, mỗi website **chờ ít nhất 1 giây**.
- Nếu `robots.txt` yêu cầu chờ lâu hơn (`Crawl-delay`) thì chờ theo đó.
- Nếu máy chủ trả lời chậm (có thể đang quá tải) thì chờ lâu hơn. Ví dụ tải mất 2 giây thì chờ 4 giây. Crawler tự giảm tốc khi website đang mệt.

Khi có worker rảnh, người canh giờ chọn hàng **tới giờ sớm nhất** và đưa URL đầu hàng cho worker.

Để tìm hàng đó nhanh, code dùng **min-heap** (đống nhỏ nhất): hàng tới giờ sớm nhất luôn nằm trên đỉnh. Vì vậy không phải dò qua cả 128 hàng, mỗi lần lấy chỉ tốn **O(log n)**.

### 6. Worker thread 1, 2, 3…: các shipper

Các worker chạy song song, mặc định 32 luồng (`CrawlConfig.threadCount()`). Mỗi worker nhận một URL, tải trang về, rồi làm tiếp các bước lọc và lưu.

---

## Tóm lại trong một đoạn

> URL đi vào thì được **chấm điểm và xếp làn** (nửa trên) để trang quan trọng được tải trước. Sau đó URL được **chia theo website** (nửa dưới): mỗi website có một hàng với đồng hồ riêng, để **không website nào bị ghé quá 1 lần mỗi giây**. Cuối cùng, worker nào rảnh thì lấy việc.

---

# Phần dưới của Hình 4: một worker xử lý một trang

![Sơ đồ toàn bộ crawler](<1 (3).png>)

Đến đây worker đã cầm một URL trên tay. Phần dưới của hình kể **worker làm gì với URL đó**, từ lúc tải trang đến lúc nhặt được link mới và gửi ngược lên đầu hình.

Quy ước màu trong Hình 4 của báo cáo:

| Màu ô | Ý nghĩa |
|---|---|
| **Cam, nét đứt** | Chỗ rẽ nhánh: hỏi một câu có/không |
| **Đỏ, chữ "vứt"** | Chỗ trang hoặc URL bị loại |
| **Xanh đậm, viền dày** | Thành phần "thông minh" (cụm `intel`): chấm điểm, uy tín, chống bẫy, lịch tải lại |
| **Xám** | Nơi lưu trữ (kho) |

Quay lại ví dụ công ty giao hàng: shipper đã nhận đơn, giờ phải **đi lấy hàng, kiểm tra hàng, cất vào kho, và ghi lại các địa chỉ mới thấy trên đường**.

---

## Đoạn 1: tải trang về

### 7. robots.txt cho phép? (ô cam)

Mỗi website có một tờ "nội quy cho robot" tên là `robots.txt`. Tờ này ghi những đường dẫn bot không được vào, và có thể ghi `Crawl-delay` (số giây phải nghỉ giữa hai lần tải).

- **Không cho phép** thì **vứt**, worker bỏ URL này và lấy URL khác.
- **Cho phép** thì đi tiếp.

Code: `UrlFilter.isAllowedByRobots`, đọc tệp bằng `RobotsTxtParser`.

### 8. HTML Downloader và DNS Resolver (nhãn 2.4)

**HTML Downloader** tải mã HTML của trang về.

Muốn tải thì phải biết máy chủ nằm ở đâu. **DNS Resolver** đổi tên miền (`vnexpress.net`) thành địa chỉ IP, giống tra số nhà từ tên cửa hàng. Tra DNS chậm, nên kết quả được **nhớ lại trong cache LRU**: tên miền nào tra rồi thì lần sau lấy ngay, và cache đầy thì bỏ tên lâu không dùng nhất.

### 9. Content Parser

Trang HTML có rất nhiều thứ thừa: thẻ, script, quảng cáo. **Content Parser** bóc ra phần cần dùng: **tiêu đề, mô tả ngắn (meta description), nội dung chữ, và ngôn ngữ trang tự khai báo**.

Parser **không** bóc link hay ảnh. Hai việc đó do Link Extractor và PNG Downloader làm sau, ở bước 17.

Nếu tải thất bại (mất mạng, tên miền không tồn tại), worker ghi lỗi rồi bỏ URL đó.

---

## Đoạn 2: kiểm tra hàng

### 10. Language Filter (ô cam)

Chỉ giữ trang **tiếng Việt** và **tiếng Anh**. Trang tiếng khác thì **vứt**.

### 11. Content Seen? (ô cam, nhãn 2.5)

Câu hỏi: *"Nội dung này đã lưu chưa?"*

Worker tính **vân tay SHA-256** của nội dung. Đây là một chuỗi ngắn, cố định, và hai nội dung khác nhau gần như không bao giờ ra cùng vân tay. Trước khi tính, chữ được đổi về chữ thường và khoảng trắng được gộp lại, nên hai bản chỉ khác dấu cách vẫn bị coi là trùng.

- **Trùng** thì **vứt**.
- **Mới** thì đi tiếp.

Bước này chỉ bắt **trùng tuyệt đối**. Sai một chữ là vân tay khác hẳn.

### 12. Near-dup? (ô xanh)

Bước này bắt trường hợp **gần giống**: hai trang chỉ khác ngày giờ hoặc phần bình luận.

Cách làm là **MinHash**: lấy từng cụm 3 từ liền nhau trong bài, rồi tóm cả bài thành một "chữ ký" 64 con số. Hai bài càng giống nhau thì chữ ký càng nhiều vị trí trùng. Để không phải so với từng bài đã thấy, chữ ký được chia làm 8 khúc, mỗi khúc kiểm tra trong một Bloom filter riêng (**LSHBloom**). Ngoài ra **tiêu đề cũng phải giống** thì mới bị tính là gần trùng.

Bước này **chỉ gắn cờ, không vứt**. Lý do: khi xem tay 14 trang bị gắn cờ, chỉ 1 trang là bản sao thật. Bộ lọc còn bắt nhầm nhiều nên chưa được phép vứt trang. Muốn vứt thật thì phải bật cấu hình `dropNearDuplicates`, mặc định tắt.

### 13. Đánh giá trang (ô xanh, nhãn 2.6)

Bước này thật ra chạy **ngay trước** Near-dup, vì chữ ký MinHash được tính chung ở đây (`CrawlIntelligence.assess`). Trong hình nó được vẽ sau cho dễ đọc.

**Chất lượng** của trang (`HeuristicQualityEstimator`) là một điểm từ 0 đến 1, cộng từ 5 phần:

| Phần | Trọng số | Ý nghĩa |
|---|---|---|
| Độ dài | 0,35 | Bài càng dài càng tốt, khoảng 600 từ trở lên là đủ điểm |
| Ít link | 0,25 | Trang toàn link mà ít chữ thì bị trừ |
| Đa dạng từ | 0,15 | Tỉ lệ từ khác nhau, để bắt trang lặp đi lặp lại một cụm |
| Có câu hoàn chỉnh | 0,15 | Tỉ lệ từ kết thúc bằng `.` `!` `?` |
| Tiêu đề | 0,10 | Tiêu đề đủ dài (khoảng 25 ký tự) |

**Loại trang** (`PageTypeClassifier`), dựa trên số từ và số link:

- **INDEX**: trang chủ hoặc trang chuyên mục, nhiều link so với chữ.
- **CONTENT**: trang bài viết, từ 150 từ trở lên và ít link.
- **OTHER**: không thuộc hai loại trên.

### 14. Content Storage (ô xám)

Trang qua hết các bước trên thì được **cất vào kho**. Nếu URL này đã có bản ghi trong kho thì dừng ở đây, không tính là trang mới.

### 15. DomainReputation và RecrawlScheduler (ô xanh bên trái, nhãn 2.7 và 2.8)

Chỉ sau khi **lưu kho thành công**, worker mới ghi nhận kết quả đánh giá (`CrawlIntelligence.record`). Việc này gồm ba phần:

**a. Nhớ chất lượng và loại của trang này.** Các link con của trang sẽ dùng thông tin này khi được chấm điểm (QFirst ở bước 2).

**b. DomainReputation** chấm **uy tín của cả website**, cập nhật bằng trung bình mũ:

```
uy tín mới = 0,9 × uy tín cũ + 0,1 × chất lượng trang vừa tải
```

Một trang tệ không kéo sụp điểm ngay, nhưng nếu website tệ đều thì điểm sẽ giảm dần. Uy tín dùng ở **hai chỗ**:

- chiếm 25% điểm ưu tiên của mọi URL thuộc website đó (bước 2);
- quyết định website được bao nhiêu suất URL (HostGuard, bước 20).

**c. RecrawlScheduler** lên **lịch tải lại trang**. Trang hay đổi nội dung thì quay lại sớm. Trang ít đổi thì giãn ra:

- Nội dung **đổi thật** (MinHash giống nhau dưới 90%): chu kỳ **chia đôi**, tối thiểu 1 giờ.
- **Không đổi**: chu kỳ **nhân 1,5**, tối đa 720 giờ (30 ngày).

Các trang chờ tải lại nằm trong một **min-heap theo giờ đến hạn**, nên trang đến hạn sớm nhất luôn ở đỉnh.

> **Lưu ý:** mỗi trang lưu xong **có được đăng ký** vào lịch, nhưng hiện **chưa có chỗ nào lấy trang đến hạn ra để tải lại**: `pollDue` chỉ được gọi trong test. Nên crawler hiện chưa thật sự tải lại trang nào.

---

## Đoạn 3: thông báo cho các bộ phận phụ

### 16. CrawlEventBus: cái loa

Lưu xong, worker **phát loa**: *"Có trang mới!"* (`publishPage(PageEvent)`).

Worker không cần biết ai nghe. Bộ phận nào quan tâm thì tự đăng ký nghe loa. Nhờ vậy muốn thêm bộ phận mới thì chỉ cần cho nó nghe loa, không phải sửa worker. Loa có thể chạy ngay trong chương trình hoặc chạy qua Kafka.

### 17. Extension Module: ba bộ phận phụ

| Bộ phận | Làm gì | Kết quả đi đâu |
|---|---|---|
| **PNG Downloader** (`ImageDownloadService`) | Tìm ảnh trong trang (kể cả ảnh tải chậm kiểu lazy), lọc ảnh nhỏ/rác, phát sự kiện `ImageFound`. Có tải file ảnh về hay không là **tuỳ cấu hình** (`app.crawler.images.download`) | **Image Store** (xem qua `/api/images`), và Web Monitor đếm ảnh |
| **Web Monitor** (`CrawlAnalyticsService`) | Đếm số liệu: bao nhiêu trang, ngôn ngữ nào, bao nhiêu ảnh | **Prometheus**, bảng theo dõi |
| **Link Extractor** (`UrlExtractorService`) | Nhặt và chuẩn hoá các link trong trang | Hai nơi, xem dưới |

Link Extractor gửi kết quả đi **hai nơi**:

1. **Danh sách link ra của trang** (`OutlinksExtracted`) được ghi ngược vào bản ghi của trang trong **Content Storage**. Đây là mũi tên ngược lên kho trong hình, và là dữ liệu để tính **PageRank** về sau.
2. **Từng link một** đi xuống chuỗi lọc ở Đoạn 4.

---

## Đoạn 4: lọc link mới rồi quay lại vòng

Link Extractor nhặt được rất nhiều link, nhưng không phải link nào cũng đáng tải. Trong code, mỗi link đi qua **3 cửa theo đúng thứ tự này**:

```
URL Filter  →  URL Seen?  →  HostGuard  →  chấm điểm  →  input URLs
```

> **Chú ý:** Hình 4 trong báo cáo vẽ HostGuard **trước** URL Seen?, nhưng code chạy URL Seen? **trước** HostGuard. Hai cửa đầu nằm trong `UrlExtractorService.onPage`, còn HostGuard và chấm điểm nằm trong `CrawlerService.acceptDiscoveredUrl`. Hệ quả: một URL bị HostGuard chặn vẫn đã bị đánh dấu "đã gặp", nên sẽ không bao giờ được xét lại.

### 18. URL Filter

Loại các link rõ ràng là vô ích. Lần lượt kiểm tra:

- **quá độ sâu** cho phép (mặc định 3);
- không phải `http`/`https`;
- **không thuộc danh sách website được phép** crawl;
- là subdomain bản ngoại ngữ khác (ví dụ bản tiếng Trung, tiếng Nhật của báo Việt);
- là **file chứ không phải trang**: ảnh, `.css`/`.js`, tài liệu (`.pdf`, `.docx`), file nén (`.zip`), nhạc và video.

Kiểm tra robots.txt **không** nằm ở đây. Nó tốn một lần tải mạng nên để dành tới lúc worker lấy URL ra (bước 7).

### 19. URL Seen? (ô cam, nhãn 2.9)

Câu hỏi: *"Địa chỉ này gặp rồi chưa?"*

Crawler đã thấy hàng triệu URL, lưu nguyên chuỗi thì tốn bộ nhớ. Nên nó dùng **Bloom filter**: một dãy bit rất dài, mỗi URL bật vài bit. Muốn biết URL đã gặp chưa, chỉ cần xem các bit đó đã bật hết chưa.

- Bloom filter **có thể nhầm "gặp rồi"** (khoảng 1%), nhưng **không bao giờ nhầm "chưa gặp"**.
- Đổi lại, nó tốn ít bộ nhớ hơn nhiều so với lưu cả chuỗi.

Các URL cũng được ghi ra **URL Storage** để lần chạy sau nạp lại Bloom filter.

Kết quả có hai nhánh:

- **Đã gặp:** vứt. Riêng với URL **đang còn chờ** trong hàng, nếu nó vừa được tìm thấy từ một trang mẹ kém hơn thì điểm được tính lại, và URL bị **hạ xuống làn thấp hơn** nếu điểm mới thấp hơn. Đây là **QMin** (nhãn 2.10): một URL được đánh giá theo nơi tệ nhất trỏ tới nó. URL chỉ bị hạ, không bao giờ được nâng.
- **Chưa gặp:** đi tiếp sang HostGuard.

### 20. HostGuard (ô xanh)

Chặn **bẫy nhện**, tức những chỗ có vô số URL làm crawler đi mãi không ra. Ví dụ: lịch có nút "tháng sau" bấm mãi không hết, hoặc đường dẫn lặp `/a/b/a/b/a/b`. HostGuard dùng 4 luật đơn giản trên chuỗi URL:

1. URL dài quá 300 ký tự;
2. quá 5 tham số sau dấu `?`;
3. quá 12 đoạn đường dẫn;
4. một đoạn đường dẫn (không phải số) lặp từ 3 lần trở lên. Đoạn toàn số như ngày tháng thì được phép lặp.

Sau đó là **ngân sách theo website**:

```
số URL tối đa của một website = ngân sách gốc × (0,5 + uy tín)
```

Uy tín nằm trong [0, 1], nên website uy tín nhất được tới **1,5 lần** ngân sách gốc, website kém nhất chỉ còn **một nửa**. Nhờ vậy một website kém không chiếm hết cả phiên crawl.

Vi phạm thì **vứt**.

### 21. Chấm điểm rồi quay lại đầu vòng

URL qua cả 3 cửa thì được **chấm điểm** (công thức ở bước 2) rồi đưa vào `input URLs` ở đầu hình. Đây là mũi tên dài **quay ngược lên trên** trong hình.

### Vòng lặp khép lại

Mũi tên quay ngược đó làm cả hình thành **một vòng**: trang dẫn tới link mới, link mới thành trang mới, trang mới lại dẫn tới link mới hơn. Crawler tự lan rộng mà không cần ai đưa thêm địa chỉ. Vòng dừng khi đủ số trang tối đa, hết thời gian, hoặc không còn URL nào để tải.

---

## Các nhãn đỏ 2.1 đến 2.10

Mỗi nhãn là một mục trong báo cáo. Trong PDF, bấm vào nhãn sẽ nhảy tới mục đó.

| Nhãn | Ở ô nào | Nội dung |
|---|---|---|
| 2.1 | Prioritizer | Chấm mức ưu tiên, hàng đợi trước |
| 2.2 | Back queue selector | Min-heap canh giờ |
| 2.3 | Back queue selector | Phép lịch sự (giãn cách theo host) |
| 2.4 | DNS Resolver | Cache LRU |
| 2.5 | Content Seen? | Vân tay nội dung SHA-256 (và MinHash) |
| 2.6 | Đánh giá trang | Chấm chất lượng và loại trang |
| 2.7 | DomainReputation | Uy tín domain, chặn bẫy nhện |
| 2.8 | RecrawlScheduler | Lịch tải lại |
| 2.9 | URL Seen? | Bloom filter |
| 2.10 | Ô vứt cuối | QMin: hạ mức URL đang chờ |

---

## Tóm lại cả Hình 4

> **Nửa trên** (Frontier) quyết định **tải URL nào và lúc nào**: quan trọng thì trước, và mỗi website tối đa 1 lần mỗi giây.
> **Nửa dưới** là việc của worker: **tải trang, lọc bỏ** trang bị cấm, sai ngôn ngữ hoặc trùng lặp, **chấm điểm, lưu kho, phát loa**. Các bộ phận phụ lưu ảnh, đếm số liệu và **nhặt link mới**. Link mới qua 3 cửa lọc rồi **quay lại đầu vòng**.

---

## Câu hội đồng hay hỏi

**Hỏi:** *Sao không dùng một hàng đợi ưu tiên duy nhất cho gọn?*

**Đáp:** Một hàng duy nhất chỉ biết **độ quan trọng**, không biết **lịch sự**. Nếu 100 URL quan trọng nhất đều thuộc vnexpress, mọi worker sẽ dồn vào vnexpress cùng lúc, và website đó có thể chặn crawler. Tầng thứ hai sinh ra để chặn đúng chuyện này. Hai tầng giải hai bài toán xung đột nhau, nên phải tách riêng.

**Hỏi:** *Bloom filter nhầm thì sao?*

**Đáp:** Bloom filter chỉ nhầm một chiều: có thể báo "gặp rồi" khi thật ra chưa gặp, với xác suất khoảng 1%. Hậu quả là bỏ sót khoảng 1% URL mới. Nó không bao giờ báo "chưa gặp" cho URL đã gặp, nên không bao giờ tải lại một trang hai lần. Với crawler, bỏ sót một ít trang chấp nhận được hơn là tốn gấp nhiều lần bộ nhớ.

**Hỏi:** *Đã có SHA-256 rồi sao còn cần MinHash?*

**Đáp:** SHA-256 chỉ bắt trùng tuyệt đối: sai một chữ là vân tay khác hẳn. MinHash bắt trường hợp gần giống, ví dụ cùng bài nhưng khác giờ đăng. Thứ tự đặt là SHA-256 trước vì nó rẻ, MinHash sau.

**Hỏi:** *Lọc gần trùng có hiệu quả không?*

**Đáp:** Chưa chứng minh được. Bộ lọc gắn cờ 636 trên 10.030 trang, nhưng xem tay 14 mẫu thì chỉ 1 là bản sao thật. Vì vậy nó chỉ gắn cờ chứ không vứt trang.

**Hỏi:** *Chấm điểm ưu tiên có thật sự giúp tải trang tốt trước không?*

**Đáp:** Trên kho hiện có thì **chưa chứng minh được**: so với duyệt theo chiều rộng (BFS) thông thường, tỉ lệ tải được trang tốt chỉ chênh trong khoảng ±5 điểm phần trăm, ngang với độ dao động giữa các lần chạy. Lý do là kho đã được lọc sẵn nên tải ngẫu nhiên cũng đạt khoảng 75%. Các phần khác của Crawler có giá trị ở chỗ khác: chặn bẫy nhện, giãn cách theo từng host, và lịch tải lại (lịch này chưa chạy thật, xem bước 15). Những thứ đó chỉ phát huy trên web thật, kho tĩnh không đo được. Chi tiết ở `docs/crawler/README.md`, mục 4.

**Hỏi:** *Tại sao dùng event bus mà không cho worker gọi thẳng các bộ phận?*

**Đáp:** Để worker không phụ thuộc vào bộ phận nào. Thêm bộ phận mới (ví dụ lưu video) chỉ cần cho nó nghe loa, không phải sửa worker. Bus cũng chuyển được sang Kafka để tách các bộ phận ra máy khác.

---

## Đối chiếu khối trong hình với code

| Khối trong hình | Lớp trong code |
|---|---|
| Prioritizer | `frontier/QualityPrioritizer`, điểm từ `intel/PriorityModel` và `intel/UrlFeatureScorer` |
| f1 … fn | `frontier/FrontQueues` |
| Front queue selector | `frontier/WeightedRandomSelector` |
| Back queue router + Mapping Table + b1 … bn + Back queue selector | `frontier/BackQueues` |
| Cả khối, mặt tiền cho crawler | `frontier/UrlFrontier` (`addUrl`, `nextUrl`) |
| Worker threads | `CrawlerService.workerLoop` |
| Min-heap canh giờ | `datastructure/MinHeap` |
