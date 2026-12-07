# Paper nền tảng cho CocCoc Crawl v2 (2024 trở lại đây)

Mỗi file PDF tải từ arXiv, đã mở và đọc phần phương pháp trước khi dùng. Cột cuối nói rõ **chỗ nào trong mã** dùng ý của bài.

| File | Bài báo | Nơi đăng | Ý được dùng | Mã |
|---|---|---|---|---|
| `arxiv-2502.13347.pdf` | Yu, Liu, Xiong. *CRAW4LLM: Efficient Web Crawling for LLM Pretraining* | arXiv 2025 (v3, 06/2025) | Ưu tiên theo **chất lượng nội dung** thay cho PageRank/indegree; chỉ cần 21% số URL mà đạt cùng chất lượng | `QualityEstimator`, `HeuristicQualityEstimator` |
| `arxiv-2506.16146.pdf` | Pezzuti, MacAvaney, Tonellotto. *Neural Prioritisation for Web Crawling* | ICTIR 2025 | **Lan truyền chất lượng** từ trang mẹ xuống con (QFirst), **QMin** khi gặp lại URL; thước đo harvest rate và speedup; mô phỏng trên đồ thị tĩnh | `PriorityModel`, `FrontQueues.demote`, `ReplaySimulator` |
| `arxiv-2611.27743.pdf` | Garapati, Alam. *Pre-Crawl Prioritization and Seed Classification for Large-Scale Web Archiving* | JCDL 2025 | Chấm điểm URL chỉ từ chuỗi URL (42 đặc trưng); **Domain Reputation** bằng trung bình mũ; công thức chu kỳ tải lại theo độ biến động | `UrlFeatureScorer`, `DomainReputation` |
| `arxiv-2505.06972.pdf` | Sasazawa, Sogawa. *Web Page Classification using LLMs for Crawling Support* | arXiv 2025 | Phân **trang INDEX / CONTENT**; bắt đầu từ trang INDEX để gom bài mới | `PageTypeClassifier`, `PriorityModel` (thưởng INDEX) |
| `arxiv-2411.04257.pdf` | Khan et al. *LSHBloom: Internet-Scale Text Deduplication* | PVLDB (v4 01/2026) | Thay bảng băm của MinHash-LSH bằng **một Bloom Filter cho mỗi dải**: bộ nhớ gần hằng số | `MinHasher`, `NearDuplicateFilter` |
| `arxiv-2601.17824.pdf` | Zerhoudi et al. *OwlerLite: Scope- and Freshness-Aware Web Retrieval for LLM Assistants* | WWW Companion 2026 | Phân biệt thay đổi **ngữ nghĩa** với thay đổi hình thức khi quyết định tải lại | `RecrawlScheduler` |
| `arxiv-2610.40855.pdf` | Rey-Escobar et al. *ProdCrawl: A Replayable Test Collection for Focused Crawling* | arXiv 10/2026 | Đánh giá crawler trên **bản sao tĩnh có thể phát lại** thay vì web sống | `ReplaySimulator` |
| `arxiv-2612.05157.pdf` | d'Hondt, Walsh. *How soon AI crawlers fetch new pages* | arXiv 12/2026 | Bối cảnh: crawler AI bỏ sót phần lớn trang mới, nên chọn trang nào để tải là bài toán thật | (bối cảnh, không có mã) |

**Không dùng ở đâu:** các bài này dùng mô hình thần kinh (fastText, QT5-Small, GPT-4o). CocCoc Crawl v2 thay bằng luật hình thức để chạy không cần GPU hay API; `QualityEstimator` là giao diện để cắm mô hình thần kinh vào sau mà không đổi phần còn lại.

**Nền tảng kinh điển** (chỉ để trích dẫn khi cần, chưa tải về): Heydon & Najork, *Mercator* (1999) cho frontier hai tầng, vốn là thiết kế v1; Manning, Raghavan & Schütze, *Introduction to Information Retrieval*, mục 20.2.
