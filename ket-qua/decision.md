# Quyết định bàn giao · Day 27

| Sequence | Đơn vị (camera/track/đoạn) | Quyết định | Con số làm bằng chứng | Điều kiện |
| --- | --- | --- | --- | --- |
| 01 | cam03, frame 8–19 | Hold (SNS) | Lệch 1,10° (≈ 19 px); xe đỗ 18,7 px và xe chạy 20,5 px, frame 0–7 chỉ 1,4 px | Hiệu chỉnh lại calib cam03 từ frame 8, chạy lại `calib_step` cho kết quả < 0,5° |
| 01 | cam03, frame 0–7 | Release | Lệch 0,07–0,17° | |
| 01 | track 3, frame 10–19 | Rework (LBL) | l 4,35 m → 5,44 m (+25%) | Sửa l về 4,35 m; `size_drift` hết cờ |
| 01 | cam01, cam05, các track còn lại | Release | Lệch trung vị 2,4 px, không có cờ | |
| 02 | cả sequence (3 camera, 10 track) | Release | 0 cờ; lệch tối đa 0,25° so với ngưỡng 0,5° | |
| 03 | cam05, frame 0–9 | Hold (SNS) | Xe chạy lệch 12,5 px, xe đỗ 1,9 px (gap 9,7 px) | Bù lệch timestamp cam05, chạy lại `moving_only` cho gap < 6 px |
| 03 | cam05, frame 10–19 | Release | Gap 2,8 px < 6 px | |
| 03 | track 2, frame 6–9 | Rework (LBL) | Yaw lật 180° rồi lật về ở frame 10 | Sửa yaw về hướng của frame 0–5 |
| 03 | track 4 và 6, từ frame 12 | Rework (LBL) | Tốc độ ngầm 84 m/s với hai xe đỗ (x = 23 m và 32 m) đổi ID | Đổi lại ID cho frame 12–19; `implied_speed` hết cờ |
| 03 | cam01, cam03, các track còn lại | Release | Lệch trung vị 2,1–2,2 px | |
| 04 | track 5, cả sequence | Rework (LBL) | l = 9,50 m, xe con khác dài 4,21–4,90 m | Sửa kích thước về cỡ xe con, hoặc đổi lớp nếu ảnh cho thấy xe dài |
| 04 | track 90, frame 4–11 | Rework (MDL) | < 10 điểm LiDAR cả 8 frame, speed 0, không khớp detection 2D | Xóa box ma; thêm luật lọc box tiền gán nhãn < 10 điểm |
| 04 | 3 camera, các track còn lại | Release | Lệch trung vị 1,8–3,1 px | |
| 05 | cam01, frame 12–19 | Hold (SNS) | Lệch 0,75°; xe đỗ 13 px và xe chạy 12 px, frame 0–11 chỉ 0,09–0,17° | Hiệu chỉnh lại calib cam01 từ frame 12, chạy lại `calib_step` cho kết quả < 0,5° |
| 05 | cam01, frame 0–11 | Release | Lệch 0,09–0,17° | |
| 05 | track 3 và 8, từ frame 15 | Rework (LBL) | Tốc độ ngầm 95 và 91 m/s; ID 3 nhảy từ xe đỗ (19; −6) sang xe chạy (14; 2) | Đổi lại ID cho frame 15–19; `implied_speed` hết cờ |
| 05 | cam03, cam05, các track còn lại | Release | Lệch trung vị ≤ 4 px; không track nào thiếu điểm hay sai size/yaw | |

Mã nguyên nhân: `LBL` (người gán nhãn; box ma chấp nhận cả `MDL`), `MDL` (mô hình tiền gán nhãn / box ma), `SNS` (cảm biến/calib; đồng bộ chấp nhận cả `PRC`), `PRC` (quy trình/xử lý dữ liệu; đồng bộ chấp nhận cả `SNS`).
Hold: ghi rõ cần kiểm gì thêm.

Lý do ngưỡng (nhánh A): xem `ket-qua/thresholds.yaml`. Chỉ đổi `v_max_car_ms` 50 → 30 vì tốc độ bước frame lớn nhất ở track khỏe là 14,1 m/s. Các ngưỡng còn lại giữ mặc định vì đã tách đuôi phân bố: lệch khỏe ≤ 0,25° so với 0,5°, gap khỏe ≤ 4,5 px so với 6 px.
