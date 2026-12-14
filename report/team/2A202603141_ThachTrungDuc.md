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
   - Trả lời: Lỗi đồng bộ thời gian, mã SNS (chấp nhận PRC). Tôi nhìn theo ngưỡng `moving_px`: ở camera khỏe, xe chạy lệch hơn xe đỗ tối đa 4,5 px. Seq03 cam05 frame 0–9 lệch hơn tới 9,7 px, vượt ngưỡng 6 px. Nếu là calibration thì xe đỗ cũng phải lệch, nhưng xe đỗ ở đó chỉ 1,9 px.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Vì ngưỡng phải được chọn khi chưa thấy đáp án. Tôi đổi `v_max_car_ms` từ 50 xuống 30 dựa trên tốc độ khỏe lớn nhất 14,1 m/s của seq01–04. Nếu sửa sau khi thấy seq05 có cờ 95 m/s thì kết quả 3/3 ở seq05 không còn chứng minh được gì. Tag `lock-d27` ghi lại rằng ngưỡng đã chốt trước.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (1) Hai xe bị đổi ID cho nhau. (2) Box của một xe bị đặt sai chỗ ở một frame. Trước khi mở ảnh, tôi xem số: ở seq05, track 3 đi từ (19; −6) sang (14; 2) còn track 8 đi ngược lại, cùng ở frame 15. Hai track đổi chỗ cho nhau gợi ý đổi ID. Sau đó mở một lượt frame 15 cam05, chỉ tô track 3: box nằm trên xe khác là đổi ID, nằm trên mặt đường trống là đặt sai chỗ.
