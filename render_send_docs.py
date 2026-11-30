# -*- coding: utf-8 -*-
"""发送版：渲染脱品牌后的 12 份演练档案 → send/docs/ 并截图 → send/assets/shots/"""
import markdown
from pathlib import Path

SRC = Path("E:/AI/WorkBuddy/Trendee2/HistoryProject")
OUT = Path("E:/AI/WorkBuddy/Trendee2/AIPMO/showcase/send/docs")
OUT.mkdir(parents=True, exist_ok=True)

# 脱品牌映射（发送版专用；本地演练版不动）
DEBRAND = [
    ("万悉科技（Trendee）AI 项目管理经理", "AI 项目管理经理"),
    ("万悉科技（Trendee）", "目标岗位"),
    ("万悉", "目标企业"),
    ("Trendee GEO 智能体", "GEO 内容智能体"),
    ("Trendee 的 GEO（生成式引擎优化）平台", "某 GEO（生成式引擎优化）平台"),
    ("Trendee 的四条产品线", "该 GEO 平台的四条产品线"),
    ("Trendee", "该 GEO 平台"),
    # 真名脱敏（元信息表「编制」行）
    ("万金晶（项目负责人）", "项目负责人"),
    ("万金晶 + 产品负责人", "项目负责人 + 产品负责人"),
    # 面试备考措辞中性化（面试官视角不应看到备考痕迹）
    ("用于面试演练与方法论演示", "用于方法论演示"),
    ("（面试必被追问的点）", "（与传统项目最关键的差异）"),
    ("建议阅读顺序（面试前 15 分钟）", "建议阅读顺序（15 分钟快速导览）"),
    ("面试被问「你怎么管 AI 项目」→ 先讲", "「怎么管 AI 项目」的答案主线 → 先讲"),
    ("（这段是给下一个项目、也是给面试官看的）", "（这段是写给下一个项目团队的）"),
]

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
<div class="doc-head"><h1>__TITLE__<span class="tag">模拟演练 · 构造示例 · GEO 内容智能体 v1.0 项目档案</span></h1><div class="meta">方法论演练档案 · 数据为构造示例 · 2026-05-06 ~ 2026-10-30（演练周期）</div></div>
__BODY__
<div class="foot">本档案为方法论模拟演练，全部业务数字为构造示例，用于演示 AI 项目的档案体系与指标口径</div>
</body></html>"""

for f in sorted(SRC.glob("*.md")):
    text = f.read_text(encoding="utf-8")
    for old, new in DEBRAND:
        text = text.replace(old, new)
    title = text.split("\n", 1)[0].lstrip("# ").strip()
    body_text = "\n".join(text.split("\n")[1:]).lstrip()
    body = markdown.markdown(body_text, extensions=["tables", "fenced_code"])
    html = CSS.replace("__TITLE__", title).replace("__BODY__", body)
    out = OUT / (ASCII_NAMES.get(f.stem, f.stem) + ".html")
    out.write_text(html, encoding="utf-8")
    print("OK", out.name)

# 自检：输出目录内不得残留品牌词
import re
bad = []
for p in OUT.glob("*.html"):
    t = p.read_text(encoding="utf-8")
    for kw in ("Trendee", "万悉", "金晶", "面试", "万金晶"):
        if kw in t:
            bad.append(f"{p.name}: {kw}")
print("BRAND CHECK:", "FAIL " + "; ".join(bad) if bad else "PASS（0 残留）")
