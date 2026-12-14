# Báo cáo cá nhân — Đinh Quang Thắng — 2A202603152

## 1. Thông tin thành viên

- Họ tên: Đinh Quang Thắng
- MSSV: 2A202603152
- Email: 26ai.thangdq4@vinuni.edu.vn
- Bí danh & vai trò trong nhóm: P3 · Trưởng QC + Điều phối

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Không đề xuất ngưỡng; kiểm mỗi dòng lý do trong `thresholds.yaml` có một con số.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): CHƯA KIỂM: chờ P2; P3 cập nhật `flags_confirmed/flags_false` trong `qc6.csv` theo kết quả.
- Một lần đổi ý khi thấy số liệu mới: Ban đầu định Hold cả seq01 cam03, sau đó tách frame 0–7 (0,07–0,17°) Release, chỉ Hold frame 8–19.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: Bước nhảy giữ nguyên từ một frame (calib, seq01 cam03 từ frame 8) so với lệch tỉ lệ theo tốc độ xe (đồng bộ).

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/`: `qc6.csv`, `decision.md`, `present.pdf`, `group_report.md`, giữ giờ.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi đồng bộ thời gian giữa camera và LiDAR, vì calibration sai thì xe đỗ cũng lệch. Mã SNS (chấp nhận PRC). Ví dụ trong lab: seq03 cam05 frame 0–9, xe đỗ 1,9 px, xe chạy 12,5 px.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Nếu chỉnh ngưỡng sau khi thấy seq05 thì ngưỡng được may theo đáp án, precision đo trên seq05 không còn trung thực. Tag `lock-d27` chứng minh ngưỡng (ví dụ `v_max_car_ms: 30`) được chọn chỉ từ seq01–04.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (1) Đổi ID giữa hai xe: box nhảy sang xe khác, như seq03 track 4/6 nhảy 9 m giữa frame 11 và 12 (84 m/s). (2) Box của một xe đặt sai vị trí ở một frame. Mở ảnh frame 12 của track đó: nếu box nằm đúng trên một xe nhưng là xe khác frame 11 thì là đổi ID; nếu box nằm chỗ trống thì là đặt sai vị trí.
