# Frontend và API

Đề xuất React + TypeScript + Vite trong app/. Dùng một ứng dụng với ba route. Header gồm tên dự án, ba tab và nhãn Demo khi dùng fixtures. Bản đầu lưu danh sách sách bằng localStorage để người xem thử ngay, có nút xóa lịch sử. Không cần đăng nhập.

## 1. Discover · /

Trên desktop, cột trái chứa ô tìm theo tên hoặc tác giả, danh sách sách đã chọn và điều khiển model, K. Bên phải là danh sách xếp hạng có đánh số. Trên mobile đặt bộ chọn phía trên kết quả.

- Mặc định Hybrid, K = 10. Khi chưa chọn sách, hiển thị Popularity với nhãn rõ ràng. Sau khi người dùng chọn ít nhất một sách yêu thích, cho phép chạy cả bốn model.
- Chọn “Thích” cũng đánh dấu “Đã đọc”. Sách chỉ đánh dấu “Đã đọc” bị loại khỏi kết quả nhưng không dùng làm tín hiệu tích cực.
- Đổi lịch sử thì đánh dấu kết quả cũ và cho chạy lại. Nếu bỏ hết sách, quay về Popularity. Nếu API lỗi, giữ lựa chọn và cho thử lại. Không tự chuyển sang dữ liệu mẫu.
- Content dùng trung bình vector sách thích. ALS ước lượng vector cho người mới từ các item factor đã học, không train lại toàn bộ. Nếu không có sách nào có vector hợp lệ, trả trạng thái unavailable cho model liên quan.

## 2. Compare · /compare

Dùng lại lựa chọn từ Discover và gửi một request cho cả bốn model. Hiển thị bảng như ví dụ bên dưới. Dấu — nghĩa là sách nằm ngoài Top K. Trên điện thoại cuộn ngang và cố định cột tên sách.

| Sách | Popularity | Content | ALS | Hybrid |
|---|---:|---:|---:|---:|
| Dune | 1 | — | 1 | 2 |
| Mistborn | 2 | 1 | — | 1 |
| The Hobbit | — | 2 | 2 | — |

Dùng book_id để ghép các danh sách. Bấm vào tên model để sắp theo thứ hạng của model đó. Điểm thô của các model khác thang đo. Màn này chỉ so thứ hạng. Lịch sử nhập tay chưa có ground truth nên không hiển thị NDCG cho người đang dùng.

## 3. Benchmarks · /benchmarks

Hiển thị run_id, tập dữ liệu, số user, K và định nghĩa relevance. Mặc định mở bảng NDCG@10, Recall@10, Precision@10 và Hit Rate@10. Các tab tiếp theo là history length, K, alpha, exposure, efficiency. Ghi rõ validation ở biểu đồ chọn alpha. Khi chưa có báo cáo, hiển thị “Chưa chạy benchmark”. Không hiển thị số 0 thay cho dữ liệu thiếu.

## API v1

| Method | Path | Dữ liệu |
|---|---|---|
| GET | /api/v1/books?q=dune&limit=10 | Danh sách book_id, title, authors từ catalog đang phục vụ |
| POST | /api/v1/recommendations | [Request mẫu](../contracts/examples/request.json) và [response mẫu](../contracts/examples/response.json) |
| GET | /api/v1/benchmarks | Danh sách run_id có báo cáo công khai |
| GET | /api/v1/benchmarks/{run_id} | summary.json gồm run_id, dataset, n_users và danh sách experiments với split, model, k, metric, value, đơn vị và khoảng tin cậy nếu có |

ID dùng chuỗi. Giới hạn K từ 1 đến 50. liked_ids phải là tập con của read_ids. Loại ID lặp, trả 422 nếu ID ngoài catalog hoặc model không hợp lệ. Nếu catalog còn ít hơn K sách thì trả số sách có sẵn. Mỗi model trả status và danh sách book_ids theo thứ tự. Với unavailable, trả thêm reason và danh sách rỗng. Tách catalog sách khỏi ranking để cùng một sách chỉ cần gửi metadata một lần.

Fixture dùng ID và thứ hạng giả lập để phát triển UI. Khi API sẵn sàng, kiểm thử fixture theo schema OpenAPI rồi chuyển client sang API thật.
