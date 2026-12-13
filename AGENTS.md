# AGENTS.md — 给 Codex 的工作说明

本仓库是《AI 设计方法手册》：14 章公开方法笔记 + 一个静态站点。你是接手维护的编码代理，按下面的约定工作，不要重新发明结构。

## 1. 目标与非目标

**目标**：让读者能照着章节做出可验收的 AI 交付物；让站点在 GitHub Pages 与本地文件系统都能打开。

**非目标**：不做后端、不接数据库、不加登录、不引入前端框架。这个仓库刻意保持零构建依赖。

## 2. 不变量（不要改）

- 章节编号 <code>01</code>–<code>14</code> 稳定；新增章节用 <code>15</code> 起，不重排旧编号。
- <code>data/fieldbook.json</code> 的字段名与层级固定：<code>meta</code> 与 <code>chapters[]</code>，章节键为 <code>id, slug, group, title, sub, essence, body</code>。
- <code>group</code> 只能是 <code>方法</code>、<code>评测</code>、<code>交付</code>、<code>执行</code> 四者之一。
- 站点文件：<code>index.html</code>、<code>assets/style.css</code>、<code>assets/app.js</code>、<code>assets/data.js</code>。<code>app.js</code> 是通用渲染器，不要为单个仓库写特例。
- 公开边界：不得写入真实姓名、学校、联系方式、财务数字、私人文本。

## 3. 数据契约

~~~json
{
  "meta": {"title": "...", "version": "1.0", "updated": "2026-12-01", "license": "CC BY 4.0"},
  "chapters": [
    {"id": "01", "slug": "spec", "group": "方法", "title": "规格",
     "sub": "在写提示词之前，先写一页规格", "essence": "...", "body": "Markdown 正文"}
  ]
}
~~~

<code>body</code> 支持 Markdown 子集：二级与三级标题、无序与有序列表、引用、表格、三波浪线代码块、粗体。不要用 HTML 标签。

## 4. 命令

~~~bash
python scripts/validate.py     # 结构、唯一性、禁词、文档存在性；失败退出码 1
python scripts/build_data.py   # 由 JSON 重新生成 assets/data.js
python -m http.server 8000     # 本地预览
~~~

无需安装任何依赖。Python ≥ 3.9。

## 5. 风格

- 中文正文用中文标点；数字与英文两侧留半角空格。
- 标题用衬线，正文用无衬线（见 <code>assets/style.css</code> 的衬线变量）。
- 一段不超过 4 行；每章先给结论，再给做法。
- 不用"赋能、闭环、抓手、生态位"这类词；不写无法证伪的句子。

## 6. 禁止

- 不得编造来源、日期、金额；不确定就写"待核"。
- 不得改 <code>assets/app.js</code> 的公共行为（分页、搜索、深链）而不改另外两个同系列仓库。
- 不得引入 npm 依赖、CDN 字体、外链统计脚本。
- 不得把私有数据（个人、学校、财务）写进任何文件。

## 7. 修改流程

1. 改 <code>data/fieldbook.json</code>（正典）与对应 <code>docs/NN-slug.md</code>。
2. 跑 <code>python scripts/validate.py</code>。
3. 跑 <code>python scripts/build_data.py</code> 重新生成站点数据。
4. 本地起服务，确认新增章节可搜到、可深链（例如 <code>#r-15</code>）。
5. 提交信息用 <code>docs: 新增 15 xxx</code> 这类前缀。

## 8. 完成定义

- 校验通过、页面可打开、新章节出现在站点与 <code>docs/00-index.md</code>；
- <code>README.md</code> 的目录同步；
- 没有引入新依赖。
