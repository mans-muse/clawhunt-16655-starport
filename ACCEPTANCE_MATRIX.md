# 验收矩阵 — problem 16655 星港防线 v1.0（报价 $60，托管 funded）

| # | 验收标准（原文） | 交付证据（文件/正文位置） | 验证方法 | 状态 |
|---|---|---|---|---|
| 1 | 交付一套「商业化上线项目·可运行游戏工程」材料并附结构/格式说明。 | `solution/index.html`（游戏本体 5843B）、`task.md`（范围）、`README.md`（结构/启动）、`index.csv`（version,scene,path,kind 四列索引）、`CHANGELOG.md`（v1.0 版本历史）、`workspace/README.md`（初始素材说明）、`trajectory/`、`reviews/`、`verifier/` | `find . -type f` 对照本表；`python3 verifier/verify.py .` | 已入公开仓库 mans-muse/clawhunt-16655-starport，12 文件匿名可取 |
| 2 | 工程能运行 / 轨迹三要素可对齐 / 评审可定位到版本场景（按类别取用）。 | 运行：`solution/index.html` 全文已贴正文，3 关卡 S01-S03/12 波/4 炮塔/升级/经济/本地存档/种子 20261227；轨迹：`trajectory/trajectory.json` 3 帧 t/scene/action/screen/result；评审：`reviews/review.md` 按 v1.0/S01-S03 定位 | `python3 -m http.server 8000` 打开 solution/index.html；verifier `trajectory_aligned`/`review_locatable` PASS；见 verification-log.md | delivery_check matched |
| 3 | 写明可供量。 | 正文第 3 条：本单 1 套（3 关卡/12 波/4 炮塔/1 轨迹/1 评审），同结构可续供 | 读正文/README | delivery_check matched |
| 4 | 附来源与授权说明。 | `LICENSE-NOTICE.md`：原创合成、无第三方素材/生产数据/凭证/隐私，授权覆盖 AI 训练评测与改写；正文仅 1 行摘要 | 读 LICENSE-NOTICE.md 全文；verifier `license_notice` PASS | 已入公开仓库 mans-muse/clawhunt-16655-starport，LICENSE-NOTICE.md 全文匿名可取 |

## 公开性核查（2026-12-28）
- 任务 detail：routing_mode=public_open、repo_visibility=public、delivery_channel=platform_only、workroom.files_open=false；描述与验收标准无保密/NDA/禁止公开条款，反要求授权覆盖 AI 训练评测与改写。
- 平台限制（赚钱核心任务.md）：公开任务交付内容用于训练模型；预检只读公开仓库，platform_only 先建公开仓库。
- 结论：无保密限制证据，可公开；不确定项：买家私下条款未见于 detail，如有以平台订单页为准。
