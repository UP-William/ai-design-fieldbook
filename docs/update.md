# 更新与发布

## 每周更新（约 20 分钟）

1. 打开页面，切到对应模式，把过期的活动/岗位标出来。
2. 编辑 <code>data/guide.json</code>：
   - 新活动加进 <code>ai</code>，写清截止日、门槛、动作。
   - 资助路径加进 <code>study</code>，先核提名资格与首笔到账时间。
   - 岗位加进 <code>jobs</code>，按证据等级写 <code>evidence</code>。
3. 重建并校验：

~~~bash
python scripts/build.py
python scripts/validate.py
~~~

4. 浏览器打开 <code>index.html</code>，切三个模式各点一遍，确认新条目能搜到、链接能开。
5. 提交：

~~~bash
git add -A
git commit -m "data: 更新 2026-12-20 周"
git push origin main
~~~

## 发布

源码仓库保持私有，公开页单独托管：

https://up-william.github.io/design-guide/

发布步骤：

1. 在私有仓库重建并校验：

~~~bash
python scripts/build.py
python scripts/validate.py
~~~

2. 在工作区运行 <code>_deploy/build_public.py</code>，生成带 description、图标、分享卡的发布副本。
3. 把 <code>_deploy/design-guide/index.html</code> 复制到发布库，提交推送，Pages 自动发布。
4. 打开公开地址，手机与桌面各看一遍。发布副本只改 <code>head</code>，正文与 <code>index.html</code> 逐字节一致。

## 打包（安装包）

~~~powershell
Compress-Archive -Path index.html,README.md,AGENTS.md,LICENSE,data,src,scripts,docs,.nojekyll -DestinationPath ..\ai-design-fieldbook.zip -Force
~~~

包内保留 <code>src/</code> 与 <code>scripts/</code>，解压后可继续更新。

## 记录口径

- 截止日期以官方页面为准，冲突时正文写两个日期与来源。
- 金额写原币 + 人民币估算，并注明汇率假设。
- "待核实"不等于"可报名"。
