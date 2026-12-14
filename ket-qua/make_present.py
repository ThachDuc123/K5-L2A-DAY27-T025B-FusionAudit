"""Tạo ket-qua/present.pdf (5 slide chữ + bảng). Chạy: python ket-qua/make_present.py"""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

plt.rcParams["font.family"] = "DejaVu Sans"  # có đủ dấu tiếng Việt

SLIDES = [
    ("1 · Ngưỡng và lý do (nhánh A, 41 track, 240 camera×frame)", [
        ["Ngưỡng", "Giá trị", "Căn cứ"],
        ["calib_deg", "0,5°", "camera khỏe ≤ 0,25°; lỗi 1,03–1,16°"],
        ["moving_px", "6 px", "gap khỏe ≤ 4,5 px; lỗi 6,3–13,8 px"],
        ["size_cv", "0,05", "38/41 track = 0; lỗi 0,11"],
        ["yaw_jump_deg", "120°", "40/41 track = 0°; lỗi 180°"],
        ["v_max_car_ms", "30 m/s (đổi từ 50)", "track khỏe ≤ 14,1 m/s; lỗi 84 m/s"],
        ["no_support_frames", "3", "chỉ track 90 có 8 frame < 10 điểm"],
    ]),
    ("2 · Một cờ đúng, một cờ sai", [
        ["Cờ", "Số liệu", "Kết luận"],
        ["seq01 cam03 calib_step fr 8–19", "1,10° (≈ 19 px)", "đúng: xe đỗ và xe chạy cùng lệch ~35 px"],
        ["seq03 track 4 + 6 implied_speed", "84 m/s, 2 cờ", "đúng nhưng 1 lỗi sinh 2 cờ: cờ thừa"],
        ["Precision", "đúng/đã xem", "8/8, mẫu nhỏ; 0 cờ sai"],
    ]),
    ("3 · Calibration hay đồng bộ?", [
        ["Camera", "Xe đỗ", "Xe chạy", "Kết luận"],
        ["seq01 cam03 fr 8–19", "18,7 px", "20,5 px", "lệch như nhau: calibration (SNS)"],
        ["seq03 cam05 fr 0–9", "1,9 px", "12,5 px", "chỉ xe chạy lệch: đồng bộ (SNS/PRC)"],
        ["camera khỏe (10)", "1,6–3,1 px", "1,7–3,1 px", "gap ≤ 1,5 px"],
    ]),
    ("4 · Sequence 05: 3 cờ, đúng 3/3, chạy một lần sau lock-d27", [
        ["Cờ", "Số liệu", "Kết luận"],
        ["cam01 calib_step fr 12–19", "0,75°; đỗ 13 px, chạy 12 px", "calibration (SNS) → Hold"],
        ["track 3 + 8 implied_speed fr 14–15", "95 và 91 m/s", "đổi ID từ fr 15 (LBL) → Rework"],
        ["cam03, cam05, track còn lại", "gap ≤ 3 px; l 4,25–4,80 m", "không lỗi lọt → Release"],
    ]),
    ("5 · Quyết định và điều kiện", [
        ["Đơn vị", "Quyết định", "Điều kiện"],
        ["seq01 cam03 fr 8–19", "Hold SNS", "hiệu chỉnh lại, < 0,5°"],
        ["seq03 cam05 fr 0–9", "Hold SNS", "bù timestamp, gap < 6 px"],
        ["seq01 tr3, seq03 tr2/4/6, seq04 tr5", "Rework LBL", "sửa size / yaw / ID"],
        ["seq04 track 90 fr 4–11", "Rework MDL", "xóa box ma"],
        ["seq05 cam01 fr 12–19", "Hold SNS", "hiệu chỉnh lại, < 0,5°"],
        ["seq05 track 3/8 từ fr 15", "Rework LBL", "đổi lại ID"],
        ["seq02 + phần còn lại", "Release", "0 cờ"],
    ]),
    ("6 · Điểm cộng: bảng kiểm một trang (audit_board.py)", [
        ["Thước đo (seq01–04)", "Trước", "Sau"],
        ["Ô camera×frame cần nhìn", "240", "22 (ô đỏ)"],
        ["Cờ nhãn còn lại sau đề xuất sửa", "6", "1 (seq04 tr5 cần người)"],
        ["Chẩn đoán calib / đồng bộ", "mở ảnh xe đỗ + xe chạy", "tự động: cam03 calib, cam05 đồng bộ"],
        ["Giới hạn", "", "đổi ID chỉ bắt cặp ≤ 2 m; size lỗi từ frame 0"],
    ]),
]

out = Path(__file__).with_name("present.pdf")
with PdfPages(out) as pdf:
    for title, rows in SLIDES:
        fig = plt.figure(figsize=(13.33, 7.5))
        fig.text(0.05, 0.9, title, fontsize=26, weight="bold")
        ax = fig.add_axes([0.05, 0.08, 0.9, 0.72])
        ax.axis("off")
        table = ax.table(cellText=rows[1:], colLabels=rows[0], loc="upper center", cellLoc="left")
        table.auto_set_font_size(False)
        table.set_fontsize(15)
        table.auto_set_column_width(list(range(len(rows[0]))))
        table.scale(1, 2.6)
        for (r, _), cell in table.get_celld().items():
            if r == 0:
                cell.set_text_props(weight="bold")
        pdf.savefig(fig)
        plt.close(fig)
print("->", out, len(SLIDES), "slide")
