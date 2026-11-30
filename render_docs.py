# -*- coding: utf-8 -*-
"""渲染 HistoryProject 12 份 md 为统一风格 HTML 文档页（供截图）"""
import markdown
from pathlib import Path

SRC = Path("E:/AI/WorkBuddy/Trendee2/HistoryProject")
OUT = Path("E:/AI/WorkBuddy/Trendee2/AIPMO/showcase/docs_html")
OUT.mkdir(parents=True, exist_ok=True)

CSS = """<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<style>
:root{--ink:#1e293b;--sub:#64748b;--line:#e2e8f0;--accent:#1d4ed8;--bg:#f8fafc}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:"Microsoft YaHei","PingFang SC",sans-serif;background:var(--bg);color:var(--ink);font-size:15px;line-height:1.75;padding:48px 56px;max-width:1100px}
.doc-head{border-left:6px solid var(--accent);padding:6px 20px;margin-bottom:28px;background:#fff;border-radius:0 8px 8px 0;box-shadow:0 1px 4px rgba(15,23,42,.06)}
.doc-head h1{font-size:26px;color:var(--ink);margin-bottom:4px}
.doc-head .meta{font-size:12.5px;color:var(--sub)}
.doc-head .tag{display:inline-block;background:#eff6ff;color:var(--accent);font-size:11.5px;padding:1px 10px;border-radius:99px;margin-left:8px;border:1px solid #bfdbfe}
h2{font-size:20px;margin:30px 0 12px;padding-bottom:6px;border-bottom:2px solid var(--line)}
h3{font-size:16.5px;margin:20px 0 8px;color:#0f172a}
p{margin:8px 0}
table{border-collapse:collapse;width:100%;margin:14px 0;background:#fff;box-shadow:0 1px 3px rgba(15,23,42,.05)}
th{background:#1e3a8a;color:#fff;font-size:13px;padding:8px 12px;text-align:left;font-weight:600}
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
<div class="doc-head"><h1>__TITLE__<span class="tag">模拟演练 · Trendee GEO 智能体 v1.0 项目档案</span></h1><div class="meta">AI PMO 方法论演练档案 · TRD-PM 系列 · 2026-05-06 ~ 2026-10-30</div></div>
__BODY__
<div class="foot">本档案为模拟演练材料，用于方法论演示，不代表真实雇主交付物</div>
</body></html>"""

files = sorted(SRC.glob("*.md"))
# ASCII 输出文件名映射（GitHub Pages 部署安全）
ASCII_NAMES = {
    "README": "doc_00_readme",
    "01_项目章程": "doc_01_charter",
    "02_Agent任务定义与需求规格": "doc_02_agent_spec",
    "03_RAG知识库与数据治理规范": "doc_03_rag_governance",
    "04_Prompt与行为契约版本台账": "doc_04_prompt_ledger",
    "05_评测体系与评测报告": "doc_05_evaluation",
    "06_风险登记册与AI合规清单": "doc_06_risk_compliance",
    "07_成本模型与单位经济": "doc_07_cost_model",
    "08_灰度发布与线上监控SOP": "doc_08_ga_sop",
    "09_周报与变更记录合集": "doc_09_weekly_cr",
    "10_验收与结项报告": "doc_10_acceptance",
    "11_项目复盘报告": "doc_11_retrospective",
}
for f in files:
    text = f.read_text(encoding="utf-8")
    title = text.split("\n", 1)[0].lstrip("# ").strip()
    # 去掉首行标题（已在文档头展示），并跳过紧随的空行/元信息块前的空行
    body_text = "\n".join(text.split("\n")[1:]).lstrip()
    body = markdown.markdown(body_text, extensions=["tables", "fenced_code"])
    html = CSS.replace("__TITLE__", title).replace("__BODY__", body)
    out_name = ASCII_NAMES.get(f.stem, f.stem)
    out = OUT / (out_name + ".html")
    out.write_text(html, encoding="utf-8")
    print("OK", out.name)
print("total", len(files))
