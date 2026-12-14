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
   - Trả lời: Lệch đồng bộ, mã SNS hoặc PRC, không phải lỗi người gán nhãn. Vì vậy quyết định là Hold chứ không Rework nhãn. Đơn vị nhỏ nhất chỉ là camera đó trong đoạn frame bị lệch, ví dụ seq03 cam05 frame 0–9 (xe chạy 12,5 px, xe đỗ 1,9 px). Điều kiện mở Hold: bù lệch timestamp rồi chạy lại `moving_only` cho chênh lệch < 6 px.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Mỗi quyết định Release ở seq05 dựa vào việc bộ kiểm tra không báo cờ. Nếu ngưỡng được chỉnh sau khi thấy seq05, việc cam03 và cam05 không có cờ không còn chứng minh là chúng sạch, nên Release không có căn cứ. Tag `lock-d27` là bằng chứng cho người nhận bàn giao rằng ngưỡng có trước dữ liệu.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Trả lời: (1) Đổi ID giữa hai xe. (2) Box của một xe đặt sai chỗ ở một frame. Dấu hiệu trên bảng cờ: nếu có một track khác cùng báo tốc độ cao ở đúng các frame đó (seq03 track 4 và 6 cùng 84 m/s) thì nhiều khả năng là đổi ID. Một lượt mở frame sau bước nhảy sẽ xác nhận. Kết luận ảnh hưởng tới điều kiện Rework: đổi ID thì sửa ID cho cả hai track từ frame đó; đặt sai thì chỉ sửa một box.
