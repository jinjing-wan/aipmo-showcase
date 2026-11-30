# -*- coding: utf-8 -*-
"""渲染 beacon 真实系统测试报告为对外展示 HTML（含脱敏）"""
import markdown
import re
from pathlib import Path

SRC = Path("E:/job-hunt/pm-copilot/eval/beacon/reports")
OUT = Path("E:/AI/WorkBuddy/Trendee2/AIPMO/showcase/docs_html")
SHOTS = Path("E:/AI/WorkBuddy/Trendee2/AIPMO/showcase/assets/shots")
OUT.mkdir(parents=True, exist_ok=True)

# 只挑对外安全的报告；真名一律脱敏
REAL_REPORTS = [
    ("e8_2026-11-30.md", "real_e8_ui.html", "Beacon E8 · 界面一致性与可访问性评测"),
    ("e9_2026-11-30.md", "real_e9_gen.html", "Beacon E9 · 生成类界面评测"),
    ("e5_ablation_2026-11-30.md", "real_e5_rag.html", "Beacon E5 · RAG 消融与拒答评测"),
]
REDACT = {"金晶": "（本人）"}

CSS = """<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<style>
:root{--ink:#1e293b;--sub:#64748b;--line:#e2e8f0;--accent:#1d4ed8;--bg:#f8fafc}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:"Microsoft YaHei","PingFang SC",sans-serif;background:var(--bg);color:var(--ink);font-size:15px;line-height:1.75;padding:48px 56px;max-width:1100px}
.doc-head{border-left:6px solid #059669;padding:6px 20px;margin-bottom:28px;background:#fff;border-radius:0 8px 8px 0;box-shadow:0 1px 4px rgba(15,23,42,.06)}
.doc-head h1{font-size:24px;color:var(--ink);margin-bottom:4px}
.doc-head .meta{font-size:12.5px;color:var(--sub)}
.doc-head .tag{display:inline-block;background:#ecfdf5;color:#047857;font-size:11.5px;padding:1px 10px;border-radius:99px;margin-left:8px;border:1px solid #a7f3d0}
h2{font-size:20px;margin:30px 0 12px;padding-bottom:6px;border-bottom:2px solid var(--line)}
h3{font-size:16.5px;margin:20px 0 8px;color:#0f172a}
p{margin:8px 0}
table{border-collapse:collapse;width:100%;margin:14px 0;background:#fff;box-shadow:0 1px 3px rgba(15,23,42,.05)}
th{background:#065f46;color:#fff;font-size:13px;padding:8px 12px;text-align:left;font-weight:600}
td{border-bottom:1px solid var(--line);padding:7px 12px;font-size:13.5px}
tr:nth-child(even) td{background:#f1f5f9}
blockquote{background:#fffbeb;border-left:4px solid #f59e0b;padding:12px 18px;margin:14px 0;border-radius:0 8px 8px 0;font-size:14px}
blockquote strong{color:#92400e}
code{background:#eef2ff;padding:1px 6px;border-radius:4px;font-size:13px;color:#3730a3}
ol,ul{padding-left:26px;margin:8px 0}
li{margin:4px 0}
strong{color:#0f172a}
hr{border:none;border-top:1px dashed var(--line);margin:22px 0}
.foot{margin-top:36px;font-size:12px;color:var(--sub);text-align:center}
</style></head><body>
<div class="doc-head"><h1>__TITLE__<span class="tag">真实系统测试报告 · Beacon AI PM 助手</span></h1><div class="meta">自动化评测断言 · 生成于本地评测流水线 · 2026-11-30</div></div>
__BODY__
<div class="foot">真实系统测试证据 · 已脱敏（人名→（本人））· 与上方模拟演练档案分列，请勿混同</div>
</body></html>"""

for src_name, out_name, title in REAL_REPORTS:
    text = (SRC / src_name).read_text(encoding="utf-8")
    for k, v in REDACT.items():
        text = text.replace(k, v)
    # 去掉首行标题（已在文档头展示）
    body_text = "\n".join(text.split("\n")[1:]).lstrip()
    body = markdown.markdown(body_text, extensions=["tables", "fenced_code"])
    html = CSS.replace("__TITLE__", title).replace("__BODY__", body)
    (OUT / out_name).write_text(html, encoding="utf-8")
    print("OK", out_name)

print("done")
