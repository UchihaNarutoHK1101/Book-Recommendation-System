# Book-Recommendation-System

Grind là bản demo so sánh Popularity, TF-IDF, implicit ALS và Hybrid. Giao diện React gọi FastAPI để xếp hạng 15 đầu sách. Dữ liệu tương tác giả lập gồm 16 hồ sơ train và 6 hồ sơ đánh giá riêng. Kết quả Top 5 chỉ dùng để kiểm tra pipeline.

## Chạy trên máy

Cần uv, Python 3.10–3.12 và Node.js 22.12+. Mở hai terminal ở thư mục gốc.

```sh
uv sync --frozen
uv run uvicorn api.main:app --app-dir src
```

```sh
npm --prefix app ci
npm --prefix app run dev
```

Mở http://localhost:5173 để chọn sách, so thứ hạng và xem benchmark. API docs ở http://127.0.0.1:8000/docs.

```sh
uv run pytest -q
uv run python -m scripts.benchmark
npm --prefix app run build
```

Với hai file Goodreads Fantasy & Paranormal trong data/raw/, chạy `uv run python -m scripts.prepare` để chuyển sang Parquet. Xem tên file trong scripts/prepare.py. Cần xác minh timestamp, mapping edition và tập candidate trước khi huấn luyện trên dữ liệu thật. Sáu thí nghiệm, việc nạp model đã lưu và một số tính năng giao diện trong docs là kế hoạch tiếp theo. API demo hiện huấn luyện trong bộ nhớ, chỉ chọn sách yêu thích và tính báo cáo lần đầu gọi.

## Cấu trúc và mục tiêu từng file

```text
Grind/
├── app/                         Frontend React + TypeScript + Vite
│   ├── index.html
│   ├── package.json
│   ├── vite.config.ts
│   └── src/
│       ├── main.tsx              Khởi tạo React
│       ├── App.tsx               Điều hướng và bố cục chung
│       ├── pages/
│       │   ├── Discover.tsx      Chọn sách, xem Top K
│       │   ├── Compare.tsx       So thứ hạng theo cùng một lịch sử
│       │   └── Benchmarks.tsx    Kết quả trên tập đánh giá
│       ├── components/
│       │   ├── BookPicker.tsx    Tìm và chọn sách yêu thích
│       │   ├── BookCard.tsx      Tên, tác giả, vị trí, ảnh bìa dự phòng
│       │   ├── RankingTable.tsx  Hàng là sách, cột là model
│       │   └── MetricChart.tsx   Biểu đồ kèm bảng số liệu
│       ├── hooks/useShelf.ts     Quản lý sách đã đọc và sách thích
│       ├── api/
│       │   ├── client.ts         Gọi API, xử lý lỗi, hủy request cũ
│       │   └── types.ts          Kiểu dữ liệu từ OpenAPI
│       └── styles/theme.css      Typography, màu, khoảng cách
├── api/                         Backend FastAPI
│   ├── main.py                   Khởi tạo API, nạp một phiên bản model
│   ├── schemas.py                Kiểm tra input và định nghĩa response
│   ├── loader.py                 Kiểm tra manifest và ánh xạ book_id
│   └── routes/
│       ├── books.py              Tìm sách
│       ├── recommendations.py    Gọi hàm rank chung cho 1–4 model
│       └── benchmarks.py         Đọc báo cáo đã tổng hợp
├── src/grind/                   Thư viện Python dùng chung
│   ├── data/
│   │   ├── ingest.py             JSON.GZ → Parquet theo batch
│   │   ├── clean.py              ID, edition, rating, timestamp
│   │   └── split.py              Train / validation / test theo thời gian
│   ├── features/
│   │   ├── text.py               Mô tả + thể loại → TF-IDF
│   │   └── interactions.py       ID mapping và ma trận sparse
│   ├── models/
│   │   ├── base.py               Giao diện fit, score, save, load
│   │   ├── popularity.py         Bayesian weighted rating
│   │   ├── content.py            TF-IDF và cosine similarity
│   │   ├── als.py                Implicit ALS
│   │   └── hybrid.py             Chuẩn hóa và kết hợp score
│   ├── ranking.py                Lọc sách đã đọc, xử lý hòa điểm, Top K
│   └── evaluation/
│       ├── metrics.py            Precision, Recall, NDCG, Hit Rate
│       ├── exposure.py           Coverage và popularity bias
│       ├── statistics.py         Paired bootstrap theo user
│       └── runner.py             Chạy từng thí nghiệm và tổng hợp
├── scripts/                     Các lệnh chạy độc lập
│   ├── prepare.py
│   ├── train.py
│   ├── benchmark.py
│   └── export.py                 Xuất model và báo cáo cho API
├── configs/benchmark.json         Tham số thí nghiệm
├── contracts/examples/           JSON mẫu dùng cho UI và test API
├── data/                         raw/ → processed/ → splits/
├── artifacts/<run_id>/           manifest, model, vectorizer, ID mapping
├── reports/<run_id>/             summary.json, figures/, per_user.parquet
├── notebooks/                    01_data_audit, 02_eda, 03_results
├── tests/                        unit/, integration/
├── docs/                         frontend.md, experiments.md
└── pyproject.toml                Dependencies Python và cấu hình test
```

## Hai luồng chạy

```mermaid
flowchart LR
    D[Goodreads] --> P[Prepare] --> T[Train]
    T --> M[Model và catalog]
    M --> E[Benchmark]
    P --> E
    E --> R[Báo cáo tổng hợp]
    M --> A[FastAPI]
    R --> A
    A --> F[React]
```

Benchmark và API cùng gọi `grind.ranking`. Mỗi model trả điểm theo cùng thứ tự book_id. Hàm rank loại sách đã đọc, sắp xếp điểm giảm dần và dùng book_id tăng dần khi hòa điểm. Hybrid ghép điểm trước khi cắt Top K. API chỉ gửi kết quả Top K cho trình duyệt.

Mỗi lần chạy ghi lại cấu hình, seed, phiên bản dữ liệu, mốc chia tập, danh sách model và checksum của ID mapping trong manifest. API từ chối nạp model nếu mapping không khớp. Chỉ công khai số liệu tổng hợp. Dữ liệu từng user ở máy chạy benchmark.

## Thứ tự triển khai

1. Dùng [hợp đồng frontend](docs/frontend.md) và JSON mẫu để dựng Discover → Compare. Song song kiểm tra schema, tỷ lệ thiếu ngày và số user có rating hợp lệ.
2. Làm một luồng chạy xuyên suốt với Popularity trên dữ liệu nhỏ, từ prepare đến API và giao diện. Kiểm thử metric bằng ví dụ tính tay.
3. Thêm Content, ALS, Hybrid và kiểm tra cùng lịch sử cho cùng Top K ở API và benchmark khi dùng cùng model, catalog và quy tắc lọc.
4. Chạy [sáu thí nghiệm](docs/experiments.md), xuất báo cáo và nối màn hình Benchmarks.
