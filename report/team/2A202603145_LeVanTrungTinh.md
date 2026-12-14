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
   - Trả lời: Đồng bộ thời gian giữa camera và LiDAR, mã SNS (PRC cũng được). Khi xem seq03 cam05 frame 2, xe đỗ track 1 khớp khít cuboid. Cuboid của xe chạy track 7 lại trượt khoảng 35 px theo hướng xe chạy. Calibration sai thì cả cảnh lệch, nên xe đỗ khớp đã loại calibration.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Seq05 là bài kiểm tra trung thực duy nhất. Nếu chỉnh ngưỡng sau khi thấy seq05, 7 lượt mở ảnh tôi dùng cho seq05 chỉ còn xác nhận lại thứ đã được may sẵn. Khi đó con số 3/3 không nói gì về chất lượng bộ kiểm tra trên dữ liệu mới.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (1) Đổi ID giữa hai xe. (2) Box bị đặt sai vị trí ở một frame. Một lượt phân biệt: mở frame ngay sau bước nhảy và chỉ tô track bị cờ. Ở seq05 frame 15 cam05, ID 3 nằm trên xe tím đang chạy, trong khi frame 14 nó ở xe vàng đang đỗ, nên đây là đổi ID. Nếu box rơi vào chỗ trống thì là đặt sai. Tôi rút ra điều này sau 2 lượt phí do tô cả hai track, nhãn quá nhỏ không đọc được.
