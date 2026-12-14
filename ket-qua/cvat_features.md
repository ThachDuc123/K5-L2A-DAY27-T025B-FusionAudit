# Xưởng tính năng CVAT · Nhóm T025.2

Chỉ ghi số tổng hợp. Không dán ảnh, ảnh chụp màn hình hay nhãn gốc.

## Nhật ký chỗ đau khi dùng CVAT

| # | Đang làm gì | Tốn bao nhiêu (click / giây / frame phải lướt) | Mong CVAT làm gì | Bản trả phí có chưa? |
| --- | --- | --- | --- | --- |
| 1 | Tìm camera nào lệch và từ frame nào | 3 camera × 20 frame = 60 ô ảnh mỗi sequence, 240 ô cho seq01–04; lỗi thật chỉ nằm ở 22 ô | Tô màu frame × camera theo độ lệch hình chiếu để nhảy thẳng tới ô đỏ | không rõ |
| 2 | Phân biệt đổi ID với box đặt sai chỗ | Phải mở 2 frame liền nhau cho mỗi cờ `implied_speed`; seq05 phí 2/7 lượt vì nhãn ID quá nhỏ khi tô 2 track cùng lúc | Báo cặp track đổi chỗ ở cùng frame và đề xuất đổi lại ID | không rõ |
| 3 | Sửa kích thước / yaw của một track | seq01 track 3 sai 10 frame (10–19), seq03 track 2 lật yaw 4 frame (6–9): sửa từng frame một | Khóa kích thước theo track; cảnh báo yaw nhảy 180° khi xe đứng yên | không rõ |

## Thẻ 1 · Đèn tín hiệu camera + bác sĩ xe đỗ / xe chạy

| Mục | Nội dung |
| --- | --- |
| Nguồn | chỗ đau số 1 |
| Lỗi thật hoặc chỗ đau hôm nay | seq 01 · cam03 · frame 8–19 · lệch 1,10° (xe đỗ 18,7 px, xe chạy 20,5 px); seq 03 · cam05 · frame 0–9 · xe chạy lệch hơn xe đỗ 9,7 px |
| Họ lỗi | calibration / đồng bộ |
| Người gán nhãn đang khổ ở đâu | Lỗi lệch vài pixel không thấy được khi lướt từng frame, và nhìn một xe thì không biết là calibration hay đồng bộ. |
| Hành vi mong muốn trong CVAT | Khi mở task 3D có ảnh ngữ cảnh, CVAT hiện lưới frame × camera tô màu theo độ lệch hình chiếu, tách xe đỗ và xe chạy, để người duyệt biết ngay "cam03 lệch calibration từ frame 8". |
| CVAT hiện có | Từ v2.84 chiếu cuboid lên ảnh ngữ cảnh, nhưng chỉ xem từng frame một. |
| Còn thiếu | Không có số đo độ lệch tổng hợp theo camera và theo thời gian; chưa tìm thấy issue tương ứng. |
| Tier | ⭐ + ⭐⭐ (ghép "Đèn tín hiệu camera" và "Bác sĩ xe đỗ / xe chạy") |

## Thẻ 2 · Phát hiện và đổi lại ID bị tráo

| Mục | Nội dung |
| --- | --- |
| Nguồn | lỗi nhãn / chỗ đau số 2 |
| Lỗi thật hoặc chỗ đau hôm nay | seq 03 · track 4 và 6 · frame 12–19 · tốc độ ngầm 84 m/s; seq 05 · track 3 và 8 · frame 15–19 · 95 và 91 m/s |
| Họ lỗi | ID swap |
| Người gán nhãn đang khổ ở đâu | Luật tốc độ báo 2 cờ cho 1 lỗi, và phải mở ảnh 2 frame mới biết là đổi ID hay đặt sai box. |
| Hành vi mong muốn trong CVAT | Khi hai track cùng nhảy xa bất thường ở một frame và đổi chỗ cho nhau, CVAT gộp thành một cảnh báo "đổi ID" và có nút đổi lại ID từ frame đó, để sửa một lần cho cả đoạn. |
| CVAT hiện có | Có tách / gộp track bằng tay. |
| Còn thiếu | Không tự phát hiện hai track đổi chỗ; chưa tìm thấy issue tương ứng. |
| Tier | ⭐⭐ / 🃏 |

## Thẻ 3 · Khóa kích thước, chống lật yaw, xóa box ma

| Mục | Nội dung |
| --- | --- |
| Nguồn | lỗi nhãn / chỗ đau số 3 |
| Lỗi thật hoặc chỗ đau hôm nay | seq 01 · track 3 · frame 10–19 · dài thêm 25%; seq 03 · track 2 · frame 6–9 · yaw lật 180° khi xe đỗ (0,48 m/s); seq 04 · track 90 · frame 4–11 · < 10 điểm LiDAR |
| Họ lỗi | size drift / yaw lật / ghost |
| Người gán nhãn đang khổ ở đâu | Mỗi frame sai phải sửa tay, dù kích thước một xe không đổi suốt track. |
| Hành vi mong muốn trong CVAT | Khi một track có kích thước lệch > 10% so với các frame đầu, hoặc yaw nhảy ~180° khi xe đứng yên, CVAT đề xuất giá trị chuẩn và áp cho cả đoạn bằng một click. |
| CVAT hiện có | Nội suy vị trí giữa keyframe của track. |
| Còn thiếu | Không có khóa kích thước theo track, không cảnh báo yaw lật hay box không có điểm LiDAR; chưa tìm thấy issue tương ứng. |
| Tier | ⭐ (ghép "Khóa kích thước", "Chống lật hướng" và "Máy dò bóng ma") |

---

## Tính năng đã làm thật: thẻ 1 + 2 + 3 trong một trang

**Chạy lại (≤ 5 dòng, từ gốc repo):**

```bash
for s in 01 02 03 04; do python ket-qua/tinh-nang/audit_board.py --seq data/sequence_$s --thresholds ket-qua/thresholds.yaml --out ket-qua/tinh-nang/board_$s.html --summary ket-qua/tinh-nang/board_summary.csv; done
```

**Đầu ra:** `ket-qua/tinh-nang/board_0N.html`, mở bằng trình duyệt. Trên cùng là lưới đèn tín hiệu (2 hàng mỗi camera: độ lệch ° và chênh lệch xe chạy − xe đỗ), rê chuột lên ô để xem số. Giữa là chẩn đoán từng camera. Dưới là bảng đề xuất sửa nhãn và số cờ nhãn trước / sau. Số tổng hợp ghi vào `board_summary.csv`. Đề xuất sửa chỉ áp vào bản sao trong bộ nhớ rồi chạy lại đúng các luật của `fusion_checks_l2.py`; dữ liệu gốc không bị ghi đè. Script từ chối chạy trên `sequence_05`.

**Số đo trước / sau:**

| Sequence | Trước (cách cũ của nhóm) | Sau (có tính năng) | Ghi chú |
| --- | --- | --- | --- |
| 01 | 60 ô camera×frame phải lướt; 1 cờ nhãn phải sửa tay | 12/60 ô đỏ (cam03 frame 8–19); cờ nhãn 1 → 0 | chẩn đoán "calibration từ frame 8, 1,10°" khớp cờ đã xác nhận |
| 02 | 60 ô phải lướt | 0/60 ô đỏ; 0 đề xuất | sequence sạch, không báo nhầm |
| 03 | 60 ô phải lướt; 3 cờ nhãn (2 cờ cho cùng 1 lỗi đổi ID) | 10/60 ô đỏ (cam05 frame 0–9); cờ nhãn 3 → 0 | đổi ID 4↔6 gộp thành 1 đề xuất |
| 04 | 60 ô phải lướt; 2 cờ nhãn | 0/60 ô đỏ; cờ nhãn 2 → 1 | track 5 (l = 9,5 m cả track) vẫn cần người xem |

Tổng seq01–04: còn **22/240** ô camera×frame cần nhìn thay vì 240, và cờ nhãn sau khi áp đề xuất còn **1/6**.

**Giới hạn đã biết:**
- Đổi ID chỉ bắt cặp hai track đổi chỗ trong phạm vi 2 m ở cùng một frame. Không bắt đổi ID giữa 3 xe hay giữa hai xe xa nhau.
- Khóa kích thước lấy 3 frame đầu làm chuẩn. Nếu lỗi có từ frame 0 (như seq04 track 5) thì không tự sửa được.
- Chống lật yaw chỉ áp cho xe đỗ, vì xe chạy có thể quay đầu thật.
- Chẩn đoán calibration / đồng bộ chỉ báo loại lỗi, chưa ước lượng góc lệch hay độ trễ (ms).
- Mới thử trên seq01–04.

**Dùng AI?** Có: trợ lý lập trình AI viết mã script. Nhóm kiểm bằng cách chạy lại trên seq01–04 và đối chiếu với 8 cờ đã xác nhận: ô đỏ trùng đúng cam03 frame 8–19 (seq01) và cam05 frame 0–9 (seq03); 4 đề xuất sửa trùng 5 cờ nhãn đã xác nhận đúng.

**Tốn lượt mở ảnh?** Không. Trang chỉ hiện số và màu, không hiện ảnh camera.
