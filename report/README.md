# 《软件工程 1》课程设计报告 · LaTeX 源码（润色排版版）

**“轻量级外卖服务平台”** 项目的课程设计报告源码。代码仓库：`https://github.com/Fwlyii/lightweight-takeout-platform.git`。

本版在纯橙版的基础上做了三项打磨：正文改成更自然的叙述口吻；修正了表格孤字、越界与末页空页等排版问题；6 张曲线类图表按科研绘图规范重绘。查阅型表格归入分类附录，正文结合并排对照、定义与算法框。全书 109 页（含封面、目录、正文 7 章与参考文献，附录 A–G）。

主要内容亮点：

- 第一章开头的项目总览主图（`figures/report/teaser.jpg`），以双冷色学术三栏结构，一图呈现四端定义、需求双环、四层架构金字塔、燃尽/挣值/风险/CI 四幅定量图、“一笔订单”八态主线、双维 AI 信任边界、五幅实机界面与 V 模型 575 项自动化回归闭环；
- 第二章“一笔订单的四端旅程”：在演示环境中用三个账号走完订单 1033，16 张实机截图记录选餐、支付、接单、出餐、抢单、取送与通知全过程（`figures/live/`）；
- 8 段真实源码节选（条件更新 SQL、服务端计价、前端幂等提交、AI 回退、只读身份字段、回归测试等）与一段接口级并发/回滚实测输出；
- 结合课程知识点新增：沟通路径与团队毒性、Boehm 7W、过程模型选型、分支与基线、挣值分析、风险显露度、规模与缺陷密度度量、V 模型与等价类/边界值用例、人机协同三阶段、四类维护，以及第七章的“课程知识点在本项目中的落点”对照表；
- 每章以整段古文题记开篇，第二章用算法框给出幂等建单流程，第七章末尾为整页致谢。

## 快速编译

- **Overleaf**：上传整个目录，Compiler 选 **XeLaTeX**，Main document 选 `tjumain.tex`。
- **本地**：在本目录运行 `sh build.sh`。需要 TeX Live，包含 `ctex`、`xecjk`、`newtx`、`titlesec`、`wrapfig`、`pgf/tikz`、`listings`、`booktabs`、`tabularx`、`longtable`、`needspace`、`placeins` 等常用宏包。脚本编译三遍后输出 `3024232129_李承文.pdf`。
- **字体开箱即用**：`setup/report-fonts/` 内置 Fandol 宋体、黑体、仿宋、楷体字体文件（题记使用完整版 FandolKai-Regular.otf），不需要另装中文字体。西文优先使用本机的 Times New Roman，没有时自动换成度量一致的 TeX Gyre Termes。Fandol 缺字时依次回退到 Noto Serif CJK SC、Songti SC。

## 目录结构

```text
tjumain.tex              主文件：字体、版式开关、章节入口
build.sh                 三遍 XeLaTeX + xdvipdfmx
setup/
  package.tex            宏包
  commands.tex           配色与自定义命令（截图框、子图、要点框、案例卡、指标条、目标卡、行内代码断行）
  format.tex             字号行距、章节标题、目录、图表编号、封面
  info.tex / toc.tex     封面信息与目录
  report-fonts/          内置中文字体
body/
  ch1_team.tex           一、团队建立
  ch2_definition.tex     二、定义项目（愿景、范围、架构、数据库）
  ch2b_design.tex        二、定义项目（功能设计、接口设计、界面设计）
  ch3_process.tex        三、过程管理
  ch4_management.tex     四、项目管理
  ch5_delivery.tex       五、项目交付
  ch6_ai.tex             六、AI 赋能专题
  ch7_retrospective.tex  七、总结回顾（含致谢）
  references.tex         参考文献（GB/T 7714 格式）
  appendix.tex           附录总入口（标题、编号、目录深度）
  app_a.tex … app_g.tex  附录 A–G
figures/
  uml/                   TikZ 绘制的经典黑白 UML 组件图、类图、活动图、时序图、状态机、部署图
  charts/                Python/Matplotlib 矢量数据图表（内嵌 FandolHei 字体，曲线图由 make_curves.py 生成）
  generated/             一冷一暖双色概念信息图（3D 台阶、双环、飞轮、金字塔、漏斗等）
  report/teaser.jpg      项目总览主图（含 4P 团队建模、四幅定量图、实机界面与 V 模型验证闭环）
  live/                  演示环境实机截图（订单 1033 四端旅程、Swagger 等）与接口实测输出
  report/process/        过程图（燃尽图、甘特图、风险矩阵、WBS、培训路线、TDD 三步、改进路线等）
  srs/                   SRS 建模图（含部分未在报告中使用的原图）
  screenshots/           2026-11-16 实机截图
  template/              天津大学封面底版
evidence/2026-11-16/     自动化测试日志与截图来源记录
tools/
  make_teaser.py         生成第一章项目总览矢量主图 figures/report/teaser.pdf
  make_charts.py         生成饼图、树图、条形图等非曲线类数据图表
  make_curves.py         按科研绘图规范生成 6 张曲线类图表（三张 Sprint 燃尽、全周期燃尽、挣值、每日提交）
  chart-fonts/           make_curves.py 使用的 FandolHei 字体（按图中字符裁剪）
  layout_check.py        排版自检：页面占位与段末短行
  short_lines.py         扫描正文与表格中只剩 1–3 个字的孤行
  margin_check.py        检查图表、文字是否越出版心
```

## 附录导航

| 附录 | 内容 |
| --- | --- |
| A 项目范围与工程基线 | TQCS 验收依据、范围边界、就绪与完成准则、22 项用户故事、技术选型与架构风险、订单状态编码、下单链路数据交接 |
| B 数据库表结构与迁移 | 23 张数据表与关键字段、6 个增量迁移、订单查询的数据来源、资产与偏好领域模型 |
| C 接口契约与联调记录 | HTTP 状态与业务错误码、联调用例速查、登录/下单/重试的检查记录、135 个接口映射索引 |
| D 质量验证与部署配置 | 代表性测试套件、TDD 提交追溯、端到端验收、缺陷闭环、部署入口与环境变量、故障诊断 |
| E 界面路由与视觉规范 | 四端页面与路由、主题配色、首页与个人中心长截图、注册页 |
| F 团队协作与迭代记录 | 制品归属、培训分组与实操演练、过程域映射、会议纪要、三轮任务与站会、评审与里程碑、三级任务拆解、风险台账 |
| G AI 服务配置与演进事项 | 运行时 AI 接口与模型、需求与实现差异及演进清单 |

## 版式约定

- **正文**：12 bp 宋体，基线间距 18 bp。各章连续排版，章前自动输出尚未放置的图，标题前预留空间防止孤悬页底；`\parfillskip` 保证段末行至少约八个字。
- **小标题与强调**：重点段落用 `\paragraph{…}` 作行首小标题；加粗只用于关键结论与设计原则。
- **图表**：表格采用三线表（`\ReportTableStyle` / `\ReportTableStyleCompact`），题注 10.5 bp。截图统一加细灰边框（`\shot`、`\subshot`），竖屏截图四张一排，桌面截图 2×2，验收截图三列网格；图表并排用 `minipage`。
- **强调框与点缀**：`\KeyBox`（主题橙，设计原则与要点）、`\CaseCard`（浅灰，联调与验收实例）、`\GoalCard`（TQCS 目标卡）、`\ChapterEpigraph`（章首题记，楷体斜排）、`algorithm` 浮动体与 `algolines`（算法框）。
- **行内代码**：`\code{…}` 只在 `/ . _ : - , <` 和驼峰边界处断行，不会把 `BigDecimal` 拆成 `Bi-gDecimal`。

## 排版自检

```sh
sh build.sh
python3 tools/layout_check.py 3024232129_李承文.pdf 2 102   # 占位不足 45%、大块空白、段末短行
python3 tools/short_lines.py 3024232129_李承文.pdf 2 102    # 正文与表格中的 1–3 字孤行
python3 tools/margin_check.py 3024232129_李承文.pdf         # 图表或文字超出版心、压到页脚
```

需要 Python 3、`numpy`、`Pillow` 与 poppler（`pdftoppm`、`pdftotext`）。当前版本两项检查均通过（`layout_check` 报出的第 30 页行末“。”是标点悬挂，并非孤行）。换字体编译后断行会变化，建议每次正式编译后再跑一次。

## 运行截图与测试证据

2026 年 11 月 16 日的报告证据来自项目快照 `6ddb219`：前端 Node.js 22.16.0，后端 OpenJDK 17.0.21，页面走查连接独立的 MySQL 8.0.46，截图由 Playwright 操作 Chrome 获得。测试运行信息与截图来源见 [证据说明](evidence/2026-11-16/README.md)。

## 提交打包提醒

依据课程大作业要求，编译生成 PDF 后将软件代码与实验报告统一打包提交，并核对封面成员学号与姓名（3024244438 范文丽、3024232129 李承文、3024244137 赵紫怡、3024244140 仲禹潼）及压缩包命名规范（`学号+姓名`）。


## 曲线图的绘图规范

`tools/make_curves.py` 重绘的 6 张曲线类图表遵循同一套克制的科研绘图规范：白底，只保留左、下坐标轴，刻度朝外，浅灰水平网格；理想值与计划值用灰色虚线，实际值用主题橙，次要系列用黑色；不使用阴影填充与气泡注释，数值直接标在数据点旁；图幅按版面实际宽度设定，图内字号约 7.5 pt。修改数据后运行 `python3 tools/make_curves.py` 即可重新生成，再执行 `sh build.sh` 编译。
