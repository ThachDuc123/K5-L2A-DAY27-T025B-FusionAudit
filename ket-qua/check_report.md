# Bảng đúng/sai của bộ kiểm tra · Day 27

Ngưỡng: `ket-qua/thresholds.yaml` (nhánh A). Seq01–04: đã xem 8/8 cờ, 16 lượt mở ảnh (`audit_log.csv`). Cách xem: CVAT local không chạy được hôm làm bài (Docker bị xóa), nên nhóm vẽ cuboid, điểm LiDAR và detection 2D lên ảnh camera bằng `day27_geometry.project_box` (cùng phép chiếu với CVAT ≥ 2.84). Sẽ đối chiếu lại trên CVAT khi chạy lại được.

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | 01 | 1 | 1 | 1 | 0 | 1/1 | cam03 frame 8–19, 1,10° (≈ 19 px) |
| moving_only | 03 | 1 | 1 | 1 | 0 | 1/1 | cam05 frame 0–9, gap chạy − đỗ 9,7 px |
| size_plausible | 04 | 1 | 1 | 1 | 0 | 1/1 | track 5, l = 9,50 m cả 20 frame |
| size_drift | 01, 03 | 2 | 2 | 2 | 0 | 2/2 | seq01 track 3 frame 10–19 +25%; seq03 track 2 yaw_flip frame 6–9 |
| implied_speed | 03 | 2 | 2 | 2 | 0 | 2/2 | track 4 và 6 frame 11–12, 84 m/s: một lỗi đổi ID sinh 2 cờ (đúng cả 2 nhưng trùng lỗi) |
| no_support | 04 | 1 | 1 | 1 | 0 | 1/1 | track 90 frame 4–11, < 10 điểm |

Sequence sạch (nếu có) và ngưỡng đã chỉnh vì nó: sequence 02 không có cờ nào. Kiểm tra ngưỡng có quá lỏng không: ở seq02, độ lệch trung vị theo frame tối đa 0,25° (ngưỡng 0,5°), gap chạy − đỗ trung vị ≤ 1,5 px (ngưỡng 6 px), mọi track size_cv = 0 và yaw jump = 0°. Không có giá trị nào nằm sát ngưỡng, nên không chỉnh. Chỉ đổi `v_max_car_ms` 50 → 30, vì tốc độ bước frame lớn nhất ở track khỏe là 14,1 m/s; số cờ seq01–04 không đổi (8).

Tổng: 8/8 cờ đúng, không có cờ sai. Mẫu nhỏ (8 cờ), nên chưa kết luận được precision của luật trên dữ liệu mới. Một điểm yếu: `implied_speed` báo 2 cờ cho 1 lỗi đổi ID.

Sequence 05 (hold-out, chạy một lần sau tag `lock-d27`, ngưỡng không đổi): 3 cờ, đã xem 3/3, đúng 3/3. `calib_step` cam01 frame 12–19 (0,75°) đúng 1/1; `implied_speed` track 3 và 8 frame 14–15 (95 và 91 m/s) đúng 2/2. Cả hai cờ `implied_speed` là cùng một lỗi đổi ID, giống seq03. Kiểm lỗi lọt: cam03 và cam05 có gap chạy − đỗ ≤ 3 px; mọi track có l 4,25–4,80 m, yaw không đổi và đủ điểm LiDAR, nên không thấy lỗi nào bị bỏ sót. Quỹ lượt cả bài: 23/30.

Phân biệt đồng bộ và calibration: trên seq01 cam03 frame 8–19, xe đỗ (track 1–6) lệch 18,7 px, xe chạy (track 7–10) lệch 20,5 px. Hai nhóm lệch như nhau và bước nhảy giữ từ frame 8, nên đây là **calibration**. Trên seq03 cam05 frame 0–9, xe đỗ (track 1–6) lệch 1,9 px, xe chạy (track 7–10, 10,6–12,9 m/s) lệch 12,5 px. Chỉ xe chạy lệch, nên đây là **đồng bộ thời gian**.

Bảng độ lệch trung vị (px) theo camera:

| Seq | Camera | Đoạn frame | Xe đỗ | Xe chạy | Chạy − đỗ |
| --- | --- | --- | ---: | ---: | ---: |
| 01 | cam01 | 0–19 | 2,4 | 2,0 | -0,4 |
| 01 | cam03 | 0–7 | 1,4 | 2,9 | 1,5 |
| 01 | cam03 | 8–19 | 18,7 | 20,5 | 1,8 |
| 01 | cam05 | 0–19 | 2,4 | 2,2 | -0,3 |
| 02 | cam01 | 0–19 | 1,7 | 2,3 | 0,6 |
| 02 | cam03 | 0–19 | 1,6 | 3,1 | 1,5 |
| 02 | cam05 | 0–19 | 2,1 | 2,5 | 0,4 |
| 03 | cam01 | 0–19 | 2,2 | 1,7 | -0,5 |
| 03 | cam03 | 0–19 | 2,1 | 2,2 | 0,2 |
| 03 | cam05 | 0–9 | 1,9 | 12,5 | 10,6 |
| 03 | cam05 | 10–19 | 2,1 | 5,0 | 2,8 |
| 04 | cam01 | 0–19 | 2,6 | 2,1 | -0,5 |
| 04 | cam03 | 0–19 | 1,8 | 2,9 | 1,1 |
| 04 | cam05 | 0–19 | 3,1 | 2,3 | -0,8 |

Nhánh C: không áp dụng (nhóm làm nhánh A).
