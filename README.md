# 设计行动指南

把一次试用变成下一次合作：AI 实践、留学资助、设计求职三份清单合成的一个单页指南。整站是一个自包含的 HTML 文件，下载后双击就能用，不依赖网络、构建工具或第三方服务。

- 在线：https://up-william.github.io/design-guide/
- 本地：直接打开 <code>index.html</code>
- 数据：59 条 AI 实践线索、65 条留学资助路径、200 条岗位与团队线索
- 更新日：2026-12-13

## 三个模式

页面顶部的三个按钮切换三套内容，主题色、指标和清单随之变化：

1. **AI 实践**（蓝）：赛事与组队、渠道与作者、90 天路线、预算、提示词。
2. **留学资助**（绿）：按保留学籍、短期访学、学位项目分组，含年净支出试算。
3. **设计求职**（橙）：按证据等级分组，含作品路线与投递清单。

页内还有打印样式，可以直接另存为 PDF。

## 文件结构

~~~text
index.html              生成的单页站点（自包含，勿手改）
src/guide.template.html 页面骨架，__DATA__ 为数据占位符
data/guide.json         全部内容数据（唯一正典）
scripts/build.py        注入数据，生成 index.html
scripts/validate.py     校验数据、模板与产物同步
docs/update.md          更新与发布说明
~~~

## 本地使用

1. 双击 <code>index.html</code>。
2. 若浏览器限制本地脚本，可在目录里跑 <code>python -m http.server 8000</code>，再访问 http://localhost:8000/。

## 修改内容

只改 <code>data/guide.json</code>，然后：

~~~bash
python scripts/build.py
python scripts/validate.py
~~~

改完提交，站点文件随仓库一起更新。<code>index.html</code> 是构建产物，手改会在下次构建时被覆盖。

## 数据口径

- 每条线索都带 <code>urls</code>（或 <code>links</code>），指向官方页面；"待核实""先核实"表示尚未拿到书面确认，不等于可报名。
- 留学部分按"年净支出"比较：全部自付学费 + 12 个月生活住宿 + 保险签证 + 交通 + 申请考试一次性支出 + 国内保留学籍净成本 - 确定可领现金资助；实物资助从费用端扣，不重复减现金。
- 求职部分按证据等级排序：申请入口可见 ＞ 官网职位索引/正文可读 ＞ 团队有据 ＞ 潜在需求待核。

## 边界

本仓库保存源数据、模板与脚本，保持私有。对外公开的只有发布页 <https://up-william.github.io/design-guide/>：它由构建产物单独托管，不含源数据、提交历史或本 README。

## 许可

个人使用，保留所有权利。见 <code>LICENSE</code>。
