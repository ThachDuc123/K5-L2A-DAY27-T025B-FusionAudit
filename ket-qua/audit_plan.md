# Kế hoạch mở ảnh CVAT · P2 (Trưởng nhật ký)

Mỗi lượt mở xong: P2 chép dòng vào `audit_log.csv` (reviewer = P2), điền `finding` bằng điều thấy thật trên ảnh. Sau đó P1 điền `checked=yes`, `correct=yes|no` vào dòng cờ tương ứng trong `flags_0N.csv`. Giới hạn: ≤ 30 lượt, ≤ 3 lượt mỗi track, ≤ 10 lượt mỗi sequence. Dành 8 lượt cho seq05.

| # | seq | frame | track_id | cam | reason |
| -: | --- | ---: | --- | --- | --- |
| 1 | sequence_01 | 7 | 1 | cam03 | calib_step: đối chứng trước bước nhảy, xe đỗ |
| 2 | sequence_01 | 8 | 1 | cam03 | calib_step: xe đỗ lệch từ frame 8 (18,7 px)? |
| 3 | sequence_01 | 12 | 7 | cam03 | calib_step: xe chạy lệch như xe đỗ (20,5 px)? |
| 4 | sequence_01 | 15 | 2 | cam03 | calib_step: bước nhảy có giữ đến cuối không |
| 5 | sequence_01 | 9 | 3 | cam01 | size_drift: l 4,35 m trước khi đổi |
| 6 | sequence_01 | 10 | 3 | cam01 | size_drift: l 5,44 m, box có to hơn xe không |
| 7 | sequence_03 | 2 | 1 | cam05 | moving_only: xe đỗ khớp (1,9 px)? |
| 8 | sequence_03 | 2 | 7 | cam05 | moving_only: xe chạy lệch theo hướng chạy (12,5 px)? |
| 9 | sequence_03 | 15 | 8 | cam05 | moving_only: đối chứng sau frame 10 (5,0 px) |
| 10 | sequence_03 | 7 | 2 | cam01 | yaw_flip: hướng đầu xe ngược 180°? |
| 11 | sequence_03 | 11 | 4 | cam01 | implied_speed: trước khi đổi ID |
| 12 | sequence_03 | 12 | 4 | cam01 | implied_speed: ID 4 nhảy sang xe ở x = 32 m? |
| 13 | sequence_03 | 12 | 6 | cam01 | implied_speed: ID 6 nhảy sang xe ở x = 23 m? |
| 14 | sequence_04 | 5 | 5 | cam01 | size_plausible: l = 9,5 m, xe con hay xe dài? |
| 15 | sequence_04 | 6 | 90 | cam01 | no_support: có vật thể thật trong box không |
| 16 | sequence_04 | 10 | 90 | cam03 | no_support: góc khác, xác nhận box ma |
| 17–22 | dự phòng | | | | cho cờ nào còn tranh cãi |
| 23–30 | sequence_05 | | | | hold-out, sau tag `lock-d27` |

Đủ mỗi luật ≥ 3 cờ (hoặc tất cả nếu ít hơn): calib_step 1/1, moving_only 1/1, size_plausible 1/1, size_drift 2/2, implied_speed 2/2, no_support 1/1. Mỗi track tối đa 3 lượt: track 1 seq01 dùng 2 lượt, track 4 seq03 dùng 2 lượt.
