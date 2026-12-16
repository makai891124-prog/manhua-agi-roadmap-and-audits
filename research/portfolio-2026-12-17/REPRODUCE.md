# 如何复算和审阅

本目录采用路线图仓库的 MIT 许可发布新写的评价、路线和复算脚本。第三方文献、模型与数据各自遵循原有条款。本次没有复制模型、外部论文、个人任务样本或访问凭证。

## 口径与快照

2026-12-17（中国标准时间）以 [GitHub 账号](https://github.com/makai891124-prog) owner 范围和[公开仓库接口](https://api.github.com/users/makai891124-prog/repos?per_page=100&type=owner)交叉核对 25 个公开仓库。对每项执行 `git ls-remote` 核对默认分支 main 的提交。路线图仓库使用本报告发布**前**的提交以避免循环引用。逐库源码与历史评审均指向固定版本。

- [projects.csv](projects.csv) 提供仓库名、主题、排期、五项评分、三种加权结果、星标、分叉标记、根许可识别、快照提交、来源链接、判断、证据、限制、场景和下一项实验。
- 星标按项目聚合，未排除账号自身或跨库重复者。GitHub 未识别根许可证用 `unidentified` 表示。版本、星标与价格均为这次的时间截面，使用当前 API 重新读取可能不同。
- 所有评分是面向本地自主系统目标的评审意见。复算可验证算术，不能独立证明判断客观。没有下载、留存、合同、付费客户、真实电费或审计财务报表，就不作现金流与市场估值。
- 证据分层为本轮新增复测与重算、两个历史审计周期的验证、各项目自身记录、外部论文或行业公开材料。单项报告援引的数学细节与实验数字，未特别标明本轮新增时，来自相应项目链接中的历史记录。方案、阈值建议及场景算例不代表已执行成果。

## 复算评分、T21 与费用

在本目录用 Python 3.10 以上运行，无第三方库。仓库完整检出时直接执行第一条命令。独立下载时用第二条明确传入[原始 T21 JSON](../../manhua_agi_roadmap/receipts/t21_live_3seed_report.json) 的路径。

```sh
python -B recheck.py
python -B recheck.py path/to/t21_live_3seed_report.json
```

[参考输出](results.txt) 由脚本生成。比较使用相同的任务 ID 与种子。`posthoc_table_only` 在表格族选 treatment，其余选 current_best。该选择是在看到结果后提出的，未估算识别题族的费用或策略之间的状态干扰。不能据此晋升技能。

给定每个任务所有尝试共计输入 I、输出 O，单价分别为每百万 token 的 a、b，则接口费用等于 (Ia + Ob) / 1,000,000。本地任务设备成本等于实测小时 × (整机平均千瓦 × 电价 + 设备分摊额 / 有效机时)。另加接管和复核小时 × 工时影子价格、存储、外部工具与维护开销。以所有提交任务的总开销除以合格数。人工等待和设备运行可以重叠，现金支出与机会成本分开报。价格来源及情景值见[路线报告](ROADMAP.md)。

## 功能分支本轮复测

从 [DAS-AGI 0bc084a](https://github.com/makai891124-prog/DAS-AGI/tree/0bc084a3991dbecc218a323fda279069fa7bf654) 的完整 Git 归档导出副本。在已配置 Python 3.10、相关依赖和 Lean 的 Windows 机器上，从导出项目根目录执行。

```powershell
$env:PYTHONUTF8 = '1'
$env:DAS_RUN_LIVE_T18 = '0'
$env:HF_HUB_OFFLINE = '1'
$env:TRANSFORMERS_OFFLINE = '1'
$env:OMP_NUM_THREADS = '2'
python -B -m unittest tests.test_unified_runtime tests.test_longitudinal_eval tests.test_bottleneck_experiment tests.test_skill_lifecycle tests.test_quarterly_challenge tests.test_mission_policy tests.test_mission_recovery tests.test_unseen_skill -v
```

本轮八个模块共 53 项，52 通过，1 项跳过。测试入口显式关闭实时 T18，本地服务当时未能连接。另做了一次不完整的导出试验，仅复制 `das_agi` 和 `tests`，观察到 6 项失败、2 项错误、2 项跳过，含缺失根命令的报错。该项只用于提醒依赖范围，不把缺件导出归因于完整版本。两次不是受控速度对照。没有修改原仓库、重训基础模型或实际执行 28 天研究。

## 如何核对开发路线

- [T18](../../manhua_agi_roadmap/receipts/T18.json)、[T19](../../manhua_agi_roadmap/receipts/T19.json)、[T20](../../manhua_agi_roadmap/receipts/T20.json)、[T21](../../manhua_agi_roadmap/receipts/T21.json)、[T22](../../manhua_agi_roadmap/receipts/T22.json) 是历史任务状态，后续建议不会追溯更改它们。
- [上轮修复报告](../math-fixes-2026-12/INDEX.md) 及其清单独立记录 139 项主测试与 33 条 Lean 声明。本轮测试属于另一个分支，不能相加当作统一发行包的通过数量。
- [新开发路线](ROADMAP.md) 内以就近链接列明学术、商业及经济来源。原文预印本、厂商内部样本、行业统计和本地测量分别解释。表中价格适用于所述计费情景，不构成采购建议。
- 两份 HTML 可下载后离线浏览，目录切换脚本在本地运行。外部参考链接需要网络。PDF 使用相同中文 HTML 排版，Markdown 和项目清单便于后续增量维护。
