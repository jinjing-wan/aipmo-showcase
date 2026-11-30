# aipmo-showcase · AI PMO 方法论演练看板

> **案例属性：模拟演练** —— 本项目为按「AI 项目管理经理」岗位场景构造的方法论演练，档案数字可被追问与证伪，不代表真实雇主交付物，不作为在职经历声明。

**在线看板**：https://jinjing-wan.github.io/aipmo-showcase/

## 这是什么

一套 AI 智能体项目（Trendee GEO 智能体 v1.0）的完整 PMO 档案体系与数据看板：

- 12 份 Markdown 档案（立项章程 → Agent 需求规格 → RAG 治理 → Prompt 台账 → 评测报告 → 风险合规 → 成本模型 → 灰度监控 → 周报变更 → 验收 → 复盘）
- Chart.js 数据看板：六轮评测曲线、单篇成本拆解、R4 错误归因
- 档案墙：全部档案自动渲染 + 自动截图

## 这套站点本身是怎么搭出来的（工作流实证）

```
HistoryProject/*.md（档案源文件）
    │  Python + markdown 库统一排版渲染（render_docs.py）
    ▼
docs_html/*.html（12 份文档页）
    │  Chromium（Edge headless）无头浏览器自动逐份截图，零手工操作
    ▼
assets/shots/*.png（档案墙缩略图）
    │  Chart.js 看板 + GitHub Pages 自动部署（git push 即发布）
    ▼
index.html（单页看板）
```

## 目录

| 路径 | 内容 |
|---|---|
| `index.html` | 数据看板主页 |
| `docs_html/` | 12 份档案渲染后的可阅读页面 |
| `assets/shots/` | 自动生成的档案截图 |
| `archive_source/` | 12 份 Markdown 档案源文件 |
| `render_docs.py` | 渲染脚本 |
