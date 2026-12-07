# Giải thích Hình 4: Sơ đồ crawler của CocCoc Plus

Viết cho người chưa biết gì về công cụ tìm kiếm. Hình gốc nằm trong `docs/report/search_engine_knowledge_vi.tex` (Hình 4, phần "Thu thập trang"). Nửa trên của hình chính là ảnh `1 (4).png` trong thư mục này.

## Hình này vẽ cái gì?

Hình vẽ **cách chương trình tự đi "đọc" hàng triệu trang web để lấy dữ liệu cho công cụ tìm kiếm**. Chương trình này gọi là *crawler* (con nhện web).

**Ví dụ đời thường.** Bạn muốn lập danh bạ mọi quán ăn trong thành phố. Bạn có một xấp tờ giấy ghi địa chỉ quán cần ghé. Bạn cử nhiều nhân viên đi, mỗi người ghé một quán, ghi lại thông tin, và nhặt thêm địa chỉ quán mới được nhắc tới. Hình này là bản thiết kế toàn bộ hệ thống đó, đọc từ trên xuống dưới. Hình chia làm 3 vùng.

---

## Vùng 1: URL Frontier ("phòng điều phối địa chỉ", khung nét đứt trên cùng)

**URL** là địa chỉ một trang web. Vùng này quyết định **trang nào được ghé trước, trang nào sau**.

| Khối trong hình | Giải thích dễ hiểu |
|---|---|
| **seed URLs → input URLs** | Danh sách địa chỉ ban đầu mà người lập trình đưa vào, giống vài quán đầu tiên bạn viết sẵn. |
| **Prioritizer** | Người chấm điểm ưu tiên. Trang gần điểm xuất phát, hoặc là trang `.vn`, hoặc được nhiều trang khác nhắc tới thì được ưu tiên hơn. |
| **f1 đến f5 (hàng đợi trước)** | 5 hàng xếp theo độ ưu tiên: f1 là "làn VIP", f5 là "làn thường". |
| **Front queue selector** | Người chọn hàng nào đi tiếp. Chọn ngẫu nhiên nhưng nghiêng về làn VIP (tỉ lệ 16:8:4:2:1), nên làn thường vẫn được đi, không bị bỏ đói. |
| **Back queue router + Mapping Table** | Người phân loại theo **website**. Mỗi website (host) có một hàng riêng b1 đến b128. Bảng ghi nhớ "website nào đang ở hàng nào". |
| **Back queue selector** | Người canh giờ. Mỗi website chỉ được ghé **1 lần mỗi giây**, để không dồn dập làm sập trang người ta. Đây là phép lịch sự của crawler (*politeness*). |

**Tại sao phải chia hàng trước rồi hàng sau?** Hàng trước lo "việc gì quan trọng". Hàng sau lo "đừng làm phiền một website quá nhiều".

---

## Vùng 2: Worker threads và luồng xử lý một trang (giữa hình)

**Worker** là các nhân viên chạy song song. Mỗi worker nhận một URL và xử lý lần lượt các bước sau.

1. **robots.txt cho phép?** Mỗi website có "biển nội quy" cho robot. Biển cấm thì **vứt**, bỏ qua trang đó.
2. **HTML Downloader** tải trang về. **DNS Resolver** đổi tên miền (như `vnexpress.net`) thành địa chỉ máy chủ, giống tra số nhà từ tên đường. Kết quả được nhớ lại bằng cache (mục 2.5).
3. **Content Parser** bóc phần chữ ra khỏi mã HTML.
4. **Language Filter** chỉ giữ tiếng Việt và tiếng Anh. Trang tiếng khác thì vứt.
5. **Content Seen?** Kiểm tra xem nội dung này đã có chưa, bằng "vân tay" SHA-256 của nội dung. Trùng thì vứt, tránh lưu hai bản giống nhau (mục 2.4).
6. **Content Storage** lưu trang mới vào kho.
7. **CrawlEventBus** phát một thông báo: "có trang mới vừa lưu!". Nó giống cái loa thông báo trong công ty, ai quan tâm thì nghe.

Các ô **cam nét đứt** là chỗ rẽ nhánh (có/không). Các ô **"vứt" màu đỏ** là chỗ trang bị loại.

---

## Vùng 3: Extension Module ("các phòng ban phụ", dưới cùng)

Ba bộ phận nghe thông báo từ loa ở bước 7 và làm việc riêng:

| Bộ phận | Làm gì |
|---|---|
| **PNG Downloader** | Ghi nhận các ảnh trong trang, rồi đưa vào Image Store. |
| **Web Monitor** | Đếm số liệu (bao nhiêu trang, ngôn ngữ nào, ảnh nào) và đẩy lên Prometheus, một bảng theo dõi. |
| **Link Extractor** | Nhặt các liên kết trong trang, qua **URL Filter** rồi **URL Seen?**. |

**URL Seen?** hỏi "địa chỉ này gặp rồi chưa?". Nó dùng Bloom filter, một cách nhớ rất tiết kiệm bộ nhớ (mục 2.3). Gặp rồi thì vứt. Chưa gặp thì **đưa ngược lên đầu hình (input URLs)**.

Mũi tên quay ngược lên đó khiến hình thành **một vòng lặp**: trang này dẫn tới trang mới, trang mới lại dẫn tới trang mới hơn. Nhờ vậy crawler tự mở rộng mà không cần ai đưa thêm địa chỉ.

---

## Các nhãn đỏ 2.1 đến 2.5

Đây là 5 "mẹo kỹ thuật" nằm ngay trong hình. Mỗi mẹo có một mục riêng trong báo cáo để giải thích sâu.

| Nhãn | Ở đâu | Là gì |
|---|---|---|
| 2.1 | Prioritizer | Chấm mức ưu tiên |
| 2.2 | Back queue selector | Hàng đợi ưu tiên (heap) để canh giờ |
| 2.3 | URL Seen? | Bloom filter |
| 2.4 | Content Seen? | Vân tay nội dung |
| 2.5 | DNS Resolver | Cache LRU |

---

## Tóm lại trong một câu

Crawler lấy một xấp địa chỉ, **sắp thứ tự ưu tiên, giữ phép lịch sự với từng website, tải trang, lọc bỏ trang cấm, sai ngôn ngữ hoặc trùng lặp, lưu lại, rồi nhặt các địa chỉ mới trong trang để quay lại làm tiếp**.
