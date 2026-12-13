# AI 设计方法手册

把 AI 产出的东西做成**可验收的交付物**：先写规格，用黄金集固定标准，用 read-back 锁住约束，把不能交给模型的决定留给人。

- 在线浏览：https://up-william.github.io/ai-design-fieldbook/
- 机器可读：<code>data/fieldbook.json</code>
- 给 Codex 的交接说明：<code>AGENTS.md</code>

## 适合谁

- 用 AI 做设计、研究、文档的人：想让产出从"看起来对"变成"可以逐条打勾"。
- 带项目的人：想把方法写成别人（或别的模型）能照着做的规格。
- 写 Agent 与评测的人：需要一套不依赖感觉的验收流程。

## 五步链

1. **规格**：六项必填，把"我想要"变成"可以验收"。
2. **黄金集**：20 条真实样本，固定什么叫好。
3. **read-back**：动手前复述约束，抓扩写、缩写、换目标。
4. **判断位**：绿/黄/红三色，标出必须人签的决定。
5. **验收**：一条命令跑完，退出码非 0 即失败。

延伸：失败例集 → 评测脚本 → 交接协议 → 90 天协议 → 作品路线。

## 目录

- [01 规格](docs/01-spec.md) — 在写提示词之前，先写一页规格
- [02 黄金集](docs/02-golden-set.md) — 先用 20 条样本把“好”固定下来
- [03 read-back](docs/03-read-back.md) — 动手之前，先让它复述一遍
- [04 判断位](docs/04-judgement-seats.md) — 哪些决定不能交给模型
- [05 失败例集](docs/05-failures.md) — 把踩过的坑变成可回归的样本
- [06 验收单](docs/06-acceptance.md) — 能一条命令跑完的，才算验收
- [07 评测脚本](docs/07-eval-script.md) — Playwright + 视觉检查 + 评分聚合
- [08 交接协议](docs/08-handoff.md) — 让下一个接手的人（或模型）第一天就能跑起来
- [09 90 天协议](docs/09-ninety-days.md) — 三段式：能跑、能写、能发
- [10 作品路线](docs/10-portfolio.md) — 三条线，各自的最小证据包
- [11 申请材料](docs/11-application.md) — 一页纸结构：问题、方法、证据、限制、下一步
- [12 预算模型](docs/12-budget.md) — 年净支出 = 全部自付 − 确定可领现金
- [13 来源与复核](docs/13-sources.md) — 四级证据，一个核验日
- [14 复盘](docs/14-review.md) — 每周 20 分钟，只改一件事

## 怎么用

**人读**：从 [01 规格](docs/01-spec.md) 开始，按顺序读到 [14 复盘](docs/14-review.md)。每章末尾都有可照做的动作。

**交给 Codex**：把 <code>AGENTS.md</code> 放在仓库根目录，Codex 会自动读取。它写清了数据契约、命令、风格与禁止项；新增章节时按"数据契约"一节改 <code>data/fieldbook.json</code>，再跑校验。

**只要模板**：直接看 [03 read-back](docs/03-read-back.md) 与 [08 交接协议](docs/08-handoff.md)，两页都是可复制的模板。

## 数据

<code>data/fieldbook.json</code> 是章节的正典来源，字段：

| 字段 | 含义 |
| --- | --- |
| id | 两位数编号，稳定不变 |
| slug | 文件名片段，小写连字符 |
| group | 方法 / 评测 / 交付 / 执行 |
| title | 章节名 |
| sub | 一句话副标题 |
| essence | 全章最重要的一句话 |
| body | Markdown 正文 |

## 边界

- 不含个人身份、学校、财务与私人文本。
- 示例数字仅演示口径，不构成申请、投资或雇佣建议。
- 方法不是规范：它记录的是"在我们这种规模下有效"，不是普适真理。

## 本地预览

~~~bash
python -m http.server 8000
# 打开 http://localhost:8000/
~~~

站点是静态单页，直接双击 <code>index.html</code> 也可以打开（数据在 <code>assets/data.js</code>，不依赖 fetch）。

## 许可

正文与数据：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；脚本：MIT。
