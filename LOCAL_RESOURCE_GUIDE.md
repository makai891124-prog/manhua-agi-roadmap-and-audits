# manhua 开发项目本地资源指南

> 整理日期：2026-12-12。范围：本机 `D:\manhua`，不代表 GitHub/Hugging Face 账号下全部远程仓库。
>
> 本次工作是**资源盘点、功能归类、文档与实验产物对应、抽样读取原始结果**，不是全项目重新验收。没有启动训练、推理服务、常驻智能体、云端任务或量子硬件实验，也没有重新编译 Lean 证明。下文所有性能与实验数字均注明来自已有归档，不能当作本次复测。

## 1. 从哪里开始

| 需求 | 本地入口 |
|---|---|
| 按项目、功能关键词、实验编号查找 | **[离线资源检索页](local_resource_guide/index.html)**：双击即可使用，无服务器、无 CDN、无网络请求 |
| 顺序阅读所有说明书与报告 | [完整文档目录](local_resource_guide/REPORT_CATALOG.md)：含正文、TeX 章节和历史副本，不把图表 PDF 算作研究报告 |
| 用 Excel 筛选全部文件 | [resources.csv](local_resource_guide/resources.csv)：项目、模块、类型、来源、大小、UTC 修改时间、路径 |
| 查源码文件及函数/类/定理名称 | [modules.csv](local_resource_guide/modules.csv)：源码、测试、Lean、Notebook；符号为静态文本提取，不是完整调用图 |
| 查项目规模、分支、提交 | [projects.csv](local_resource_guide/projects.csv)：未通过 Git 所有权检查的项目明确标记，不修改信任配置 |
| 查看统计口径与交付核验 | [summary.json](local_resource_guide/summary.json)、[verification.json](local_resource_guide/verification.json) |
| 了解早期总体结论 | [项目综合报告](manhua_projects_report/manhua_projects_overview_report.pdf)、[历史交叉审计](d_manhua_cross_validation_audit.md) |
| 了解后期跨项目资源调度设计 | [Vital 资源整合说明](das-vital-agi/RESOURCE_INTEGRATION_GUIDE.md)，其中硬件空闲量、配额等是历史快照，不是当前实测 |

**推荐阅读顺序**：本指南 → 对应项目 README/功能规格 → 对应实验报告 → 原始 JSON/TSV → 入口脚本与测试 → 必要时单独安排复现。

### 1.1 本次覆盖与不覆盖

- 顶层有 **19 个目录**：10 个含 Git 元数据的项目、2 个非 Git 研究/历史工作目录、6 个数据/模型/工具/汇总报告目录，以及 1 个不读取内容的运行状态目录。
- 排除项之外共 **7,109 个文件，约 70.345 GiB**；这是逻辑文件大小之和，不是磁盘实际占用，不含构建缓存。
- 按来源分为：项目资源 **1,553**、第三方参考/资产 **2,769**、自动生成产物 **2,740**、QEC 历史副本 **47**。这些数量不能用来推断原创功能数量。
- 阅读导航收录 **224 个项目文档文件**，包含说明书、Markdown/PDF/TeX 报告、章节与 HTML；不是 224 份独立实验。
- 模块索引收录 **555 个源码/脚本/测试/形式化/Notebook 文件**，排除第三方和自动生成源码，保留明确标注的历史副本。
- 排除 Git 内部、虚拟环境、依赖缓存、Rust 构建目录、Lean 构建缓存、整套打包工具链、凭据类文件、私有运行状态及本指南自身；符号链接不追踪。索引只复制路径与元数据，不复制权重、语料、会话内容或密钥。
- 文件级目录在上述范围内全量枚举；功能说明基于项目文档和关键入口，实验正文与源码采用重点阅读，**不声称逐行审计全部文件或逐页核实全部 PDF**。
- 修改时间是文件时间，不是实验执行时间；目录名、报告自述日期、JSON 内时间戳和提交号可能不同。

## 2. 全项目地图

| 项目/目录 | 定位与主要功能 | 主说明/功能书 | 首选实验资料 |
|---|---|---|---|
| [DAS-AGI](DAS-AGI/) | 总研究底座：谱学习、非交换状态、统一任务与证据管理、逻辑电路、原生内核、本地 LLM | [README](DAS-AGI/README.md)、[模块清单](DAS-AGI/MODULE_INVENTORY.md)、[架构](DAS-AGI/DAS_ARCHITECTURE.md)、[接口契约](DAS-AGI/INTEGRATION_CONTRACT.md) | [报告目录](DAS-AGI/reports/)，旧索引没有列全后期版本 |
| [H2Q-Transformer](H2Q-Transformer/) | 早期 Hamilton/Kronecker 结构层与字节语言模型；README 中也使用 H2Q-MicroStream 名称 | [README](H2Q-Transformer/README.md)、[实现](H2Q-Transformer/main.py) | 对照 [H2Q cell 报告](DAS-AGI/reports/h2q_cell_20261202/REPORT.md) 和 [v1.4 修订报告](DAS-AGI/reports/audited_v14_20261204/ZERO_GAP_V14_REPORT.md) |
| [hyperssm_massive_qsim](hyperssm_massive_qsim/) | GST、Majorana、稀疏 Pauli、神经代数混合模型原型 | [README](hyperssm_massive_qsim/README.md) | [四组实验结果](hyperssm_massive_qsim/results/benchmark_summary.json) |
| [quat-qec-sim](quat-qec-sim/) | 多比特四元数态矢、量子算法、纠错、长时通道与神经代理 | [README](quat-qec-sim/README.md) | [25 页报告](quat-qec-sim/report/report.pdf)、[原始结果](quat-qec-sim/results/) |
| [quat_qec_sim](quat_qec_sim/) | 与上项并存的早期工作副本，非独立同步分支 | [原报告](quat_qec_sim/report/report.pdf) | [结果](quat_qec_sim/results/)，保留为历史，不混用 |
| [quat-qft-sim](quat-qft-sim/) | QFT 表示、对称折叠、拓扑、CUDA、QuatSO4 模型、QuantumAgent、持续学习 | [README](quat-qft-sim/README.md)、[形式化边界](quat-qft-sim/formal/README.md) | [六阶段报告及 Fröberg 附篇](quat-qft-sim/report/)、[Q1–Q21 结果](quat-qft-sim/results/) |
| [qwen4-hyperstream](qwen4-hyperstream/) | VRAM/RAM/NVMe 三层模型加载、FP8、PLE、MTP、TTT、OpenAI 兼容服务与本地 Agent | [使用手册](qwen4-hyperstream/USAGE_GUIDE.md)、[可行性分析](qwen4-hyperstream/FEASIBILITY_ANALYSIS.md) | [验收归档](qwen4-hyperstream/verification_artifacts/) |
| [das-distinction-foundations](das-distinction-foundations/) | 17 个数学/模型/系统/量子领域 Lean 模块、独立数值验证、三部理论报告 | [模块总表](das-distinction-foundations/README.md) | [理论专著](das-distinction-foundations/paper/)、[审计入口](das-distinction-foundations/lean/AuditAll.lean) |
| [das-tensegrity-os](das-tensegrity-os/) | 辛可逆三值模型、四元数位置/状态、MoE、预测跳过、Rust arena 内核与 Colab 客户端 | [README](das-tensegrity-os/README.md)、[模型说明](das-tensegrity-os/checkpoints/README.md) | [专著](das-tensegrity-os/paper/das_tensegrity_os_report.pdf)、[实验数据](das-tensegrity-os/results/) |
| [das-autoevolve-agi](das-autoevolve-agi/) | 演化基因组、不可变评测目标、MAP-Elites、谱系、TTT、候选接受/拒绝账本 | [README](das-autoevolve-agi/README.md)、[研究协议](das-autoevolve-agi/program.md) | [专著](das-autoevolve-agi/paper/das_autoevolve_agi_report.pdf)、[逐代 TSV](das-autoevolve-agi/results/results.tsv) |
| [das-vital-agi](das-vital-agi/) | 持续调度、资源降级、HDC、BTEC、醒睡巩固、猜想验证、量子协处理器 | [README](das-vital-agi/README.md)、[资源功能书](das-vital-agi/RESOURCE_INTEGRATION_GUIDE.md) | [里程碑报告](das-vital-agi/reports/)、[总专著](das-vital-agi/paper/das_vital_agi_organism_report.pdf) |
| [das-quantum-advantage](das-quantum-advantage/) | Rust/CUDA 模拟、IBM QPU 归档、量子 OS、跨 ISA、JIT、权重剪枝、孪生与模型升级 | [README](das-quantum-advantage/README.md) | [Papers VII–XII](das-quantum-advantage/paper/)、[原始结果](das-quantum-advantage/results/) |
| [data_wikitext103](data_wikitext103/)、[data_wikitext103_full](data_wikitext103_full/) | 训练/验证/测试语料与预分词资产，不是独立应用 | [BPE 统计](data_wikitext103_full/wt103_bpe8k_stats.json) | 完整目录中有 parquet、u8、u16、SFT JSONL |
| [models](models/) | 外部模型权重与 tokenizer，非原创代码工程 | [Qwen4 模型卡](models/Qwen4-35B-A3B-FP8/README.md) | 模型索引、33 分片与两个 7B GGUF |
| [manhua_projects_report](manhua_projects_report/)、[manhua_investor_report](manhua_investor_report/) | 早期技术总览与商业路线图 | [项目报告](manhua_projects_report/manhua_projects_overview_report.pdf)、[投资报告](manhua_investor_report/manhua_investor_value_roadmap.pdf) | 各目录保留 TeX、作图脚本及图 |
| [tools](tools/) | 第三方证明工程与本地工具链 | [Fröberg README](tools/froberg-four-variables/README.md) | 不把第三方 Lean 源码计入自有模块数 |

### 2.1 跨项目关系：不是一个统一安装包

```text
das-distinction-foundations  ── 数学/形式化依据 ──┐
DAS-AGI ── 认知、谱、HyperWorld、BTEC ─────────┤
das-tensegrity-os ── 可训练模型 + Rust arena ──┼─> das-autoevolve-agi
qwen4-hyperstream ── 本地 HTTP 推理/TTT ──────┘          │
                                                       v
                                                 das-vital-agi
quat-qec-sim ── 态矢/纠错 ──> quat-qft-sim ── 模型/量子实验
das-quantum-advantage ── QPU/ASM/JIT/剪枝/孪生 ──> Vital、Qwen4
data_wikitext103_full + models ── 被多个项目复用
```

以上包含代码调用与研究复用两种关系，不能一概理解成 Python 包依赖：

- [AutoEvolve 评测器](das-autoevolve-agi/das_autoevolve/immutable_eval_harness.py) 按共同父目录寻找数据、DAS-AGI、Lean 与 Tensegrity 可执行文件。
- [Open-source bridges](das-autoevolve-agi/das_autoevolve/open_source_bridges.py) 从本地第三方目录导入 OpenEvolve，并连接环回地址的 Qwen 服务；其他研究范式不能仅凭名称认定已完整集成上游系统。
- [Vital 主入口](das-vital-agi/das_vital/vital_daemon.py) 组合内部模块并导入 DAS-AGI；[醒睡模块](das-vital-agi/das_vital/wake_sleep_consolidation.py) 复用演化核心；[资源治理](das-vital-agi/das_vital/resource_governor.py) 查找原生程序和模型镜像。
- 仓库目前依赖相邻目录布局；单独拷走一个目录，可能缺共享数据、模型、外部工具或已编译程序。
- 文档提到的其他远程仓库不等于本机存在对应独立项目；本次未访问远程账号、下载模型或同步仓库。

## 3. DAS-AGI：模块与功能书对照

| 模块 | 功能 | 源码/入口 | 功能书及报告 |
|---|---|---|---|
| 数学与谱核心 | Q8 顺序区分、Clifford、Walsh–Fourier OMP/MDL、自然任务谱分析 | [das_agi](DAS-AGI/das_agi/)、[order_audit](DAS-AGI/das_agi/order_audit.py)、[谱实验](DAS-AGI/run_spectral_experiments.py) | [统一理论](DAS-AGI/DAS_UNIFIED_THEORY.md)、[数学审计](DAS-AGI/reports/math_audit_20261127/das_math_audit.pdf) |
| 七层统一运行时 | TaskSpec、模块注册、后端、表示路由、评测、EvidenceStore、审批更新 | [unified](DAS-AGI/das_agi/unified/)、[统一 CLI](DAS-AGI/run_das_unified.py) | [架构](DAS-AGI/DAS_ARCHITECTURE.md)、[接口契约](DAS-AGI/INTEGRATION_CONTRACT.md)、[规模研究](DAS-AGI/reports/unified_scale_20261202/REPORT.md) |
| 适配器 | 谱、HyperWorld、BTEC、Lean、DASMind 统一封装 | [adapters](DAS-AGI/das_agi/unified/adapters/) | [模块清单](DAS-AGI/MODULE_INVENTORY.md)；接口存在不代表各适配器能力等价 |
| LocalAGI/历史自主循环 | 工作/语义/情景/程序记忆、规则推理、规划、学习、诊断、调度原型 | [local_agi](DAS-AGI/das_agi/local_agi.py)、[local_validate](DAS-AGI/das_agi/local_validate.py)、[旧统一入口](DAS-AGI/run_unified_agi.py) | [本地设计](DAS-AGI/LOCAL_AGI.md)、[LEAP 说明](DAS-AGI/LEAP_AGI.md)、[目标达成报告](DAS-AGI/reports/summary_20261128/das_agi_status.pdf) |
| HyperWorld | 四元数/对偶四元数扫描、reset、A5/S5、SE(3)、流式字节模型 | [hyperworld](DAS-AGI/hyperworld/)、[流式实验](DAS-AGI/run_hyperworld_stream.py) | [HyperWorld 报告](DAS-AGI/reports/hyperworld_20261127/hyperworld.pdf) |
| 超复数权重与 CUDA | QLinear/PHM/八元数、SO(4)/SO(8)、融合扫描 | [CUDA](DAS-AGI/hyperworld/cuda/)、[octonion](DAS-AGI/hyperworld/octonion.py)、[超复数实验](DAS-AGI/run_hypercomplex_experiments.py) | [CUDA/hypercomplex 报告](DAS-AGI/reports/cuda_hypercomplex_20261130/REPORT.md) |
| 精确群与单比特工具 | 有限 SU(2) 子群、BFS 证书、噪声视界、Clifford+T | [qtrack](DAS-AGI/hyperworld/qtrack.py)、[qubit](DAS-AGI/hyperworld/qubit.py)、[实验入口](DAS-AGI/run_symmetry_in_time.py) | [Symmetry in Time](DAS-AGI/reports/symmetry_in_time_20261201/ANALYSIS.md) |
| Rust/H2Q | CPU 扫描、手写反向、群训练、H2Q cell 与实例并行 | [Rust 说明](DAS-AGI/rust/README.md)、[H2Q Python 实现](DAS-AGI/hyperworld/h2q.py) | [Rust 报告](DAS-AGI/reports/rust_port_20261202/REPORT.md)、[cell 报告](DAS-AGI/reports/h2q_cell_20261202/REPORT.md) |
| 量子宏观系统 | 编码环、八底座路由、SO(2n)、Pauli、混合模型、因数分解辅助实验 | [qsystem](DAS-AGI/hyperworld/qsystem/)、[宏观入口](DAS-AGI/run_macro_quantum_system.py)、[v0.8 审计](DAS-AGI/run_unified_v08_audit.py) | [v0.7 可信度报告](DAS-AGI/reports/quantum_macro_system_20261204/CREDIBILITY_REPORT.md)、[v0.8 消融](DAS-AGI/reports/unified_v08_20261204/CREDIBILITY_AND_ABLATION_REPORT.md) |
| BTEC | 可微逻辑门训练、位编码、.btec 打包、规则反编译、参考/原生/Metal 执行、MCP | [BTEC](DAS-AGI/btec/README.md)、[功能规格](DAS-AGI/btec/AGENTS.md) | [基准与未达目标](DAS-AGI/btec/BENCHMARK_REPORT.md) |
| native/native_aot | 早期 BTEC C++、M4 NEON/SME2 检索、AOT 工程实验 | [native](DAS-AGI/native/README.md)、[M4](DAS-AGI/native/m4/README.md)、[AOT](DAS-AGI/native_aot/README.md) | [原生评估](DAS-AGI/native/evaluation.md)、[AOT 结果](DAS-AGI/native_aot/RESULTS.md) |
| DASMind | 三值 LLM 内核、本地 CLI/Web/App、SQLite/FTS5 长期记忆、剪枝/投机 | [DASMind 手册](DAS-AGI/dasmind/README.md) | [应用报告](DAS-AGI/reports/dasmind_20261128/dasmind_report.pdf)、[剪枝报告](DAS-AGI/reports/dasmind_prune_20261129/dasmind_prune_report.pdf) |
| 7B Rust LLM/议会 | 动态窗口、四元数记忆、fast weights、代理循环、谱系、多模型议会、外部 oracle | [rust_live_llm](DAS-AGI/rust_live_llm/README.md)、[src](DAS-AGI/rust_live_llm/src/) | [v1.2](DAS-AGI/reports/multi_sage_v12_20261204/MULTI_SAGE_V12_REPORT.md)、[v1.4](DAS-AGI/reports/audited_v14_20261204/ZERO_GAP_V14_REPORT.md)、[v1.7](DAS-AGI/reports/final_agi_system_v17_20261204/FINAL_AGI_SYSTEM_THEORY_AND_ENGINEERING_REPORT.md) |
| Lean/验证 | 有限代数、扫描、路由及系统契约形式化；Python/Rust 对拍 | [Lean 说明](DAS-AGI/hyperworld_lean/README.md)、[测试](DAS-AGI/tests/) | 定理成立只覆盖其形式化陈述及前提，不自动证明整个运行系统 |

### 3.1 DAS-AGI 报告阅读分组

1. **早期基线**：[数学](DAS-AGI/reports/math_audit_20261127/)、[HyperSSM 迁移](DAS-AGI/reports/hyperssm_transfer_20261127/)、[H2Q 世界模型](DAS-AGI/reports/h2q_world_20261127/)、[HyperWorld](DAS-AGI/reports/hyperworld_20261127/)、[目标总评](DAS-AGI/reports/summary_20261128/)。
2. **工程与扩展**：[DASMind](DAS-AGI/reports/dasmind_20261128/)、[剪枝](DAS-AGI/reports/dasmind_prune_20261129/)、[CUDA](DAS-AGI/reports/cuda_hypercomplex_20261130/)、[Symmetry](DAS-AGI/reports/symmetry_in_time_20261201/)、[Rust](DAS-AGI/reports/rust_port_20261202/)、[H2Q cell](DAS-AGI/reports/h2q_cell_20261202/)、[规模研究](DAS-AGI/reports/unified_scale_20261202/)。
3. **量子系统**：[量子边界数据](DAS-AGI/reports/quantum_barrier_verification_20261204/)、[宏观运行数据](DAS-AGI/reports/macro_quantum_system_20261204/)、[v0.7](DAS-AGI/reports/quantum_macro_system_20261204/)、[v0.8](DAS-AGI/reports/unified_v08_20261204/)。
4. **LLM/Agent 版本链**：[Rust LLM](DAS-AGI/reports/rust_live_llm_20261204/) → [v1.0](DAS-AGI/reports/agi_agent_v10_20261204/) → [v1.1](DAS-AGI/reports/meta_agent_v11_20261204/) → [里程碑](DAS-AGI/reports/meta_agent_milestones/) → [v1.2](DAS-AGI/reports/multi_sage_v12_20261204/) → [v1.3](DAS-AGI/reports/audited_v13_20261204/) → [v1.4](DAS-AGI/reports/audited_v14_20261204/) → [v1.5/1.6](DAS-AGI/reports/gemini_hybrid_v15_20261204/) → [v1.7](DAS-AGI/reports/final_agi_system_v17_20261204/)。

不同目录可能是报告正文、数据包或阶段记录，不应仅看文件夹名称推断有正式 PDF。

## 4. 量子纠错、QFT 与 QuatSO4：实验编号导航

### 4.1 QEC 的 E1–E5

统一正文：[QEC 报告](quat-qec-sim/report/report.pdf)；独立结果：[results](quat-qec-sim/results/)；测试：[test_qsv](quat-qec-sim/tests/test_qsv.py)。

| 实验 | 功能 | 入口 | 报告章节 |
|---|---|---|---|
| E1 | 态矢引擎、complex128 对照、位宽、吞吐 | [exp_e1](quat-qec-sim/exp_e1.py)、[qsv](quat-qec-sim/qsv.py) | [引擎](quat-qec-sim/report/sec4_engine.tex) |
| E2 | Grover、DJ/BV、QFT、Shor、GHZ、随机电路、OTOC | [algos](quat-qec-sim/algos.py) | [算法](quat-qec-sim/report/sec5_algos.tex) |
| E3 | 稳定子码、确定性相干误差、逻辑通道 | [exp_qec1](quat-qec-sim/exp_qec1.py)、[qec](quat-qec-sim/qec.py)、[qec_fast](quat-qec-sim/qec_fast.py) | [纠错](quat-qec-sim/report/sec6_qec.tex) |
| E4 | 电路级表面码、静态/变化误差、长时演化、精度压力 | [exp_qec2](quat-qec-sim/exp_qec2.py) | [纠错](quat-qec-sim/report/sec6_qec.tex)、[限制](quat-qec-sim/report/sec9_limits.tex) |
| E5 | 四元数神经代理、GRU、闭式对照、静态与非平稳条件 | [exp_nn](quat-qec-sim/exp_nn.py) | [神经代理](quat-qec-sim/report/sec7_nn.tex) |

阅读边界：该工程强调无外部随机噪声的结构一致性。经典态矢结果正确不等于量子加速；确定性相干误差不等于硬件随机错误率；长期逻辑通道幂不等于逐周期全态矢计算。详见 [README 限制说明](quat-qec-sim/README.md)。

### 4.2 QFT 的 Q1–Q21 与附篇

这里的 QFT 项目主要指 **Quantum Field Theory（量子场论）**；QEC 算法中的 QFT 则指 **Quantum Fourier Transform（量子傅里叶变换）**，检索时请区分。

| 实验/阶段 | 研究功能 | 代码或实验组织入口 | 原始结果 | 报告 |
|---|---|---|---|---|
| Q1 | 四元数矩阵/Clifford/Dirac/Maxwell 字典、Dicke 组合修订 | [exp_q1_dict](quat-qft-sim/exp_q1_dict.py) | [q1_dict](quat-qft-sim/results/q1_dict.json) | [Volume I](quat-qft-sim/report/report.pdf) |
| Q2 | 4D SU(2) 格点、独立复矩阵交叉验证、有限温度与 smearing | [主实验](quat-qft-sim/exp_q2_lgt.py)、[独立对照](quat-qft-sim/exp_q2_indep.py)、[补充](quat-qft-sim/exp_q2_supplement.py) | [主结果](quat-qft-sim/results/q2_lgt.json)、[补充](quat-qft-sim/results/q2_supplement.json) | [Volume I](quat-qft-sim/report/report.pdf)、[Phase II](quat-qft-sim/report/phase2_report.pdf) |
| Q3 | Ising、Majorana 协方差、Lanczos | [exp_q3_ising](quat-qft-sim/exp_q3_ising.py) | [q3_ising](quat-qft-sim/results/q3_ising.json) | [Volume I](quat-qft-sim/report/report.pdf) |
| Q4 | Gaussian/稳定子/DLA/Pauli 路径、随机电路、CUDA 加速 | [折叠](quat-qft-sim/exp_q4_fold.py)、[加速](quat-qft-sim/exp_q4_accel.py)、[深度补充](quat-qft-sim/exp_q4f_depth.py) | [折叠](quat-qft-sim/results/q4_fold.json)、[加速](quat-qft-sim/results/q4_accel.json) | [Volume I](quat-qft-sim/report/report.pdf)、[Phase II](quat-qft-sim/report/phase2_report.pdf) |
| Q5 | 平均场自叉积、Dicke、MPS 截断、长期稳定性 | [exp_q5_trunc](quat-qft-sim/exp_q5_trunc.py) | [q5_trunc](quat-qft-sim/results/q5_trunc.json) | [Volume I](quat-qft-sim/report/report.pdf) |
| Q6 | Ehrenfest、闭系统退相干、Quantum Darwinism、Dirac 波包 | [exp_q6_emerge](quat-qft-sim/exp_q6_emerge.py) | [q6_emerge](quat-qft-sim/results/q6_emerge.json) | [Volume I](quat-qft-sim/report/report.pdf) |
| Fröberg 附篇 | 有理秩、条件折叠、分段兼容、长时间复用与精度失效 | [exp_froberg](quat-qft-sim/exp_froberg.py)、[formal](quat-qft-sim/formal/README.md) | [froberg](quat-qft-sim/results/froberg.json) | [附篇](quat-qft-sim/report/froberg.pdf) |
| Q7 | Dirac belt、Hopf、Q8 涡旋、BPST/手征拓扑 | [exp_q7_topo3d](quat-qft-sim/exp_q7_topo3d.py) | [q7_topo3d](quat-qft-sim/results/q7_topo3d.json)、[3D 浏览器](quat-qft-sim/results/topo3d_viewer.html) | [Phase II](quat-qft-sim/report/phase2_report.pdf) |
| Q8 | 127Q Heavy-Hex 稀疏 Pauli、截断预算 | [exp_q8_utility](quat-qft-sim/exp_q8_utility.py) | [q8_utility](quat-qft-sim/results/q8_utility.json) | [Phase II](quat-qft-sim/report/phase2_report.pdf) |
| Q9 | Yoshida、dTWA、Schur–Weyl Lindblad、有限群复杂度 | [exp_q9_extensions](quat-qft-sim/exp_q9_extensions.py) | [q9_extensions](quat-qft-sim/results/q9_extensions.json) | [Phase II](quat-qft-sim/report/phase2_report.pdf) |
| Q10 | RCS、Doped Clifford、QEC、Matchgate 光锥、MPS 边界 | [exp_q10_advantage](quat-qft-sim/exp_q10_advantage.py) | [q10_advantage](quat-qft-sim/results/q10_advantage.json) | [Phase III](quat-qft-sim/report/phase3_report.pdf) |
| Q11 | 多架构 A5/SO(3)/Clifford+T 消融、扫描性能 | [exp_q11_ablation_nc1](quat-qft-sim/exp_q11_ablation_nc1.py) | [q11_ablation_nc1](quat-qft-sim/results/q11_ablation_nc1.json) | [Phase III](quat-qft-sim/report/phase3_report.pdf) |
| Q12 | 验证门控演化、纠错漂移、线路发现与拒绝记录 | [exp_q12_evolution](quat-qft-sim/exp_q12_evolution.py) | [q12_evolution](quat-qft-sim/results/q12_evolution.json) | [Phase III](quat-qft-sim/report/phase3_report.pdf) |
| Q13 | WikiText-103 字节语言模型消融 | [exp_q13_wikitext_lm](quat-qft-sim/exp_q13_wikitext_lm.py) | [q13_wikitext_lm](quat-qft-sim/results/q13_wikitext_lm.json) | [Phase III](quat-qft-sim/report/phase3_report.pdf) |
| Q14–Q15 | 25M 预训练、SFT、七工具 Agent、持续演化 | [预训练](quat-qft-sim/exp_q14_agent_pretrain.py)、[SFT/评测](quat-qft-sim/exp_q15_agent_sft_and_eval.py)、[qagent](quat-qft-sim/qagent/) | [q14](quat-qft-sim/results/q14_agent_pretrain.json)、[q15](quat-qft-sim/results/q15_agent_eval.json) | [Phase IV](quat-qft-sim/report/phase4_agent_report.pdf) |
| Q16–Q17 | 125M/1B token、GCP 训练、通用与 Agent 双模型 | [gcp_train](quat-qft-sim/gcp_train/)、[本地模型包](quat-qft-sim/hf_release/) | [q16](quat-qft-sim/results/q16_gcp_scale_pretrain.json)、[q17](quat-qft-sim/results/q17_general_and_agent_eval.json) | [Phase V](quat-qft-sim/report/phase5_gcp_scale_report.pdf) |
| Q18 | 双 A100 态矢、Matchgate、融合解码 | [gcp_train](quat-qft-sim/gcp_train/)、[qcuda](quat-qft-sim/qcuda/) | [q18 云端](quat-qft-sim/results/q18_gcp_2xa100_superiority.json)、[本地融合](quat-qft-sim/results/q18_local_decode_fusion.json) | [Phase VI](quat-qft-sim/report/phase6_quatso4_v2_350m_report.pdf) |
| Q19 | v1/v2、AdamW/Muon、PureSO4/Hybrid/RoPE 消融 | [gcp_train](quat-qft-sim/gcp_train/) | [q19 汇总](quat-qft-sim/results/q19_v2_muon_ablations.json) | [Phase VI](quat-qft-sim/report/phase6_quatso4_v2_350m_report.pdf) |
| Q20 | 350M/2B token 匹配预训练与长上下文评测 | [gcp_train](quat-qft-sim/gcp_train/) | [q20 汇总](quat-qft-sim/results/q20_350m_2b_pretrain.json) | [Phase VI](quat-qft-sim/report/phase6_quatso4_v2_350m_report.pdf) |
| Q21 | 350M 双模型后训练、Q-Evo v2、消费卡验收 | [本地发布包](quat-qft-sim/hf_release/)、[测试](quat-qft-sim/tests/) | [SFT/QEvo](quat-qft-sim/results/q21_350m_sft_qevo_v2.json)、[本地验收](quat-qft-sim/results/q21_local_rtx4070_verify.json) | [Phase VI](quat-qft-sim/report/phase6_quatso4_v2_350m_report.pdf) |

配套形式化分别见 [Fold](quat-qft-sim/formal/Fold.lean)、[QuatPhysics](quat-qft-sim/formal/QuatPhysics.lean)、[QAgentVerify](quat-qft-sim/formal/QAgentVerify.lean)、[QuatSO4v2Unconditional](quat-qft-sim/formal/QuatSO4v2Unconditional.lean)。原始日志与生成图全部可在离线索引中按编号继续定位。

## 5. 新一代模型、形式化与持续演化

### 5.1 Qwen4-HyperStream 功能树

| 功能 | 实现入口 | 对应证据/说明 |
|---|---|---|
| 配置、Safetensors mmap、FP8 与 GGUF 兼容 | [config](qwen4-hyperstream/src/config.rs)、[mmap](qwen4-hyperstream/src/safetensors_mmap.rs)、[fp8](qwen4-hyperstream/src/fp8.rs)、[gguf](qwen4-hyperstream/src/gguf_compat.rs) | [预算/可行性](qwen4-hyperstream/FEASIBILITY_ANALYSIS.md)、[对拍归档](qwen4-hyperstream/verification_artifacts/parity_and_stress_report.json) |
| 三层专家调度、PLE/Engram、模型主体及 MTP | [tier_store](qwen4-hyperstream/src/tier_store.rs)、[ple_engram](qwen4-hyperstream/src/ple_engram.rs)、[qwen4_model](qwen4-hyperstream/src/qwen4_model.rs) | [35B live](qwen4-hyperstream/verification_artifacts/qwen4_35b_live_report.json)、[v0.2 升级](qwen4-hyperstream/verification_artifacts/qwen4_35b_quantum_v2_upgrade_report.json) |
| TTT 与四元数记忆 | [online_ttt](qwen4-hyperstream/src/online_ttt.rs)、[quat_memory](qwen4-hyperstream/src/quat_memory.rs) | [使用手册](qwen4-hyperstream/USAGE_GUIDE.md)；“零遗忘”需逐项核对测试条件 |
| HTTP/SSE、工具解析、Web UI | [main](qwen4-hyperstream/src/main.rs)、[tool_parser](qwen4-hyperstream/src/tool_parser.rs)、[UI](qwen4-hyperstream/src/ui.html) | [端到端结果](qwen4-hyperstream/verification_artifacts/live_agent_e2e_report.json) |
| ReAct/RLM、本地工具与第三方 Agent 接入 | [local_agent](qwen4-hyperstream/agent/local_agent.py)、[local_tools](qwen4-hyperstream/agent/local_tools.py) | [集成手册](qwen4-hyperstream/agent/open_agent_configs/README_INTEGRATION.md)、[展示归档](qwen4-hyperstream/verification_artifacts/live_agent_showcase_report.json) |

手册使用默认环回端口 8789；这是配置入口说明，**没有检查当前端口是否在监听**。工作区实际模型目录在 [共享 models](models/Qwen4-35B-A3B-FP8/)，不要把 README 示例的项目内相对路径当成本机实际位置。

### 5.2 DASFoundations 的 17 个领域模块

完整数学解释见 [README 模块表](das-distinction-foundations/README.md)；以下按复用目标索引：

| 模块 | 内容与关联 |
|---|---|
| [1 DistinctionCore](das-distinction-foundations/lean/DistinctionCore.lean) | 二元区分、翻转、二面体与编码基础 |
| [2 BinaryPrecision](das-distinction-foundations/lean/BinaryPrecision.lean) | 精度伴随、二进有理数、精度流与 2-adic |
| [3 AdjointIntCalculus](das-distinction-foundations/lean/AdjointIntCalculus.lean) | 离散微积分、分部求和、Laplacian |
| [4 RepresentationTheory](das-distinction-foundations/lean/RepresentationTheory.lean) | Walsh、Parseval、2-cocycle 与四元数 |
| [5 ArithmeticRiemannBridge](das-distinction-foundations/lean/ArithmeticRiemannBridge.lean) | 2-adic 分解、壳层、有限求和桥接；不是黎曼猜想证明 |
| [6 LLMEmergenceMatrix](das-distinction-foundations/lean/LLMEmergenceMatrix.lean) | mHC、DeltaNet/TTT、双线性、MoE、量化与 RoPE |
| [7 CrossDisciplinaryTensegrity](das-distinction-foundations/lean/CrossDisciplinaryTensegrity.lean) | 辛可逆、三值、张拉整体、预测编码、内存总线公式 |
| [8 GodelEvolutionAndContinualAGI](das-distinction-foundations/lean/GodelEvolutionAndContinualAGI.lean) | Pareto 门、谱系、正交 TTT、MAP-Elites、NFL |
| [9 AutopoieticOrganismAndHDC](das-distinction-foundations/lean/AutopoieticOrganismAndHDC.lean) | HDC、资源降级、醒睡稳态 |
| [10 EmergentSkillLibraryAndWireRouting](das-distinction-foundations/lean/EmergentSkillLibraryAndWireRouting.lean) | 接线、SWR、技能压缩、猜想规则 |
| [11 SetCategoryGeoUnification](das-distinction-foundations/lean/SetCategoryGeoUnification.lean) | 集合/范畴模式、Yoneda、谱与 Clifford |
| [12 UnifiedPhysicsEmergence](das-distinction-foundations/lean/UnifiedPhysicsEmergence.lean) | 离散 Noether、格点规范、Dirac/Maxwell、量子结构 |
| [13 QuantumAccelerationFoundations](das-distinction-foundations/lean/QuantumAccelerationFoundations.lean) | Pauli 路径、Gauss 和、截断、Mermin/BGK |
| [14 QuantumOSAndOutOfOrderKernel](das-distinction-foundations/lean/QuantumOSAndOutOfOrderKernel.lean) | Pauli frame、时空调度、QEC、Simon、门控循环 |
| [15 OmniAssemblyHardDecodeAndTwin](das-distinction-foundations/lean/OmniAssemblyHardDecodeAndTwin.lean) | 位切片、跨 ISA、投机前缀、噪声/孪生 |
| [16 QuantumPruningAndBareMetalJIT](das-distinction-foundations/lean/QuantumPruningAndBareMetalJIT.lean) | 电路剪枝、三值、JIT、16-CU 管线 |
| [17 QuantumHighDimManifoldAndQwen4Boost](das-distinction-foundations/lean/QuantumHighDimManifoldAndQwen4Boost.lean) | 多体累积量、自然梯度、MTP、信息密度 |

论文入口：[Paper I 基础](das-distinction-foundations/paper/das_distinction_foundations.pdf)、[Paper II 模型矩阵](das-distinction-foundations/paper/llm_emergence_matrix_analysis.pdf)、[Paper VI 数学物理](das-distinction-foundations/paper/das_unified_math_physics_foundation.pdf)。

**计数口径必须分开**：README 自述 348 条证明声明、242 条核心双审计；本次只静态数得 [AuditAll](das-distinction-foundations/lean/AuditAll.lean) 有 **242 条 `#print axioms` 指令**。早期 [verification_report](das-distinction-foundations/verification_report.json) 记录 67 条，[AutoEvolve 审计快照](das-autoevolve-agi/results/lean_126_audit_summary.json) 记录 126 条；不是同一覆盖阶段。本次没有据此宣布 242 条已重新通过检查。

### 5.3 Tensegrity / AutoEvolve 功能与实验

| 项目 | 功能模块 | 对应说明与结果 |
|---|---|---|
| Tensegrity 模型 | [tensegrity_lm](das-tensegrity-os/python/tensegrity_lm.py)：三值/Walsh、辛可逆、SU(2) RoPE、DeltaNet、MoE、Engram、skip | [本机消融](das-tensegrity-os/results/gpu_ablation_report.json) |
| Tensegrity 原生内核 | [Rust main](das-tensegrity-os/rust_os_kernel/src/main.rs)：arena 映射与数据流执行 | [CPU benchmark](das-tensegrity-os/results/non_von_neumann_os_benchmark.json) |
| Tensegrity 云端桥 | [ColabHybridClient](das-tensegrity-os/python/colab_hybrid_client.py)、[调度脚本](das-tensegrity-os/scripts/orchestrate_colab_experiment.py)、[Notebook](das-tensegrity-os/notebooks/) | [云端规模结果](das-tensegrity-os/results/colab_cloud_scale_report.json)；运行会涉及外部计算资源 |
| AutoEvolve 基因组/核心 | [contracts](das-autoevolve-agi/das_autoevolve/contracts.py)、[evolvable_core](das-autoevolve-agi/das_autoevolve/evolvable_core.py) | [研究协议](das-autoevolve-agi/program.md) |
| AutoEvolve 评测/门控 | [immutable_eval_harness](das-autoevolve-agi/das_autoevolve/immutable_eval_harness.py)：PPL、OOD、anchor、认知、谱、Rust、Lean | [总结果](das-autoevolve-agi/results/autoevolve_campaign_report.json)、[不变量测试](das-autoevolve-agi/tests/test_autoevolve_invariants.py) |
| AutoEvolve 种群/多智能体 | [bridges](das-autoevolve-agi/das_autoevolve/open_source_bridges.py)、[runner](das-autoevolve-agi/das_autoevolve/multi_agent_evolution_runner.py) | [G0–G10 TSV](das-autoevolve-agi/results/results.tsv)、[证据账本](das-autoevolve-agi/results/evidence_ledger.jsonl)、[提案](das-autoevolve-agi/results/multi_agent_council_proposals.json) |

AutoEvolve 主线为 [第一轮](das-autoevolve-agi/scripts/run_autoevolve_campaign.py) → [第二轮自纠正](das-autoevolve-agi/scripts/run_round2_self_correction.py) → [第三轮 Lévy](das-autoevolve-agi/scripts/run_round3_levy_breakthrough.py)。阅读时既看 keep，也看 discard；[第三方参考树](das-autoevolve-agi/third_party_refs/) 不属于本项目原创实现。

## 6. Vital 与 Quantum-Advantage：集成里程碑

### 6.1 Vital 运行功能

| 模块 | 主要责任 |
|---|---|
| [vital_daemon](das-vital-agi/das_vital/vital_daemon.py) | 组合内部模块、执行节点、提供遥测页面；不是只读查看器 |
| [resource_governor](das-vital-agi/das_vital/resource_governor.py) | 硬件探测、分层路由、模型服务调用与部分进程管理 |
| [hdc_associative_cortex](das-vital-agi/das_vital/hdc_associative_cortex.py) | 二值超向量、角色绑定、关联记忆 |
| [btec_circuit_evolver](das-vital-agi/das_vital/btec_circuit_evolver.py) | 可微逻辑训练、导出电路、规则 |
| [wake_sleep_consolidation](das-vital-agi/das_vital/wake_sleep_consolidation.py) | 快权重与醒睡重放、三值主干巩固 |
| [lean_conjecture_scientist](das-vital-agi/das_vital/lean_conjecture_scientist.py) | 候选猜想、有限反例、Lean 证书 |
| [rolling_goal_scheduler](das-vital-agi/das_vital/rolling_goal_scheduler.py) | 多领域持续目标调度 |
| [quantum_coprocessor](das-vital-agi/das_vital/quantum_coprocessor.py) | 量子硬件相关资源和结果的集成 |

### 6.2 Node 与报告/数据对应

| 节点 | 功能/实验 | 报告 | 原始资料 |
|---|---|---|---|
| 0–1 | 资源盘点、分层降级、守护进程与调度 | [资源说明](das-vital-agi/RESOURCE_INTEGRATION_GUIDE.md)、[运行总专著](das-vital-agi/paper/das_vital_agi_organism_report.pdf) | [遥测快照](das-vital-agi/results/latest_organism_telemetry.json)，不是当前进程存活证明 |
| 2 | HDC 容量、接线 BTEC、HyperWorld | [Node2](das-vital-agi/reports/NODE2_HDC_BTEC_HYPERWORLD_REPORT.md) | [数据](das-vital-agi/results/node2_hdc_btec_report.json) |
| 3 | 多周期醒睡、三值巩固、接线冻结 | [Node3](das-vital-agi/reports/NODE3_WAKESLEEP_SWR_TERNARY_REPORT.md) | [数据](das-vital-agi/results/node3_wakesleep_report.json)、[wire-freeze](das-vital-agi/results/progressive_wire_freeze_cure.json) |
| 4 / 6B | 资源耗尽压力、降级、QEC/HDC 稳定 | [Node4/6B](das-vital-agi/reports/NODE4_SIX_TIER_FAILOVER_AND_QEC_REPORT.md) | [failover](das-vital-agi/results/node4_failover_stress_report.json)、[QEC/HDC](das-vital-agi/results/node6b_qec_hdc_report.json) |
| 5 | 技能库压缩、反例、Lean 猜想 | [Node5](das-vital-agi/reports/NODE5_DREAMCODER_AND_LEAN_DISCOVERY_REPORT.md) | [数据](das-vital-agi/results/node5_dreamcoder_lean_report.json) |
| 6A | 12–24 层、双语工具域与语言域重放 | [Node6A](das-vital-agi/reports/NODE6A_12LAYER_BILINGUAL_CROSSDOMAIN_REPORT.md) | [数据](das-vital-agi/results/node6a_12layer_crossdomain_report.json) |
| 7 | 多种子、NFL 弃权、模型议会 | [Node7](das-vital-agi/reports/NODE7_MULTISEED_RIGOR_AND_COUNCIL_REPORT.md) | [数据](das-vital-agi/results/node7_multiseed_rigor_report.json) |
| 8 | IBM 三芯片记录、量子熵、BTEC/Ising | [Node8](das-vital-agi/reports/NODE8_QUANTUM_HERON_R2_AGI_UPGRADE_REPORT.md) | [数据](das-vital-agi/results/quantum_hardware/node8_quantum_agi_upgrade_report.json) |
| 9 | 量子 OS、QEC/Simon、QLLM、自循环 | [Node9](das-vital-agi/reports/NODE9_QUANTUM_OS_QLLM_AND_AGI_V3_REPORT.md) | [数据](das-vital-agi/results/quantum_hardware/node9_qos_qllm_agi_v3_report.json) |
| 10 | 跨 ISA、数字孪生、硬解码、路由 | [Node10](das-vital-agi/reports/NODE10_OMNI_ASM_QUANTUM_TWIN_AND_AGI_V4_REPORT.md) | [数据](das-vital-agi/results/quantum_hardware/node10_omni_asm_twin_agi_v4_report.json) |
| 11 | 16-CU、量子剪枝、.dasp/.dastwin、裸机 JIT | [Node11](das-vital-agi/reports/NODE11_16CU_QUANTUM_PRUNING_AND_BAREMETAL_JIT_REPORT.md) | [数据](das-vital-agi/results/quantum_hardware/node11_16cu_qpruning_baremetal_agi_v5_report.json) |
| 12 | 多体累积量、QNG、Qwen4 MTP 与信息密度 | [Node12](das-vital-agi/reports/NODE12_468Q_HIGHDIM_MANIFOLD_AND_QWEN4_V2_REPORT.md) | 主数据在另一项目：[manifold/training](das-quantum-advantage/results/ibm_468q_qwen4_manifold_and_training.json)、[Qwen 升级](qwen4-hyperstream/verification_artifacts/qwen4_35b_quantum_v2_upgrade_report.json) |

### 6.3 Quantum-Advantage 的 Papers VII–XII

| 论文/功能 | 实现模块 | 原始结果 | PDF |
|---|---|---|---|
| VII：量子模拟与交叉 SDK | [rust_qsim](das-quantum-advantage/rust_qsim/)、[GPU suite](das-quantum-advantage/python/das_quantum_gpu_suite.py)、[31Q/SDK](das-quantum-advantage/python/run_multisdk_and_31q_hyperstream.py) | [本地基准](das-quantum-advantage/results/local_quantum_benchmark.json)、[SDK/31Q](das-quantum-advantage/results/multisdk_and_31q_audit.json) | [Paper VII](das-quantum-advantage/paper/das_quantum_advantage_report.pdf) |
| VIII：物理 QPU、多芯片与比较 | [QPU 实验](das-quantum-advantage/python/ibm_quantum_real_qpu_experiment.py)、[多芯片](das-quantum-advantage/python/ibm_multichip_calibration_and_intractable_solver.py) | [preflight](das-quantum-advantage/results/ibm_qpu_preflight_verification.json)、[硬件记录](das-quantum-advantage/results/ibm_real_qpu_verification.json) | [Paper VIII](das-quantum-advantage/paper/das_physical_qpu_comparative_and_agi_report.pdf) |
| IX：量子 OS/QLLM | [rust_qos_kernel](das-quantum-advantage/rust_qos_kernel/)、[硬件脚本](das-quantum-advantage/python/ibm_quantum_os_and_qllm_hardware.py) | [结果](das-quantum-advantage/results/ibm_quantum_os_and_qllm_verification.json) | [Paper IX](das-quantum-advantage/paper/das_quantum_os_qllm_and_selfloop_agi_report.pdf) |
| X：ASM/孪生/解码 | [rust_omni_asm](das-quantum-advantage/rust_omni_asm/)、[PTX 验证](das-quantum-advantage/python/omni_asm_ptx_gpu_verifier.py)、[孪生](das-quantum-advantage/python/ibm_all_layer_llm_feedback_and_local_twin.py) | [silicon benchmark](das-quantum-advantage/results/omni_asm_cross_silicon_benchmark.json)、[twin](das-quantum-advantage/results/ibm_all_layer_llm_feedback_and_twin.json) | [Paper X](das-quantum-advantage/paper/das_omni_asm_quantum_twin_and_agi_v4_report.pdf) |
| XI：16-CU 剪枝/JIT | [rust_baremetal_jit](das-quantum-advantage/rust_baremetal_jit/)、[剪枝管线](das-quantum-advantage/python/quantum_weight_pruning_16cu_pipeline.py)、[本地实例](das-quantum-advantage/python/run_local_qpruned_baremetal_instance.py) | [数据](das-quantum-advantage/results/local_and_ibm_16cu_pruning_results.json)、[CU 账本](das-quantum-advantage/results/sixteen_compute_units_execution_ledger.json) | [Paper XI](das-quantum-advantage/paper/das_quantum_pruning_baremetal_machinecode_16cu_report.pdf) |
| XII：多体/Qwen4 升级 | [主实验](das-quantum-advantage/python/ibm_468q_qwen4_manifold_and_quantum_training.py)、[匹配范数对照](das-quantum-advantage/python/frobenius_matched_quantum_training_refinement.py) | [manifold/training](das-quantum-advantage/results/ibm_468q_qwen4_manifold_and_training.json)、[升级副本](das-quantum-advantage/results/qwen4_35b_quantum_v2_upgrade_report.json) | [Paper XII](das-quantum-advantage/paper/das_468q_highdim_manifold_and_qwen4_upgrade_report.pdf) |

云端结果、preflight 噪声模拟、真实硬件回执、本地孪生拟合必须分别阅读。三台 156Q 芯片的累计资源不等于一台有跨芯片纠缠的 468Q 处理器；高维 Hilbert 空间标记也不等于枚举过所有振幅或证明通用量子优势。本次只确认本地记录存在，未向供应商核验任务回执。

## 7. 模型、数据与复现条件

### 7.1 已在本地发现的关键资产

| 资产 | 本地位置 | 本次核对范围 |
|---|---|---|
| Qwen4 FP8 | [模型目录](models/Qwen4-35B-A3B-FP8/)、[分片索引](models/Qwen4-35B-A3B-FP8/model.safetensors.index.json) | 索引引用 33 个分片，33 个路径均存在；没有对全部权重做校验和、张量加载或推理 |
| 7B 专家 GGUF | [sages](models/sages/) | 两个本地 GGUF：Coder 与 DeepSeek-R1-Distill；不据文档中的“三圣贤”推断第三个模型也在此目录 |
| DAS-AGI 适配器 | [weights](DAS-AGI/weights/) | 本地 LoRA/fast-adapter 产物，不等于完整基础模型 |
| Tensegrity | [checkpoints](das-tensegrity-os/checkpoints/) | `.pt` 与 `.tensegrity` 文件存在；磁盘二进制格式和精度不同，大小不可直接混比 |
| QuatSO4 训练检查点 | [checkpoints](quat-qft-sim/checkpoints/) | 四组 25M 阶段检查点目录 |
| QuatSO4 发布模型 | [hf_release](quat-qft-sim/hf_release/) | 已发现 General-125M、General-350M、QuantumAgent-25M/125M/350M 的本地权重；不是只有远端链接 |
| 压缩模型与孪生 | [pruned_weights](das-quantum-advantage/results/pruned_weights/) | 三个 `.dasp`、一个 `.dastwin` 和反编译 TSV；实际文件名带 `qpruned` |
| BTEC | [初始电路](DAS-AGI/btec/models/)、[Vital 电路产物](das-vital-agi/results/btec_circuits/) | 前者为少量种子模型，后者为大量自动生成实验产物，不能重复计作独立功能 |
| WikiText 原始与字节/BPE | [完整语料目录](data_wikitext103_full/) | parquet、train/valid/test 的 `.u8`/`.u16` 与统计文件，约 1.087 GiB 总目录数据 |
| 双语 Agent SFT | [train](data_wikitext103_full/qagent_sft_train.jsonl)、[val](data_wikitext103_full/qagent_sft_val.jsonl)、[test](data_wikitext103_full/qagent_sft_test.jsonl) | 只索引元数据，未读取训练样本 |
| 较小 WikiText 分片 | [data_wikitext103](data_wikitext103/) | 单个 3,964,928 字节 parquet；不将其等同完整训练集，本次未校验 parquet 内容 |

[models](models/) 本身约 64.803 GiB；该数不含其他项目检查点。完整索引的容量统计包括报告、第三方参考与其他资产，不是模型参数容量。

### 7.2 平台与成本分层

| 类型 | 适用资源 | 复现注意事项 |
|---|---|---|
| 阅读/索引 | 浏览器、Markdown/PDF 查看器、Excel | 本指南完全离线；CSV 为 UTF-8 BOM；检索页只访问本地文件 |
| 小规模 Python 数学测试 | NumPy/PyTorch 等，依项目清单 | 各目录并非共享单一锁定环境；先看对应依赖和测试文件 |
| Rust CPU | Rust/MSVC 或项目支持的其他工具链 | 构建目录不在资源索引内，不能从源码存在推断可执行文件已构建 |
| CUDA | NVIDIA GPU、兼容 PyTorch/CUDA、C++ 构建工具 | sm_89、sm_80、显存规模、图模式和批大小须分别记录 |
| Apple 原生 | DASMind、BTEC 原生、M4 kernels | ARM64/I8MM/NEON/SME2/Metal 与 Windows CUDA 不能视作可互换后端 |
| Lean | 依项目的 lean-toolchain | Foundations 为 4.35.0-rc3；HyperWorld/QFT 使用各自 4.36.0 配置；Fröberg 上游含不同工具链与 Mathlib |
| 云端/外部 API | GCP、Colab、Gemini、IBM QPU 等 | 需账号、网络、配额，可能付费或传送数据；本次未调用，也不复用历史余额当当前预算 |
| 持续运行/在线学习 | Vital、Qwen4、7B 服务、AutoEvolve | 会占用资源、写状态、改适配器或生成产物；不是无副作用的“打开报告” |

### 7.3 复现路线，而非一键启动全部项目

1. **先做文件核对**：使用 [完整目录](local_resource_guide/REPORT_CATALOG.md) 和 [资源索引](local_resource_guide/resources.csv)，确认数据、权重、报告、代码都在同一版本范围。
2. **再选一个有边界的实验**：例如 QEC 的小规模一致性测试、DAS 的 order audit、指定 Lean 文件；不要直接启动所有 run/daemon 脚本。
3. **使用项目原有测试入口**：DAS-AGI 和 Vital 的 README 给出 `python -m unittest discover -s tests`；QEC/QFT 同样有 unittest 入口；AutoEvolve 给出不变量测试文件。先读测试中的资源/写入行为，再在隔离输出位置运行。本次没有运行这些命令。
4. **资源重的实验另排计划**：QFT 训练、31Q/32Q 态矢、云端 A100/QPU、无界循环不适合为了浏览资源而启动。
5. **留存来源链**：记录提交号/本地修改、数据切分、硬件、精度、种子、命令、原始输出和报告；不要覆盖已有归档。

## 8. 本次分析得到的重点结论与使用边界

### 8.1 已有资源丰富，但“全系统完成”不是资源数量能证明的

当前工作区可归纳为五条主线：**形式化数学、经典量子仿真、模型与推理加速、门控演化、持续运行集成**。多个项目共享四元数/谱/三值/形式化思想，但它们的测试、输入、平台和报告口径并不统一。

更适合以“功能 → 入口 → 数据 → 对照 → 报告 → 条件”查阅，而不是把所有 README 的最大数字合并成一张总性能表。术语中的 AGI、Quantum Advantage、OS、Bare-Metal 是项目命名或研究目标，不直接构成能力认证。

### 8.2 原始数据抽样：如何正确引用已有结果

| 归档 | 本次读到的内容 | 可据此表述的结论 |
|---|---|---|
| [Tensegrity 本机消融](das-tensegrity-os/results/gpu_ablation_report.json) | 同一归档中 Dense PPL **416.14**、H2Q **439.09**、Tensegrity **429.81** | 本地这一组 Tensegrity 优于 H2Q，但不优于 Dense；不能用另一个云端规模实验覆盖这个结果 |
| [AutoEvolve TSV](das-autoevolve-agi/results/results.tsv) | G0–G10 共 11 条；G0/G4/G9/G10 为 keep，其余 discard；G9 test PPL **597.97**、G10 **605.03**，G10 OOD post loss **5.9801** | 静态 PPL 与持续适应是不同目标，冠军标签取决于门控标准；不隐藏拒绝样本 |
| [Q20 主结果](quat-qft-sim/results/q20_350m_2b_pretrain.json) | Hybrid test PPL **15.725**、BPB **0.94417**，其 eval 记录模型约 353M、上下文 2048 | 是已保存训练结果，不是本次复训；不要与 byte-LM/BPE-8k PPL 直接横比 |
| [Qwen4 v0.2 阶梯](qwen4-hyperstream/verification_artifacts/qwen4_35b_quantum_v2_upgrade_report.json) | A 冷启动 **2.747**、B 预热 **4.160**、C 预热+MTP **7.229 tok/s**，D mass-cutoff **5.988**；C 接受率 **91.67%** | 属于特定短提示/配置的记录，不能说所有提示或所有生成长度都有同等加速，也不是整体问答质量指标 |
| [Foundations 早期验证](das-distinction-foundations/verification_report.json) | Lean 审计字段为 **67**；后续源码审计入口已有 **242** 条查询 | 需要带阶段引用；源文件查询数不能替代当前构建和独立内核检查 |

### 8.3 历史审计与后续修订要一起看

- [2026-12-04 交叉审计](d_manhua_cross_validation_audit.md) 是历史取证，不能直接用其 A/B/C/D 分类评价全部现有代码，更不能覆盖后来创建的项目。
- [v1.4 修订报告](DAS-AGI/reports/audited_v14_20261204/ZERO_GAP_V14_REPORT.md) 记录了 H2Q 编码/长度、量子光锥、相对截断率、fast-weight 范数等修订；当前 [H2Q README](H2Q-Transformer/README.md) 也已改变相应说明。这里仅建立修订链，不把修订报告的 PASS 当作本次复验。
- [QFT README](quat-qft-sim/README.md) 同时保留原始问题、Dicke 组合撤回/修订及后续补充；先确认所在阶段，避免把前后版本的结论拼接。
- [旧模块清单](DAS-AGI/MODULE_INVENTORY.md) 主要反映 2026-12-02 的基线；后期 qsystem/LLM/跨项目系统需要结合本指南补充。

### 8.4 同名、近名与重复 PDF

本次对以下 PDF 计算 SHA-256，只判断字节相同与否，不判断哪一份科学结论更正确：

- [根目录 QEC PDF](quat_qec_sim_report.pdf) 与 [下划线工作副本 PDF](quat_qec_sim/report/report.pdf) **相同**。
- 上述 PDF 与 [连字符正式项目 PDF](quat-qec-sim/report/report.pdf) **不同**。
- [根目录 QFT PDF](quat_qft_report.pdf) 与 [QFT 项目 Volume I](quat-qft-sim/report/report.pdf) **不同**。
- 根目录 QFT PDF 也不应被当作 [Phase VI 报告](quat-qft-sim/report/phase6_quatso4_v2_350m_report.pdf)。哈希留存在 [交付核验](local_resource_guide/verification.json)。

因此：优先从目标项目 README 指向的报告进入；根目录副本只作历史参考。不删除、不合并、不覆盖任何旧报告或源码副本。

### 8.5 需要持续警惕的解释边界

1. **精确编码不等于普适复杂度下降**：Gaussian、Clifford、Dicke 和稀疏 Pauli 各有初态、门集、观测与截断前提。
2. **定理不等于应用级证明**：证明查询、无 sorry、自述“双审计”与实际浮点代码、模型泛化、服务器存活不是同一个对象。
3. **小样本成功不等于普适能力**：工具任务、有限真值表、有限种子、短提示吞吐、正交 anchor 上的稳定性都有局部适用范围。
4. **多种吞吐不可混比**：gates/s、states/s、teacher-forced token throughput、自回归 tok/s、批处理吞吐与端到端响应不同。
5. **云端费用不是本地指南的当前事实**：历史配额、赠金和资源空闲量不在此次核验范围内。
6. **报告缺少同目录原始数据不等于数据不存在**：如 Node12 的主数据位于 Quantum-Advantage/Qwen4。先沿跨项目链接查找，再判断缺口。

### 8.6 数据格式与本指南核验

- 已核对全部 7,109 条索引的路径与快照元数据、CSV 列结构、指南/目录的本地链接、PDF 文件头及选定副本哈希；这些检查不证明实验数值正确。
- 对指南链接的 JSON 做了严格语法检查。[Q2 格点结果](quat-qft-sim/results/q2_lgt.json) 含非标准 JSON 数值 `NaN`（例如 `chi(3,3)` 字段），标准 `JSON.parse` 会拒绝读取。它是既有归档的格式问题，已在核验记录中单列；本次未替换为零、空值或修改原始文件。后续导入数据时应明确缺失/非有限值语义，并在派生副本中处理。
- 离线页面已在浏览器实测：总数、分页、Q20/Node12 检索、项目/类型/来源筛选、中文关键词、无匹配状态、重置和本地链接均通过；页面不加载外部网络资源。
- 本指南生成的统计/核验 JSON 与资源索引是导航产物，不应并入科学实验成功率。

## 9. 后续维护

- 新增功能时同步补充：功能定义、源码入口、配置/依赖、数据、最小测试、实验输出、报告、限制。
- 新增实验用稳定编号/目录记录，不以“最新”“最终”替代版本；记录提交号与本地修改。
- 新报告保留负对照、拒绝结果、种子、时间口径和硬件；README 只做摘要，原始指标放 JSON/CSV/TSV。
- 将第三方源码、自动生成电路、私有运行状态与原创功能目录分开。不要把凭据或聊天轨迹放进可分享索引。
- 本指南为静态快照，不自动监视磁盘；目录改变后需重新盘点、重建索引、验证链接。可以整套移动本指南和相邻资源，但不能单独搬走索引目录后期待相对链接仍有效。
- 两个仓库的提交信息读取被 Git 所有权检查阻止，见 [projects.csv](local_resource_guide/projects.csv)。本次未添加 safe.directory、未变更系统执行策略、未改现有项目源码。
- 提交号只是可读取仓库的 HEAD 定位信息；没有据此认定工作树干净，文件索引反映的是磁盘现状。

---

**交付定位**：这是一份覆盖本地可见资源的导航与分析指南，不是新的实验报告或独立科学认证。最可靠的用法是由它定位对应版本的代码、输入、结果与论证，再围绕具体结论组织复验。
