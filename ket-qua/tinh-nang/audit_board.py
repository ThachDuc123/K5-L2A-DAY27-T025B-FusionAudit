"""Bảng kiểm một trang: đèn tín hiệu camera + bác sĩ xe đỗ/xe chạy + đề xuất sửa nhãn có kiểm lại.

Chạy từ gốc repo:
  python ket-qua/tinh-nang/audit_board.py --seq data/sequence_01 --thresholds ket-qua/thresholds.yaml \
      --out ket-qua/tinh-nang/board_01.html --summary ket-qua/tinh-nang/board_summary.csv

Đề xuất sửa (khóa kích thước, chống lật yaw, đổi lại ID, xóa box ma) được áp vào một bản sao nhãn trong bộ nhớ,
rồi chạy lại đúng các luật của fusion_checks_l2.py để đếm cờ trước/sau. Không ghi đè dữ liệu gốc.
"""
import argparse
import copy
import csv
import html
import math
import sys
from pathlib import Path

import numpy as np
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import fusion_checks_l2 as F  # noqa: E402

LABEL_RULES = ("size_plausible", "size_drift", "implied_speed", "no_support")


def run_rules(ctx):
    return [f for name in ctx["th"]["rules_on"] for f in F.RULES[name](ctx)]


def with_labels(ctx, labels):
    """Same derived fields as F.load_context, rebuilt from edited labels."""
    new = {**ctx, "labels": labels, "tracks": {}, "speeds": {}}
    for frame in labels:
        for obj in frame["objects"]:
            new["tracks"].setdefault(obj["track_id"], []).append({**obj, "frame": frame["frame"], "t": frame["timestamp"]})
    for tid, rows in new["tracks"].items():
        steps = [math.hypot(b["x"] - a["x"], b["y"] - a["y"]) / max(b["t"] - a["t"], 1e-6)
                 for a, b in zip(rows, rows[1:]) if b["frame"] == a["frame"] + 1]
        new["speeds"][tid] = float(np.median(steps)) if steps else 0.0
    new["residuals"] = F.residuals(new)
    return new


def wrap(a):
    return (a + math.pi) % (2 * math.pi) - math.pi


def suggest_fixes(ctx):
    """Return (fixes, edited_labels). Each fix: dict(kind, track, frames, text)."""
    th, labels, fixes = ctx["th"], copy.deepcopy(ctx["labels"]), []
    by_frame = {f["frame"]: f for f in labels}
    tracks = ctx["tracks"]

    # 1. Đổi lại ID: hai track cùng "nhảy" ở frame k và đổi chỗ cho nhau.
    swapped = set()
    for tid_a, rows_a in tracks.items():
        for tid_b, rows_b in tracks.items():
            if tid_a >= tid_b or {tid_a, tid_b} & swapped:
                continue
            pa = {r["frame"]: r for r in rows_a}
            pb = {r["frame"]: r for r in rows_b}
            for k in sorted(set(pa) & set(pb)):
                if k - 1 not in pa or k - 1 not in pb:
                    continue
                d = lambda p, q: math.hypot(p["x"] - q["x"], p["y"] - q["y"])  # noqa: E731
                dt = max(pa[k]["t"] - pa[k - 1]["t"], 1e-6)
                jumped = d(pa[k], pa[k - 1]) / dt > th["v_max_car_ms"] and d(pb[k], pb[k - 1]) / dt > th["v_max_car_ms"]
                if jumped and d(pa[k], pb[k - 1]) < 2.0 and d(pb[k], pa[k - 1]) < 2.0:
                    for f in by_frame.values():
                        if f["frame"] >= k:
                            for o in f["objects"]:
                                if o["track_id"] in (tid_a, tid_b):
                                    o["track_id"] = tid_b if o["track_id"] == tid_a else tid_a
                    swapped |= {tid_a, tid_b}
                    fixes.append({"kind": "đổi lại ID", "track": f"{tid_a}↔{tid_b}",
                                  "frames": f"{k}–{max(by_frame)}",
                                  "text": f"hai track đổi chỗ ở frame {k}; đổi lại ID từ frame {k}"})
                    break
    ctx2 = with_labels(ctx, labels)

    # 2. Khóa kích thước theo 3 frame đầu và 3. chống lật yaw theo hướng chiếm đa số.
    for tid, rows in ctx2["tracks"].items():
        ref = {k: float(np.median([r[k] for r in rows[:3]])) for k in ("l", "w", "h")}
        bad = [r["frame"] for r in rows if max(abs(r[k] - ref[k]) / ref[k] for k in ref) > 2 * th["size_cv"]]
        if bad:
            for f in bad:
                for o in by_frame[f]["objects"]:
                    if o["track_id"] == tid:
                        o.update(ref)
            fixes.append({"kind": "khóa kích thước", "track": tid, "frames": f"{bad[0]}–{bad[-1]}",
                          "text": f"đưa về l={ref['l']:.2f} w={ref['w']:.2f} h={ref['h']:.2f} ({len(bad)} frame)"})
        yaws = [r["yaw"] for r in rows]
        mode = max(yaws, key=lambda y: sum(abs(wrap(z - y)) < math.radians(20) for z in yaws))
        flipped = [r["frame"] for r in rows if abs(wrap(r["yaw"] - mode)) > math.radians(th["yaw_jump_deg"])]
        if flipped and ctx2["speeds"][tid] < th["moving_speed_ms"]:  # xe đỗ không quay đầu
            for f in flipped:
                for o in by_frame[f]["objects"]:
                    if o["track_id"] == tid:
                        o["yaw"] = wrap(o["yaw"] + math.pi)
            fixes.append({"kind": "chống lật yaw", "track": tid, "frames": f"{flipped[0]}–{flipped[-1]}",
                          "text": f"cộng 180° cho {len(flipped)} frame (xe đỗ, {ctx2['speeds'][tid]:.1f} m/s)"})

    # 4. Box ma: dùng đúng luật no_support (đã bỏ điểm mặt đường).
    for fl in F.no_support(ctx2):
        tid, start, end = fl["track_id"], fl["frame_from"], fl["frame_to"]
        for f in range(start, end + 1):
            by_frame[f]["objects"] = [o for o in by_frame[f]["objects"] if o["track_id"] != tid]
        fixes.append({"kind": "xóa box ma", "track": tid, "frames": f"{start}–{end}",
                      "text": f"< {th['min_points']} điểm LiDAR trên mặt đường trong {end - start + 1} frame"})

    # Kích thước ngoài khoảng cả track: không tự sửa được, cần người xem.
    for tid, rows in ctx2["tracks"].items():
        out = [r for r in rows if any(not lo <= r[k] <= hi for k, (lo, hi) in th["car_size_range"].items())]
        if len(out) == len(rows):
            fixes.append({"kind": "cần người xem", "track": tid, "frames": f"{rows[0]['frame']}–{rows[-1]['frame']}",
                          "text": f"l={rows[0]['l']:.2f} m ngoài khoảng xe con cả track; không có frame đúng để làm mẫu"})
    return fixes, labels


def camera_grid(ctx):
    """Per cam × frame: median residual (deg) and moving − parked gap (px); plus a diagnosis per cam."""
    th, n = ctx["th"], len(ctx["labels"])
    grid = {}
    for cam, K in sorted(ctx["calib"]["intrinsic"].items()):
        deg, gap = [], []
        for f in range(n):
            rows = [r for r in ctx["residuals"] if r["cam"] == cam and r["frame"] == f]
            px = [r["px"] for r in rows]
            mv = [r["px"] for r in rows if r["moving"]]
            st = [r["px"] for r in rows if not r["moving"]]
            deg.append(math.degrees(math.atan(np.median(px) / K[0][0])) if px else None)
            gap.append(float(np.median(mv) - np.median(st)) if mv and st else None)
        red_c = [f for f, d in enumerate(deg) if d is not None and d > th["calib_deg"]]
        red_s = [f for f, g in enumerate(gap) if g is not None and g > th["moving_px"]]
        c_runs = F.runs(red_c, th["calib_min_frames"])
        s_runs = F.runs(red_s, th["calib_min_frames"])
        if c_runs:
            a, b = c_runs[0]
            dx = f"calibration từ frame {a} (xe đỗ cũng lệch, {np.median(deg[a:b + 1]):.2f}°)"
        elif s_runs:
            a, b = s_runs[0]
            dx = f"đồng bộ frame {a}–{b} (chỉ xe chạy lệch, gap {np.median(gap[a:b + 1]):.1f} px)"
        else:
            dx = "ổn"
        grid[cam] = {"deg": deg, "gap": gap, "dx": dx, "cells": sorted(set(red_c) | set(red_s))}
    return grid


def colour(v, lim):
    if v is None:
        return "#ddd"
    return "#2e9d4b" if v < 0.5 * lim else "#e0b100" if v <= lim else "#d1342f"


def render(seq, th, grid, fixes, before, after):
    n = len(next(iter(grid.values()))["deg"])
    head = "".join(f"<th>{f}</th>" for f in range(n))
    rows = []
    for cam, g in grid.items():
        rows.append(f"<tr><th>{cam} · lệch °</th>" + "".join(
            f"<td style='background:{colour(d, th['calib_deg'])}' title='{'' if d is None else f'{d:.2f}°'}'></td>" for d in g["deg"]) + "</tr>")
        rows.append(f"<tr><th>{cam} · chạy−đỗ px</th>" + "".join(
            f"<td style='background:{colour(v, th['moving_px'])}' title='{'' if v is None else f'{v:.1f} px'}'></td>" for v in g["gap"]) + "</tr>")
    dx = "".join(f"<li><b>{c}</b>: {html.escape(g['dx'])}</li>" for c, g in grid.items())
    fx = "".join(f"<tr><td>{html.escape(x['kind'])}</td><td>{x['track']}</td><td>{x['frames']}</td><td>{html.escape(x['text'])}</td></tr>"
                 for x in fixes) or "<tr><td colspan=4>không có đề xuất</td></tr>"
    return f"""<!DOCTYPE html><html lang="vi"><meta charset="utf-8"><title>Bảng kiểm {seq}</title>
<style>body{{font:14px system-ui,sans-serif;margin:24px;color:#222}}h1{{font-size:30px;margin:0 0 12px}}h2{{font-size:19px;margin:24px 0 6px}}table{{border-collapse:collapse;margin:8px 0 20px}}
td,th{{border:1px solid #fff;padding:2px 6px;text-align:left}}.g td{{width:18px;height:18px;padding:0}}.f td,.f th{{border:1px solid #ccc}}</style>
<h1>Bảng kiểm · {seq}</h1>
<h2>Đèn tín hiệu camera</h2><p>Xanh &lt; ½ ngưỡng, vàng ≤ ngưỡng, đỏ &gt; ngưỡng (calib {th['calib_deg']}°, chạy−đỗ {th['moving_px']} px). Rê chuột để xem số.</p>
<table class="g"><tr><th></th>{head}</tr>{''.join(rows)}</table>
<h2>Bác sĩ xe đỗ / xe chạy</h2><ul>{dx}</ul>
<h2>Đề xuất sửa nhãn</h2><table class="f"><tr><th>Loại</th><th>Track</th><th>Frame</th><th>Chi tiết</th></tr>{fx}</table>
<p><b>Cờ nhãn trước / sau khi áp đề xuất:</b> {before} → {after} (chạy lại đúng luật của <code>fusion_checks_l2.py</code>).</p></html>"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seq", required=True)
    ap.add_argument("--thresholds", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--summary")
    args = ap.parse_args()
    if Path(args.seq).name == "sequence_05":
        raise SystemExit("hold-out: không chạy tính năng trên sequence_05")
    th = {**F.DEFAULTS, **(yaml.safe_load(Path(args.thresholds).read_text(encoding="utf-8")) or {})}
    ctx = F.load_context(args.seq, th)
    grid = camera_grid(ctx)
    fixes, labels = suggest_fixes(ctx)
    count = lambda fl: sum(f["rule"] in LABEL_RULES or f["rule"] == "yaw_flip" for f in fl)  # noqa: E731
    before, after = count(run_rules(ctx)), count(run_rules(with_labels(ctx, labels)))
    Path(args.out).write_text(render(ctx["seq"], th, grid, fixes, before, after), encoding="utf-8")
    cells = sum(len(g["cells"]) for g in grid.values())
    total = sum(len(g["deg"]) for g in grid.values())
    print(f"{ctx['seq']}: ô đỏ {cells}/{total} camera×frame; đề xuất {len(fixes)}; cờ nhãn {before} -> {after}; -> {args.out}")
    if args.summary:
        new = not Path(args.summary).exists()
        with open(args.summary, "a", newline="", encoding="utf-8") as h:
            w = csv.writer(h)
            if new:
                w.writerow(["seq", "red_cells", "cam_frames", "fixes", "label_flags_before", "label_flags_after"])
            w.writerow([ctx["seq"], cells, total, len(fixes), before, after])


if __name__ == "__main__":
    main()
