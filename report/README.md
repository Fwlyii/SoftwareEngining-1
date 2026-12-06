# 《软件工程 1》课程设计报告 LaTeX 源码

本目录存放第十组项目 **“轻量级外卖服务平台”**（代码仓库：`https://github.com/Fwlyii/lightweight-takeout-platform.git`）的《软件工程 1》课程设计报告 LaTeX 源码与图表资源。

## 目录结构

```text
report/
  tjumain.tex                 # 报告主入口文件（111 页学术单/双色排版）
  tjumain.pdf                 # 最新编译版课程设计报告
  build.sh                    # 三遍 XeLaTeX 编译并输出 PDF
  evidence/                   # 测试日志、运行信息与截图来源记录
  tools/make_charts.py        # 12 幅天大蓝+暖赭双色矢量统计图生成脚本
  setup/                      # 封面、页眉页脚、宏包、纯黑标题与 Fandol 字体
  body/
    ch1_team.tex              # 第一章 团队建立（含 1.5 报告结构与 1.6 课程要求对照）
    ch2_definition.tex        # 第二章 定义项目（愿景、范围、架构与数据库）
    ch2b_design.tex           # 第二章 详细功能、接口契约与四端界面辅助
    ch3_process.tex           # 第三章 过程管理（Scrum × CMM3、立会与 TDD 闭环）
    ch4_management.tex        # 第四章 项目管理（WBS、PERT、EVM、风险与度量）
    ch5_delivery.tex          # 第五章 项目交付（制品清单、575 项测试与部署）
    ch6_ai.tex                # 第六章 AI 赋能专题（研发协同、多模态安全护栏与算法）
    ch7_retrospective.tex     # 第七章 总结回顾（量化贡献、成员体会、知识点与致谢）
    references.tex            # 参考文献（GB/T 7714 格式，12 条）
    appendix.tex              # 附录总入口
    app_a.tex ~ app_g.tex     # 附录 A–G 分类查阅明细
  figures/
    template/cover-background.pdf  # 天津大学矢量封面底版
    generated/                # 13 幅天大蓝+暖赭双色概念信息图（去图标化几何构型）
    charts/                   # 11 幅矢量统计 PDF（另含 report/git-daily.pdf）
    uml/                      # 标准黑白矢量 UML 图（组件图、类图、活动图、状态机、时序图）
    srs/                      # 系统建模与原型图
    report/                   # 过程协作与项目总览 Teaser 图
    cross/                    # 跨组交叉验收与边界测试截图（25 张）
    screenshots/              # 独立 MySQL 8.0.46 实机运行截图
```

## 本地编译

在仓库根目录运行以下命令。使用包含 ctex、Fandol 和常用宏包的 XeLaTeX 工具链，并在本机启用 Times New Roman、Songti SC 及其粗体。

```bash
sh report/build.sh
```

正文沿用《论文_关键词修订版》的 Fandol 宋体和 Times New Roman，正文 12 bp、基线间距 18 bp，中文加粗参数为 `AutoFakeBold=2.5`。空心三角列表沿用 Songti SC，图表题注为 10.5 bp、基线间距 12.6 bp。`tjumain.tex` 配置字族，`setup/format.tex` 配置字号和行距。脚本编译三遍后更新 `report/tjumain.pdf`。缺少原图时，编译会指出相应的文件路径。

## 附录导航

| 附录 | 查阅内容 |
| --- | --- |
| A | 工程基线、用户故事及状态映射 |
| B | 数据库表、关键字段与增量迁移 |
| C | 响应规范与接口索引 |
| D | 自动化测试索引、交叉验收、缺陷记录与部署配置 |
| E | 四端页面路由与主题规范 |
| F | 团队协作、Sprint 记录、工作分解与风险台账 |
| G | AI 研发复核、运行配置与后续演进 |

## 运行截图与测试证据

2026 年 11 月 16 日的报告证据来自项目快照 `6ddb219`。前端使用 Node.js 22.16.0，后端使用 OpenJDK 17.0.21，页面走查连接独立的 MySQL 8.0.46。截图由 Playwright 操作 Chrome 获得。测试运行信息和截图来源见 [证据说明](evidence/2026-11-16/README.md)。

| 文件名（位于 `figures/screenshots/`） | 对应章节 | 实际内容与验证范围 |
| --- | --- | --- |
| `ui-assets-preferences.png` | 第2章 | `demo_user` 的钱包、积分、优惠券和薄荷青主题页面，两张实际页面截图拼接。 |
| `ui-amap-picker.png` | 第2章 | 高德地图服务未配置时的选址提示及手填地址入口。 |
| `test-terminal-results.png` | 第5章 | 前端 235 项、后端 340 项测试的日志摘录。原始输出与统计见证据目录。 |
| `ui-ai-assistant.png` | 第6章 | 输入“鸡腿饭”和 30 元预算后，本地筛选从演示菜单返回的候选商品。 |
| `ui-ai-media-unconfigured.png` | 第6章 | 图片识菜服务未配置时，上传入口禁用且显示明确提示的实际状态。 |

本轮归档的运行验证覆盖本地菜单筛选、地图手填地址及图片和语音服务未配置时的页面反馈。地图检索、DeepSeek 对话与 DashScope 识别的成功路径需要在配置有效凭证后复测。高德选址由后端读取 `AMAP_WEB_KEY`、`AMAP_JS_KEY`、`AMAP_SECURITY_CODE`。

## 提交打包提醒

依据 `guide/软件工程大作业要求(1).docx` 要求，编译生成 PDF 后请将软件代码及实验报告文档统一打包压缩提交，注意核对封面所有成员学号与姓名（3024244438 范文丽、3024232129 李承文、3024244137 赵紫怡、3024244140 仲禹潼）及压缩包命名规范（`学号+姓名`）。
