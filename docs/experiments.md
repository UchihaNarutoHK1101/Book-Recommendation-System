# Quy trình benchmark

Kiểm tra dữ liệu thời gian trước khi chốt split. date_added là thời điểm thêm vào kệ, có thể khác ngày đọc hoặc chấm điểm. Nếu không xác định được thời điểm rating, ghi rõ giả định và tỷ lệ bản ghi bị loại. Gộp edition theo work_id khi ánh xạ được, tránh đề xuất lại cùng tác phẩm.

Chia theo hai mốc thời gian toàn cục gần tỷ lệ trong [cấu hình](../configs/benchmark.json). Fit TF-IDF, popularity và ALS trên train. Chỉ dùng rating 4–5 làm positive, rating 0 là chưa chấm. Loại các sách đã đọc trước mốc dự đoán. Chọn hyperparameter trên validation rồi khóa cấu hình trước khi đánh giá test. Dùng cùng catalog, tập user và lịch sử quan sát được cho cả bốn model. Ghi nhận số user hoặc sách bị loại và lý do.

| Thí nghiệm | Thay đổi | Giữ cố định | Đầu ra |
|---|---|---|---|
| 01 Overall | Model | User, catalog, K=10 | NDCG, Precision, Recall, Hit Rate và CI 95% |
| 02 History | Số sách thích được tiết lộ | Cùng user đủ 50 sách thích, cùng test và candidate pool | NDCG@10 theo độ dài lịch sử |
| 03 List size | K | Một ranking Top 50 cho mỗi user và model | Các metric theo K |
| 04 Fusion | Trọng số ALS | Score từng thành phần trên validation | NDCG@10 theo alpha |
| 05 Exposure | Model | Nhóm sách chia theo số tương tác train, 20/30/50% | Tỷ lệ hiển thị và catalog coverage |
| 06 Cost | Model | Phần cứng, số luồng, batch, warm-up, user | Train time, RAM, dung lượng, p50/p95 latency |

Ở 02, loại user đánh giá khỏi bước học item factors. Cấp lần lượt 1 đến 50 sách thích gần nhất để dựng profile và tính lại vector ALS. Khóa danh sách ứng viên bằng cách loại toàn bộ lịch sử đã đọc trước test ở mọi mức. Đây là mô phỏng thiếu tín hiệu cá nhân hóa trên nhóm đọc nhiều. Không suy rộng trực tiếp cho người mới.

Ở 04, chuẩn hóa min-max riêng từng model trên tập ứng viên của mỗi user. Nếu tất cả điểm bằng nhau, chuyển thành vector 0. Kiểm tra alpha 0 và 1 tái tạo ranking Content và ALS. Ở 06, tính cả chi phí hai thành phần khi báo cáo Hybrid.

Tính metric theo user rồi lấy trung bình trên cùng tập user có ít nhất một positive hợp lệ trong kỳ đánh giá. IDCG dùng tổng số positive hợp lệ của user, kể cả sách nằm ngoài Top K. Bootstrap theo cặp user khi so sánh model, lấy trung bình qua seed trước khi bootstrap. Báo cáo chênh lệch và CI 95%.

## Kiểm thử cần có

- NDCG@5 xấp xỉ 0.7227 với hits [1,1,1,0,0] và 5 positive. Đảo thứ hạng làm thay đổi NDCG nhưng giữ nguyên Recall@5.
- Không có sách đã đọc hoặc trùng ID trong Top K. Không có positive thì loại khỏi trung bình và đếm riêng.
- Tăng rating sau mốc train không thay đổi popularity train. Mapping sai phiên bản phải bị từ chối.
- Compare dùng đúng thứ tự response. Benchmarks không hiển thị kết quả mẫu như kết quả thực.
