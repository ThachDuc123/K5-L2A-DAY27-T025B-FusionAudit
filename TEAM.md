# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): T025.2
- Lớp / Level: K5 / L2A
- Nhánh thực hiện: A
- Repo nhóm: `K5-L2A-DAY27-T025.2-FusionAudit`

## Thành viên

Điền đầy đủ thành viên (4–5 người). Dùng cột `Bí danh` (`P1` … `P5`) khi ghi cột `reviewer` trong `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
|   1 | Thạch Trung Đức | 2A202603141 | 26ai.ductt3@vinuni.edu.vn | P1 | Trưởng guideline + Người chạy lệnh (`thresholds.yaml`, `labkit`, `fusion_checks_l2.py`, `flags_0N.csv`, hold-out seq05) |
|   2 | Lê Văn Trung Tính | 2A202603145 | 26ai.tinhlvt@vinuni.edu.vn | P2 | Trưởng nhật ký (CVAT, `audit_log.csv`, giữ quỹ 30 lượt, `check_report.md`) |
|   3 | Đinh Quang Thắng | 2A202603152 | 26ai.thangdq4@vinuni.edu.vn | P3 | Trưởng QC + Điều phối (`qc6.csv`, `decision.md`, 5 slide, báo cáo nhóm, giữ giờ) |

*(Nếu nhóm 5 người, thêm dòng `5` với bí danh `P5`, vai trò `Điều phối (giữ giờ, 5 slide)`.)*

Chia sequence 01–04 cho các máy: một sequence chỉ nằm trên một máy CVAT; ai mở ảnh của sequence nào thì sang máy đó. Trưởng nhật ký là người duy nhất ghi `audit_log.csv` để quỹ 30 lượt không bị đếm trùng.

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

- Xe đỗ track: 1 (xe đỏ, 0,58 m/s) trên cam01: cuboid, điểm LiDAR và ảnh trùng nhau; lệch trung vị 1,3 px
- Xe chạy track: 7 (xe tím, khoảng 12 m/s) trên cam01: ba nhân chứng đồng ý; lệch trung vị 1,1 px
- Nhân chứng đang bất đồng (nếu có): không có ở frame 0 (cả 3 camera ≤ 2 px). Xem bằng ảnh chiếu cuboid (`day27_geometry.project_box`, cùng phép chiếu CVAT ≥ 2.84) vì CVAT local tạm không chạy được

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

Ví dụ: `report/team/2A20260001_NguyenVanAn.md`.
