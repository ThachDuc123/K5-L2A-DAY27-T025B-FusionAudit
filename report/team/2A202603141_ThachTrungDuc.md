# Báo cáo cá nhân — Thạch Trung Đức — 2A202603141

## 1. Thông tin thành viên

- Họ tên: Thạch Trung Đức
- MSSV: 2A202603141
- Email: 26ai.ductt3@vinuni.edu.vn
- Bí danh & vai trò trong nhóm: P1 · Trưởng guideline + Người chạy lệnh

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Đề xuất `v_max_car_ms: 30` vì tốc độ bước frame lớn nhất ở track khỏe là 14,1 m/s; giữ `moving_px: 6.0` vì gap khỏe tối đa 4,5 px còn seq03 cam05 là 6,3–13,8 px.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): CHƯA KIỂM: chờ P2 mở CVAT; P1 điền `checked/correct` vào `flags_0N.csv` theo kết quả.
- Một lần đổi ý khi thấy số liệu mới: Định hạ `size_cv` xuống 0,02, nhưng thấy seq03 track 4/6 có size_cv 0,02 chỉ do đổi ID (đã có cờ `implied_speed`), nên giữ 0,05 để không cờ trùng.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: So sánh lệch xe đỗ và xe chạy cùng camera: seq01 cam03 18,7 px so với 20,5 px là calibration.

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/`: `thresholds.yaml` (toàn bộ dòng lý do), `track_health_01..04.csv`, `flags_01..04.csv`, `flags_holdout.csv` (sau tag).

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi đồng bộ thời gian giữa camera và LiDAR, vì calibration sai thì xe đỗ cũng lệch. Mã SNS (chấp nhận PRC). Ví dụ trong lab: seq03 cam05 frame 0–9, xe đỗ 1,9 px, xe chạy 12,5 px.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Nếu chỉnh ngưỡng sau khi thấy seq05 thì ngưỡng được may theo đáp án, precision đo trên seq05 không còn trung thực. Tag `lock-d27` chứng minh ngưỡng (ví dụ `v_max_car_ms: 30`) được chọn chỉ từ seq01–04.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (1) Đổi ID giữa hai xe: box nhảy sang xe khác, như seq03 track 4/6 nhảy 9 m giữa frame 11 và 12 (84 m/s). (2) Box của một xe đặt sai vị trí ở một frame. Mở ảnh frame 12 của track đó: nếu box nằm đúng trên một xe nhưng là xe khác frame 11 thì là đổi ID; nếu box nằm chỗ trống thì là đặt sai vị trí.
