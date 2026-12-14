# Báo cáo nhóm · Day 27

## 1. Thông tin nhóm

- Tên nhóm: T025.2
- Nhánh thực hiện: A
- Danh sách thành viên, MSSV và phân công vai: xem [TEAM.md](../../TEAM.md)

## 2. Tóm tắt ngưỡng và kết quả kiểm định

- Bảng ngưỡng đã khóa tại tag `lock-d27`: xem `ket-qua/thresholds.yaml`
- Bảng đúng/sai bộ kiểm tra và tách calibration vs đồng bộ: xem `ket-qua/check_report.md`
- Quỹ lượt mở ảnh đã dùng: `16 / 30` lượt (seq01: 5, seq03: 7, seq04: 4; còn 14 lượt cho seq05) (chi tiết trong `ket-qua/audit_log.csv`)

## 3. Kết quả sequence kiểm tra (sequence 05)

Tóm tắt cờ phát hiện trong `ket-qua/flags_holdout.csv` sau tag `lock-d27`:

CHO_HOLDOUT: P1 chạy seq05 đúng một lần sau khi push tag `lock-d27`; P3 điền tóm tắt (số cờ, luật, camera/track, frame) tại đây.

## 4. Quyết định bàn giao và điều kiện

Tổng hợp quyết định theo đơn vị nhỏ nhất (chi tiết trong `ket-qua/qc6.csv` và `ket-qua/decision.md`):

- seq01 cam03 frame 8–19: Hold (SNS), lệch 1,10°. Điều kiện: hiệu chỉnh lại, `calib_step` < 0,5°.
- seq03 cam05 frame 0–9: Hold (SNS), xe chạy 12,5 px so với xe đỗ 1,9 px. Điều kiện: bù timestamp, gap < 6 px.
- Rework (LBL): seq01 track 3 (+25% chiều dài), seq03 track 2 (yaw lật 180°), seq03 track 4/6 (đổi ID từ frame 12, 84 m/s), seq04 track 5 (l = 9,5 m).
- Rework (MDL): seq04 track 90 (box ma, < 10 điểm, frame 4–11).
- Release: seq02 toàn bộ (0 cờ) và mọi camera/track còn lại.

## 5. Tổng hợp đóng góp và phần nâng cao (nếu có)

- Chi tiết đóng góp cá nhân và Exit ticket nằm trong từng tệp `report/team/<MSSV>_<HoTen>.md`.
- Nếu có làm phần cộng điểm Xưởng tính năng CVAT: xem `ket-qua/cvat_features.md` và mã trong `ket-qua/tinh-nang/`.
