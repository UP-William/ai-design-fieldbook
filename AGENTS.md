# AGENTS.md — 给编码代理的维护说明

本仓库是《设计行动指南》：一个自包含的单页站点，数据在 <code>data/guide.json</code>，页面由脚本生成。按下面的约定工作，不要重新发明结构。

## 1. 目标与非目标

**目标**：让读者在一个页面里完成三件事——挑一个本周能参加的活动、核对一条资助路径的预算、找到一批能投的岗位；每条都能点回官方页面。

**非目标**：不做后端、不接数据库、不加登录、不引入前端框架或 CDN。页面必须能离线双击打开。

## 2. 不变量

- <code>index.html</code> 是构建产物，不要手改；正典是 <code>data/guide.json</code> + <code>src/guide.template.html</code>。
- 三组数据的条数固定为 <code>ai: 59</code>、<code>study: 65</code>、<code>jobs: 200</code>；增删条目要同步改 <code>scripts/validate.py</code> 的期望值。
- 每条记录必须保留 <code>id</code> 与 <code>urls</code>（jobs 为 <code>links</code>）。编号删除后留空，不重排。
- 页面保持单文件自包含：不引外部 script、样式、字体、统计脚本。
- 隐私边界：不把姓名、学号、联系方式、账号密码、精确住址写进任何文件；仓库保持私有。

## 3. 数据契约

~~~json
{
  "ai":    [{"id": 1, "group": "赛事与组队", "title": "...", "status": "2026.12.15",
             "proof": "官网赛程", "info": "...", "action": "...", "urls": ["https://..."]}],
  "study": [{"id": 1, "group": "保留学籍", "status": "待核实", "country": "多国",
             "school": "...", "program": "...", "fund": "...", "budget": "...",
             "when": "...", "gate": "...", "fit": "...", "urls": ["https://..."]}],
  "jobs":  [{"id": 1, "company": "...", "position": "...", "city": "上海",
             "group": "设计／用研实习", "type": "I", "sector": "数字制造",
             "evidence": "官网职位索引", "info": "...", "advice": "...", "links": ["https://..."]}],
  "prompt": "页面底部提示词全文"
}
~~~

## 4. 命令

~~~bash
python scripts/build.py      # data/guide.json + 模板 → index.html
python scripts/validate.py   # 结构、条数、同步、自包含；失败退出码 1
python -m http.server 8000   # 本地预览
~~~

Python ≥ 3.9，无第三方依赖。

## 5. 新增一条记录

1. 在对应数组末尾追加，取下一个未用 <code>id</code>，保持升序。
2. 打开官方页面，记录日期、门槛、名额；页面冲突时在正文写明"页面 A 写 X，页面 B 写 Y"。
3. 不确定的写"待核实"，不要写成"可报名"。
4. 追加来源 URL，保留原始链接。
5. 跑 <code>build.py</code> 与 <code>validate.py</code>，确认新条目能在页面搜索到。

## 6. 风格

- 中文用中文标点；数字与英文两侧留半角空格。
- 每条先给结论，再给动作；一句话说清"谁、什么时候、要什么"。
- 不用"含金量高""性价比之王"这类无法核实的形容。

## 7. 禁止

- 不得编造日期、金额、名额；不确定写"待核实"。
- 不得把"待核实/线索"写成"可报名/在招"。
- 不得引入 npm 依赖、CDN 字体、外链统计。
- 不得把仓库改为公开，除非所有者明确要求。

## 8. 完成定义

- <code>python scripts/validate.py</code> 退出码 0；
- <code>index.html</code> 已重建且与 <code>data/guide.json</code> 同步；
- 新增条目在页面可搜索、可跳转；
- 没有引入新依赖，没有外链资源。
