# Báo cáo cá nhân — Lê Văn Trung Tính — 2A202603145

## 1. Thông tin thành viên

- Họ tên: Lê Văn Trung Tính
- MSSV: 2A202603145
- Email: 26ai.tinhlvt@vinuni.edu.vn
- Bí danh & vai trò trong nhóm: P2 · Trưởng nhật ký (CVAT)

## 2. Phần việc phụ trách và đóng góp cụ thể

- Ngưỡng đã đề xuất và con số làm căn cứ: Không đề xuất ngưỡng; góp ý giữ `calib_min_frames: 3` để một frame nhiễu không tốn lượt mở ảnh.
- Một cờ đã xem trên CVAT (seq / frame / track / camera, đúng hay sai, vì sao): seq03 / frame 12 / track 6 / cam01: đúng. ID 6 nhảy sang xe xanh gần, ID 4 sang xe xa, nên đây là đổi ID chứ không phải box đặt sai vị trí.
- Một lần đổi ý khi thấy số liệu mới: Ban đầu định ghi seq04 track 90 cam03 frame 10 làm lượt xác nhận thứ hai, nhưng track 90 không nằm trong khung cam03; lượt đó không có thông tin. Rút kinh nghiệm: kiểm camera nhìn thấy track trước khi tiêu lượt.
- Dấu hiệu tin nhất để phân biệt calibration và đồng bộ: Xe đỗ có khớp ảnh không: seq03 cam05 xe đỗ chỉ 1,9 px nên không phải calibration.

## 3. Bằng chứng

- Các dòng đã ghi / phụ trách trong `ket-qua/`: `audit_log.csv` (người duy nhất ghi), `audit_plan.md`, cột Đã xem/Đúng/Sai trong `check_report.md`.

## 4. Exit ticket (3 câu)

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời: Lỗi đồng bộ thời gian giữa camera và LiDAR, vì calibration sai thì xe đỗ cũng lệch. Mã SNS (chấp nhận PRC). Ví dụ trong lab: seq03 cam05 frame 0–9, xe đỗ 1,9 px, xe chạy 12,5 px.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Nếu chỉnh ngưỡng sau khi thấy seq05 thì ngưỡng được may theo đáp án, precision đo trên seq05 không còn trung thực. Tag `lock-d27` chứng minh ngưỡng (ví dụ `v_max_car_ms: 30`) được chọn chỉ từ seq01–04.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (1) Đổi ID giữa hai xe: box nhảy sang xe khác, như seq03 track 4/6 nhảy 9 m giữa frame 11 và 12 (84 m/s). (2) Box của một xe đặt sai vị trí ở một frame. Mở ảnh frame 12 của track đó: nếu box nằm đúng trên một xe nhưng là xe khác frame 11 thì là đổi ID; nếu box nằm chỗ trống thì là đặt sai vị trí.
