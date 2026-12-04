# -*- coding: utf-8 -*-
"""发送版图片优化：PNG → WebP（q80），2x 大图降采样，加速 GitHub Pages 加载。"""
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parent

# (源 png 相对路径, 目标最大宽度)
TARGETS = [
    # 真实界面大图（2x 截图，页面显示宽约 700-1400px）
    ("assets/real_ui_dashboard.png", 1800),
    ("assets/real_ui_weekly.png", 1800),
    ("assets/real_ui_promptfoo.png", 1800),
    ("assets/pf_fail_detail.png", 1800),
    # 发送版 12 张档案缩略图
    *( (f"send/assets/shots/{p}", 1280) for p in sorted(x.name for x in (BASE/"send/assets/shots").glob("doc_*.png")) ),
    # 3 张真实报告缩略图
    *( (f"assets/shots/{p}", 1280) for p in sorted(x.name for x in (BASE/"assets/shots").glob("shot_real_*.png")) ),
]

total_before = total_after = 0
for rel, maxw in TARGETS:
    src = BASE / rel
    dst = src.with_suffix(".webp")
    im = Image.open(src)
    if im.mode in ("RGBA", "P", "LA"):
        im = im.convert("RGB")
    if im.width > maxw:
        h = round(im.height * maxw / im.width)
        im = im.resize((maxw, h), Image.LANCZOS)
    im.save(dst, "WEBP", quality=80, method=6)
    b, a = src.stat().st_size, dst.stat().st_size
    total_before += b; total_after += a
    print(f"{rel:48s} {b//1024:5d}KB -> {a//1024:4d}KB  ({im.width}x{im.height})")

print(f"\nTOTAL {total_before//1024}KB -> {total_after//1024}KB  ({total_after/total_before:.0%})")
