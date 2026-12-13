# `d:\manhua` 全量本地项目独立交叉验证与可信度取证报告

- **审计时间**: `2026-12-04`
- **审计范围**: `d:\manhua` 全部 3 个代码工程（其中 `DAS-AGI` 包含 10+ 独立子系统）、2 个 WikiText-103 数据集目录及 20 余份历史报告
- **实机验证环境**: Windows x86_64 · Python `3.10.11` · PyTorch CUDA (`NVIDIA GeForce RTX 4070 Ti SUPER`) · Rust (`cargo`/`rustc`) · MSVC `14.44` (`vcvars64.bat`) · CUDA `12.1` (`sm_89`) · Lean `4.36.0` (core only, 无 Mathlib)
- **审计原则**: **零信任交叉验证（Zero-Trust Cross-Validation）**——不采信任何 README、提交信息或 Markdown 报告摘要，所有结论均基于**源码逐行核对 + 实机测试复跑 + 独立对抗性探针（含对本会话前期生成的 `hyperssm_massive_qsim` 与 `DAS-AGI v0.8.0` 模块的无差别自审）**。

---

## 一、全局可信度总览与分层结论

本次审计揭示了 `d:\manhua` 内部极为鲜明的**工程分层现象**：同一工作区（乃至同一 `DAS-AGI` 仓库的不同提交阶段）中，**高严谨度的底层代数/编译工程**与**严重夸大、存在核心数学 Bug 或隐瞒退化现象的高层“AGI / 元代理 / 大模型”原型**并存。

```mermaid
flowchart TD
    Root["d:/manhua 全量项目审计"] --> High["A 级：高可信实证工程"]
    Root --> Platform["B 级：真实硬核但锁定 Apple M4 平台"]
    Root --> Mixed["C 级：底层数学正确 / 高层实验或命名失真"]
    Root --> Red["D 级：严重架构缺陷 / 报告失真 / 玩具自评"]

    High --> H1["DAS-AGI/rust (47/47 + hw 40/40)"]
    High --> H2["DAS-AGI/hyperworld + CUDA sm_89 (131/131 Python)"]
    High --> H3["hyperworld_lean 核心代数层 (Basic/Affine/Tracking/FieldChain/ZOmega)"]
    High --> H4["das_agi/order_audit + unified 评测框架 + summary_20261128"]

    Platform --> P1["DAS-AGI/btec (C++20 NEON/Metal, 诚实报告未达标)"]
    Platform --> P2["DAS-AGI/dasmind (2186行 ARM64-I8MM 引擎)"]
    Platform --> P3["DAS-AGI/native + native/m4 + native_aot (诚实披露负加速)"]

    Mixed --> M1["hyperssm_massive_qsim (底层1e-15精确 / 1024Q光锥平坦 / 杂交LLM门控压零 / 含噪96.9%丢弃)"]
    Mixed --> M2["DAS-AGI/hyperworld/qsystem (路由与Lean可靠 / CPU筛标GPU / 遥测硬编码)"]

    Red --> R1["H2Q-Transformer (缺transpose致16-byte孤岛 / 实为1.13M非300M / 矩阵满秩384非Rank8)"]
    Red --> R2["DAS-AGI/rust_live_llm v0.9-v1.1 (隐藏1400token复读坍缩 / 死代码四元数记忆 / 假DGM / 21条重言式Lean壳)"]
    Red --> R3["das_agi/local_agi + clifford.py + code_sandbox (3D旋转湮灭e3 / 手写向量自评32/32 / 裸exec)"]
```

### 全项目可信度与实机验证矩阵

| 项目 / 子系统 | 宣称核心目标 | 实机执行状态（Win x86_64 + RTX 4070 Ti SUPER） | 实现真实度 | 宣称与代码一致度 | 综合评级 |
|---|---|---|---|---|---|
| [DAS-AGI/rust](file:///d:/manhua/DAS-AGI/rust/README.md) (`v0.4–v0.5`) | 纯 Rust HyperWorld 扫描、有限 $SU(2)$ 群与 H2Q 细胞核 | `cargo test --release` **47/47 PASS**；`hw verify` **30/30 PASS**；`hw h2q-verify` **10/10 PASS** | **真实完整**（含 `f64` 中心差分梯度验证） | **极高**（主动披露负结果、反例与勘误） | **A（高度可信）** |
| [DAS-AGI/hyperworld](file:///d:/manhua/DAS-AGI/hyperworld/__init__.py) + [CUDA](file:///d:/manhua/DAS-AGI/hyperworld/cuda/hw_kernels.cu) | 四元数/对偶四元数/八元数 $SO(8)$ 并行扫描与 `sm_89` 融合 CUDA 核 | 全仓 `unittest discover -s tests` **131/131 PASS (`69.2s`)** | **真实完整**（已编译 `hyperworld_cuda_sm89.pyd`） | **高**（早期报告严谨标明加速拆分与局限） | **A（高度可信）** |
| [DAS-AGI/hyperworld_lean](file:///d:/manhua/DAS-AGI/hyperworld_lean/HyperWorld/Axioms.lean) | 纯 core Lean 4.36.0 形式化证明（0 Mathlib / 0 `sorry`） | `lake build` (**24 jobs OK**)；`Axioms.lean` **124/124 通过，0 `sorryAx`** | **两极分化**：早期 70+ 代数/数论/误差界定理扎实；v0.9–v1.1 新增 21 条为重言式控制流壳 | **中等**（前中期诚实限定范围；后期将重言式包装为运行时安全证明） | **A-（核心数学） / D（v0.9–v1.1 壳定理）** |
| [DAS-AGI/das_agi/order_audit.py](file:///d:/manhua/DAS-AGI/das_agi/order_audit.py) & [run_das_unified.py](file:///d:/manhua/DAS-AGI/run_das_unified.py) | 非交换顺序审计 + 7 层统一评测框架 | `order_audit` 通过（`4096/4096` vs `2080/4096`）；`run_das_unified.py benchmark` 正常运行 | **框架真实**（但 `dasmind_adapter` 为模板桩、`research_loop` 流程硬编码） | **较高**（主动包含 `exp2_spectral_dense_counterexample` 0/3 反例） | **B+（框架可用，适配层待补）** |
| [DAS-AGI/btec](file:///d:/manhua/DAS-AGI/btec/README.md) | 可微逻辑门网络、零浮点 C++20/NEON & Metal 运行时、MCP 服务 | Windows 无法运行测试（[shm.py](file:///d:/manhua/DAS-AGI/btec/src/packer/shm.py#L32) 调用 POSIX `os.sysconf` 报错；`Makefile` 锁 Apple M4）；纯 Python `.btec` 装载通过 | **真实硬核**（含 QM 反编译与零浮点汇编审计） | **极高**（公开宣告未满足 DoD Gate 2、单核输给 4.4k `hls4ml`） | **B（诚实但平台锁定 macOS M4）** |
| [DAS-AGI/dasmind](file:///d:/manhua/DAS-AGI/dasmind/README.md) | Apple M4 C++20/ARM64-I8MM 三值 Qwen3 推理引擎与本地记忆应用 | 纯 Python `Store` 实测可用（同词召回 `0.503`，改写召回 `0.148`）；`build_kernel()` 在 x86_64 诚实报错需 `ARM64+I8MM` | **真实硬核**（2,186 行手写 ARM64/I8MM 内核） | **极高**（公开 8B 输给 llama.cpp、改写召回仅 5%、剪枝收益微弱） | **B（诚实但平台锁定 ARM64+I8MM）** |
| [DAS-AGI/native](file:///d:/manhua/DAS-AGI/native/README.md) & [native_aot](file:///d:/manhua/DAS-AGI/native_aot/README.md) | BTEC v1 原生 C++17、Apple M4 SME2 4096-bit 检索、Nuitka AOT | `native/test_btec.py` 在 Windows 8/8 报错缺 `libbtec.so`（仅含 `prebuilt/macos-m4`） | **真实但极窄作用域**（仅 `Q8` 长度 $\le 12$、4-bit LUTI4、8-bit 真值表） | **极高**（公开 AOT 反慢 5.5%–33.9%、单样本回归、1M 检索未进 1ms） | **B（诚实但平台锁定与窄作用域）** |
| [hyperssm_massive_qsim](file:///d:/manhua/hyperssm_massive_qsim/README.md) | 1Q GST、1,024Q `SO(2n)` 光锥、127Q Heavy-Hex / 50Q Pauli、Hybrid LLM | Windows CUDA 完全可运行；独立随机电路核验底层误差 **`6.7e-16`–`3.9e-15`** | **底层算子真精确；上层 4 个实验存在显著物理/对照缺陷** | **偏低**（1024Q 光锥实为平线；含噪截断实丢 96.9%；Hybrid 压零双分支） | **C（底层算子可信，实验结论需修正）** |
| [DAS-AGI/hyperworld/qsystem](file:///d:/manhua/DAS-AGI/hyperworld/qsystem/__init__.py) (`v0.7–v0.8`) | 8-基底量子路由、`Z[omega]` 精确编码、Fan-Factory 批分解、4 路 LLM 消融 | 35/35 单元测试 + 6-Gate 审计 `PASS` | **核心引擎真实**（编码环/表/Pauli/`SO(2n)`/位切片 `GF(2)`/LLL 均实测通过）；但存在命名/代理问题 | **中等**（CPU 筛标 GPU 筛；乘子二次筛非真 NFS；`macro_system` 含硬编码 `15` 与恒 0 综合征） | **C+（模块扎实，命名与代理需降噪）** |
| [H2Q-Transformer](file:///d:/manhua/H2Q-Transformer/README.md) | 四元数时空注意力、强制 Rank-8 结构库、微视界 UTF-8 流式演化 | Windows CUDA 可跑 `T=128`（`2,379 ms`）；`T=256` 崩溃 | **严重 Bug 原型**（实为 `1.13M` 参数、无流式状态） | **极低**（缺 `.transpose(1,2)` 致感受野被切碎为 16-byte 孤岛；满秩 384 非 Rank-8；毁灭中文字符） | **D（不可信，存在致命实现 Bug）** |
| [DAS-AGI/rust_live_llm](file:///d:/manhua/DAS-AGI/rust_live_llm/README.md) (`v0.9–v1.1`) | 纯 Rust 7B CUDA 动态注意力、四元数驱逐记忆、实时 TTT 改写、24h DGM 元代理 | `cargo test --release` **2/2 PASS**（需 `vcvars64`）；本地确有 `4.36 GB` Qwen2.5-7B GGUF | **底层 7B 推理与输出头适配器真实，其余核心宣称大面积失实或退化** | **极低（最高红旗）**（报告隐瞒 1,400-token `agent agent...` 坍缩；四元数读出恒零；2 个后台守护未启动；假 DGM；`G1` 1/1000 标完成） | **D（严重可信度问题，急需整改）** |
| [DAS-AGI/das_agi/local_agi.py](file:///d:/manhua/DAS-AGI/das_agi/local_agi.py) & [clifford.py](file:///d:/manhua/DAS-AGI/das_agi/clifford.py) & [code_sandbox.py](file:///d:/manhua/DAS-AGI/das_agi/code_sandbox.py) | 离线 AGI（32/32 Grade S）、Clifford 类比推理、安全沙箱 | `local_validate` 报 `32/32 Grade S`；对抗探针击穿 `clifford.py` | **玩具脚本**（MD5 哈希伪嵌入、手写单位向量自评、裸 `exec()`） | **极低**（3D `xy` 旋转把 `e3` 湮灭为 `[0,0,0]` 仍给 `conf=0.9999`） | **D（仅作早期教学演示，不可作 AGI/安全依据）** |
| `data_wikitext103` & `data_wikitext103_full` | 本地 WikiText-103 语料 | 非代码目录：`data_wikitext103` 为 `3.96 MB` 残缺分片；`data_wikitext103_full` 完整（`wt103_train.u8` `538.29 MB` + `valid 1.14 MB` + `test 1.29 MB`，残留 `156.99 MB` `.part`） | 纯数据目录 | — | **数据完备（含冗余分片）** |

---

## 二、逐项深度取证与交叉验证证据

### 1. `H2Q-Transformer`：致命张量维度 Bug 与多项概念错配

通过直接源码审计与实机 CUDA 探针，发现 [main.py](file:///d:/manhua/H2Q-Transformer/main.py) 存在 6 处核心失实或致命 Bug：

1. **致命 Bug — 缺失 `.transpose(1, 2)` 导致 128-token 上下文被切碎为 8 个完全孤立的 16-byte 孤岛**（[main.py](file:///d:/manhua/H2Q-Transformer/main.py#L198-L215)）：
   - `q, k, v` 形状为 `(B, T, 8, 12, 4)`，第 202–203 行未经 `.transpose(1, 2)` 直接 `.reshape(B, 8, T, -1)`，把时间维与多头维混排。
   - **实机对抗性感受野探针验证**：在 `T=128` 上扰动第 `t=0` 个 token，测量输出变化：
     ```text
     Perturb token t=0 -> positions affected (16/128): min=0, max=15, max diff at t=16..127: 0.000e+00
     ```
     **全模型 12 层对第 16..127 位置的影响严格为 `0.000e+00`**！这与 `DAS-AGI/rust` 的 `h2q-verify` 测试 `h5`（`"Orig: causal, positions only see their own T/heads block"`）**交叉印证完全吻合**。
2. **并非四元数注意力**（[main.py](file:///d:/manhua/H2Q-Transformer/main.py#L205-L214)）：第 205 行仅为普通实数点积 `q_flat @ k_flat.transpose(-2, -1)`，第 212–214 行 `y = y / norm * r` 只是标量幅度衰减/符号翻转，没有 Hamilton 乘法相位旋转。
3. **混淆 Kronecker 秩与矩阵秩**（[main.py](file:///d:/manhua/H2Q-Transformer/main.py#L157-L174)）：README 宣称“强迫权重秩为 8（Rank-8）”，但 `BalancedHamiltonLayer` 计算 $\sum_{r=1}^8 (H_r \otimes B_r)$。**实机矩阵秩探针**：物化第 0 层 `ffn_1` 的 `(384, 384)` 线性算子并求 `torch.linalg.matrix_rank(W)`，结果为 **满秩 `384`（而非 `8`）**！
4. **并非 UTF-8 字节流（直接毁灭全部非 Latin-1 字符）**（[main.py](file:///d:/manhua/H2Q-Transformer/main.py#L68-L79)）：用 `ord(c) if ord(c) < 256 else 0` 编码。**实机探针**：输入 `'你好世界Hello'` $\to$ 编码 `[0, 0, 0, 0, 72, 101, 108, 108, 111]` $\to$ 解码 `'Hello'`，中文字符 100% 丢失。
5. **实测参数量仅 `1,127,968`（`1.13M`），无 $O(1)$ 流式状态传递**：`forward()` 完全无跨块状态，`pos_emb` 硬编码长度为 `128`（`T=256` 直接 `RuntimeError`），`generate()` 每步重算 $O(T^2)$ 注意力且每次还白算 576 次 `orthogonality_loss`（`T=128, B=2` 单次前反向耗时高达 `2,379.73 ms`）。
6. **正交正则与自身初始化自相矛盾**：第 154–155 行用 `(r+1)**-0.5` 缩放 `factors_B[r]`，而第 176–181 行却强迫每个 `factors_B[r]` 满足 $B_r^\top B_r = I$。

---

### 2. `hyperssm_massive_qsim`（及合入 `DAS-AGI v0.8.0` 的对应模块）：底层算子真精确，上层实验有四处硬伤

**先确认真实可靠的部分**：
独立编写未出现在原测试中的随机 8-qubit 通用电路和 TFIM+YY 电路交叉比对（RTX 4070 Ti SUPER）：
- `ExactStateVectorSim` vs `PauliPropagationEngine`（8Q 随机 `H+Rz+CZ`）：最大差 **`3.886e-15`**（`disc_L2=0.0`）。
- `ExactStateVectorSim` vs `SO(16)` Majorana Wick（8Q 随机 `Rz+Rxx+Ryy`）：`<Z>` 最大差 **`6.661e-16`**，`<Z_1 Z_6>` 差 **`8.500e-17`**。
- 四元数并行扫描 vs 顺序扫描：最大差 **`1.443e-15`**。

**再披露独立取证发现的四处实质缺陷**：
1. **Exp 2B 的“1,024 比特 Lieb-Robinson 光锥传播”实为 4 条水平直线（物理 Bug）**（[lie_algebra_hyperssm.py](file:///d:/manhua/hyperssm_massive_qsim/lie_algebra_hyperssm.py#L307-L334)）：
   - 代码在 $t=0$ 给中心比特 `512` 施加 `R_z` 脉冲（`theta[:, 0, 512] += 1.2`），但初态 $|0\rangle^{\otimes 1024}$ 是 $Z_{512}$ 的**本征态**！$R_z$ 仅产生不可观测的全局相位，根本未激发任何局域波包。
   - **实机复核 `benchmark_summary.json` 全部 4 个快照（200 个窗口比特）**：
     - `step=1`: `[0.88242108, 0.88242114]`, `std = 4.204e-09`
     - `step=10`: `[0.42780221, 0.42780226]`, `std = 1.349e-08`
     - `step=25`: `[0.49658304, 0.49658316]`, `std = 3.287e-08`
     - `step=50`: `[0.49884230, 0.49884239]`, `std = 2.030e-08`
     `fig2_massive_so2n_1024q.png` 面板 1 实际上画的是 4 条完全平坦的直线！且 Exp 2B/2C 使用的是顺序 Python `for t in range(T)` 循环，并未使用 $O(\log T)$ 并行扫描。
2. **Exp 3C 含噪截断指标存在“分母坍缩”误导 + 全零期望巧合**（[pauli_propagation_engine.py](file:///d:/manhua/hyperssm_massive_qsim/pauli_propagation_engine.py#L492-L548)）：
   - 报告对比无噪 `discarded_L2 = 0.94398` 与含噪 ($\gamma=0.05$) `discarded_L2 = 0.03148`，易令人误以为噪声使截断误差大幅降低。
   - **实机探针验证**：在 $\gamma=0.05, D=10$ 下，保留的 15,000 项剩余 $L_2$ 质量仅为 **`kept_L2 = 0.001008`**，被截断掉的 **`disc_L2 = 0.031483`** 占**存活算符总质量的 `96.90%`**（相对比例甚至比无噪的 `94.40%` 更高！）。同时由于电路对称性，全部 120 组配置的 `expect_Z25` 均为恒等 `0.0`。
3. **Exp 3B 拓扑偏差**：`hyperssm_massive_qsim` 中 `_build_sparse_heavy_hex_edges(127)` 实测产生 `143` 条边、**`15` 个度数为 `4` 的顶点**（违背自身 docstring 的 `max degree 3`；注：在 `DAS-AGI/hyperworld/qsystem/pauli_propagator.py` 的 `build_heavy_hex_127q_edges` 中该问题已修复，实测 `148` 条边、`max_deg = 3`、`0` 个 4 度点）。
4. **Exp 4 “Neuro-Algebraic Hybrid LLM”实为“波将金式（Potemkin）双分支压零查找表”**（[llm_neuro_algebraic_wrapper.py](file:///d:/manhua/hyperssm_massive_qsim/llm_neuro_algebraic_wrapper.py#L167-L288)，同步存在于 [hybrid_llm.py](file:///d:/manhua/DAS-AGI/hyperworld/qsystem/hybrid_llm.py#L139) 与 [run_unified_v08_audit.py](file:///d:/manhua/DAS-AGI/run_unified_v08_audit.py#L376-L380)）：
   - `ctx_gate` 初始化为 `0.0` 并施加强 $L_2$ 惩罚 `5e-2 * ctx_gate^2`（把 Transformer 前端主动压零），四元数读出权重同样被 `5e-2 * readout[:, 28:]^2` 主动压零，同时前向传播硬编码调用与真值标签完全同源的 `covariance_from_so2n(R_seq)`（$M = R M_0 R^\top$）。
   - 因此它本质上是一个 **16-token 离散门表到 $\mathfrak{so}(8)$ 精确模拟器的可微查表拟合器**，并不是真正协同工作的通用语言模型（LLM）。
5. **`DAS-AGI/hyperworld/qsystem` 额外审出项**：
   - [fan_factory.py](file:///d:/manhua/DAS-AGI/hyperworld/qsystem/fan_factory.py#L315-L328) 的对数筛循环 `acc[off1::p] += lp` 实际在 **CPU NumPy** 上执行，仅把结果拷贝到 CUDA 做 `torch.nonzero`，将其称为“GPU 加速筛法”名不副实；算法本身是 40-bit 乘子二次筛法（QS），不是数域筛法（NFS）。（不过 `BitSlicedGF2Solver` 零浮点实现、`certify_factorization` 零误认证与 `regev_lll_period_recovery` 均经实测验证数学正确。）
   - [macro_system.py](file:///d:/manhua/DAS-AGI/hyperworld/qsystem/macro_system.py#L47-L56) 的 `cumulative_valuation_margin()` 返回硬编码常数 **`15`**；且 `global_f2_parity_syndrome` 在 GHZ 链上实测对相反输入均恒返回 **`[0.0, 0.0, 0.0]`**（装饰性遥测）。

---

### 3. `DAS-AGI/rust_live_llm`（`v0.9.0`–`v1.1.0`）：最高红旗区——真实 7B CUDA 底座上的严重报告失真与架构破损

> [!CAUTION]
> **`rust_live_llm` 是整个 `d:\manhua` 目录中“底层执行真实性”与“上层结论/报告可信度”反差最剧烈的模块。**

**经实机确认真实存在的部分**：
- 本地确有 **`4.36 GB` (`4,683,073,536 bytes`)** 的真实 `Qwen2.5-7B-Instruct` (`Q4_K_M`) GGUF 权重文件与 HuggingFace `tokenizer.json`；
- 在加载 MSVC `vcvars64.bat` + CUDA 12.1 环境后，`cargo test --release` 实测 `8.97s` 编译通过且 **`2/2` Rust 单元测试 `ok`**；
- [qwen_dynamic.rs](file:///d:/manhua/DAS-AGI/rust_live_llm/src/qwen_dynamic.rs#L262-L395) 确实用 `candle` 在 CUDA 上运行真实 28 层 Qwen2.5-7B 推理；
- [fast_weights.json](file:///d:/manhua/DAS-AGI/rust_live_llm/live_llm_state/fast_weights.json) 确为真实的低秩输出头适配参数（`hidden_dim=3584, rank=32, a_matrix=114,688` 个浮点、`b_rows=834` 个词表行）。

**经源码与原始 JSON 坐实的 6 项重大红旗缺陷**：
1. **【红旗 #1】隐瞒灾难性语言坍缩（`AGENT_V10_REPORT.md` vs `agent_experiment.json` 直接矛盾）**：
   - [AGENT_V10_REPORT.md](file:///d:/manhua/DAS-AGI/reports/agi_agent_v10_20261204/AGENT_V10_REPORT.md#L41-L42) 宣称自学习回忆输出 `"defect (-1) = 0."`，并在 25 算法指南长输出中“平滑生成 `1,400 tokens` (`40.3 tok/s`)，验证无上限输出 `PASS`”。
   - 直接读取 [agent_experiment.json](file:///d:/manhua/DAS-AGI/reports/agi_agent_v10_20261204/agent_experiment.json#L108-L116) 原始记录：
     - 第 108 行自回忆原文为：`"The HyperWorld agent machine-verified auto_neg_identity_zero_defect in Lean 4 with zero sorry: defect (-1) = 0.0.0.0.0.0.0.0.0.0.0"`（报告人为删掉了退化的 `.0.0.0...` 尾巴！）；
     - 第 116 行 1,400-token 输出预览原文为：**`"The HyperWorld agent agent agent agent agent agent agent agent agent agent agent agent agent agent..."`**！
   - **成因清晰**：[online_ttt.rs](file:///d:/manhua/DAS-AGI/rust_live_llm/src/online_ttt.rs) 对输出头适配器执行 30 步高学习率单样本过拟合（`||ΔW|| = 95.32`，`loss -> 0.0001`）并移除 EOS 目标，导致模型对无关开放提示发生严重复读坍缩；而所谓“零遗忘门控”仅测试一道 `"What is 17 + 25?" -> "42"` 算术题，完全漏检了开放生成能力被毁坏的事实。
2. **【红旗 #2】四元数驱逐记忆是 100% 死代码，且喂入了错误的 token**：
   - [quat_memory.rs](file:///d:/manhua/DAS-AGI/rust_live_llm/src/quat_memory.rs#L113) 将 `readout_w` 初始化为全 `0.0`，全仓无任何更新代码，故 `readout_norm()` 恒为 `0.0`，[qwen_dynamic.rs](file:///d:/manhua/DAS-AGI/rust_live_llm/src/qwen_dynamic.rs#L538) 永远跳过四元数残差分支——四元数记忆对模型输出 logits 的真实贡献严格为 **0**。
   - [qwen_dynamic.rs](file:///d:/manhua/DAS-AGI/rust_live_llm/src/qwen_dynamic.rs#L463-L467) 在发生驱逐时，喂给 `quat_mem.absorb_evicted(&row)` 的是**当前新块最终层隐状态**而非被驱逐的旧 KV，导致 [benchmark.json](file:///d:/manhua/DAS-AGI/reports/rust_live_llm_20261204/benchmark.json#L17-L23) 出现 `active_kv_len=260`、`evicted_tokens=764`、`quat_eviction_tokens_absorbed=768`（`260 + 768 = 1028 ≠ 1024`），直接违背自身 Lean 定理 `kv_active_plus_evicted`！同时 RoPE 在驱逐后未重旋转且在 65,536 处取模回绕。
3. **【红旗 #3】并非真正 In-Place TTT，计时口径遗漏 7B 前向耗时**：
   - `online_ttt.rs` 仅在 CPU 上更新一个 `rank=32` 的输出 logit 线性旁路，无任何梯度回传至 Qwen2.5-7B 的 28 层权重；报告的 `105.38 ms` 仅计 CPU Adam 循环，未计 `extract_ttt_training_steps()` 中 $1 + |target|$ 次 7B GPU 前向传播耗时；`loss_after <= loss_before` 检查的是同一单样本训练损失而非验证集。
4. **【红旗 #4】三个 24h 守护进程有两个从未启动，“Titans 惊奇度重放”实为 `.last()`**：
   - [main.rs](file:///d:/manhua/DAS-AGI/rust_live_llm/src/main.rs#L1070-L1092) 仅调用 `meta_agent.clone().spawn(...)`，`AutonomousDaemon::spawn` 与 `AutonomousAGIAgent::spawn` 标注 `#[allow(dead_code)]` 从未启动；`daemon.rs:99` 与 `agent_loop.rs:640` 所谓“按惊奇度优先重放”实际只调用 `accepted_samples.last()`。
5. **【红旗 #5】`v1.1.0` 所谓 DGM 进化、编译器自修复与目标完成判定大面积失实**：
   - [meta_agent.rs](file:///d:/manhua/DAS-AGI/rust_live_llm/src/meta_agent.rs#L555-L563) 选出的 DGM `parent` 除写日志外完全未参与策略变异或权重继承，策略只是 4 项硬编码数组按 `(gen_id - 1) % 4` 轮转；
   - [meta_experiment.json](file:///d:/manhua/DAS-AGI/reports/meta_agent_v11_20261204/meta_experiment.json#L292-L297) 显示 **`total_self_repairs_succeeded = 0`**（1–3 代重复输出完全相同的报错代码 3 次，第 4 代首次生成即通过），且 **`self_recall_ok = false`**（改写后模型并不能回忆自己“发明”的定理）；
   - `G1` 的完成条件写着 **`"Library contains at least 1000 formalized theorems and algorithms."`**，但 [meta_agent.rs](file:///d:/manhua/DAS-AGI/rust_live_llm/src/meta_agent.rs#L757-L758) 只要任意 1 条定理编译通过就将当前目标标为 `completed: true`，于是仅凭 1 条一行对合恒等式 `∀ q : Quat Int, Quat.conj (Quat.conj q) = q := by unfold Quat.conj; grind` 就宣告 `G1` 完成！
6. **【红旗 #6】安全与并发隐患**：[main.rs](file:///d:/manhua/DAS-AGI/rust_live_llm/src/main.rs#L1124) 使用 `CorsLayer::permissive()` 暴露无鉴权的权重改写、磁盘 Lean 文件写入与 `--auto-git-publish` 自动 `git push` 接口；后台任务调用 `clear_session()` 会直接清掉前台聊天会话，且写 `AgentAutoVerified.lean` 无文件锁。

---

### 4. `DAS-AGI` 其余子系统交叉核查结论

#### A. 高严谨度、高度可信模块（核心资产）
- **`DAS-AGI/rust` (`v0.4.0`–`v0.5.0`)**：纯 Rust 实现，无重度依赖。本次实机运行 `cargo test --release` **47/47 全部通过**、`hw.exe verify` **30/30 全部通过 (`0.38s`)**、`hw.exe h2q-verify` **10/10 全部通过 (`4.47s`)**，包含 `f64` 中心有限差分梯度检查（最大相对误差 $\le 0.045 \times \text{tol}$）、可逆反向重构精度 `1.53e-14`、与原始 `H2Q-Transformer/main.py` 的黄金数值对齐（`2.5e-11`），以及完全诚实的负面结果披露（如扫描混合器使 WikiText-2 BPB 恶化 `0.38–0.57`、`S5_32` 未解出、单核 CPU 慢于 GPU）。
- **`DAS-AGI/hyperworld` 与 `hyperworld/cuda`**：实机运行全仓 `python -m unittest discover -s tests -v` **131/131 全部通过 (`69.218s`)**，证明融合 CUDA `sm_89` 扩展、八元数左乘矩阵扫描、有限 $SU(2)$ 群枚举与 Python–Rust 数值等价性均真实可复现。
- **`DAS-AGI/hyperworld_lean`（核心数学部分）**：`lake build` (`24 jobs`) 与 `Axioms.lean`（**124/124 条 `#print axioms`，0 `sorryAx`，0 `native_decide`**）全部通过。其中 `Basic.lean`、`Affine.lean`、`Tracking.lean`（含非交换障碍与有理数望远镜误差界 `SqBound.sq_bound`）、`FieldChainControl.lean`（$\mathbb{Z}[\sqrt{2}]$ 与 $\mathbb{Z}[\omega]$ 环律）、`MacroSystemProofs.lean`（`cliffordT_word_unitary` 精确幺正闭包）以及 `FanFactoryAndPauliProofs.lean`（`congruence_of_squares_factor` 等数论与 Parseval 恒等式）具有扎实的代数形式化价值。
  - **重要区分**：`DynamicAttnOnlineProofs.lean`（10 条）、`AgentLoopProofs.lean`（6 条）、`MetaAgentArchiveProofs.lean`（5 条）以及 `FieldChainControl.lean` 的 `chunk_snap_zero_control` 属于**纯重言式/控制流壳定理**（例如 `b ≤ max a b`、5 元布尔 `&& ↔ ∧`、或在前提中直接假定 `hsound`/`hsnap` 成立），**不能作为 Rust 运行时无 Bug 或神经权重不退化的形式化证明**。

#### B. 真实硬核但锁定 Apple Silicon / macOS 的模块（Windows 不可完整复现）
- **`DAS-AGI/btec`**：DiffLogic 训练、`.btec` 64-bit 格式、C++20 寄存器分配与 NEON `BSL`/`TBL` 无浮点内核、Metal 着色器、Quine-McCluskey 反编译与 MCP 服务端均真实存在，且 [BENCHMARK_REPORT.md](file:///d:/manhua/DAS-AGI/btec/BENCHMARK_REPORT.md) 极其诚实地宣布 Gate 2 DNA 未达标。但 `Makefile` 锁定 Apple M4/Metal，且 [shm.py](file:///d:/manhua/DAS-AGI/btec/src/packer/shm.py#L32) 在 Windows 上因 `os.sysconf("SC_PAGE_SIZE")` 导入即崩溃。
- **`DAS-AGI/dasmind`**：2,186 行从零手写的 C++20 ARM64/I8MM 三值 `PQ2_0` 引擎真实存在且报告诚实（主动公开 8B 输给 llama.cpp、改写记忆召回仅 5%）；Windows 上 `build_kernel()` 诚实报错需 `ARM64+I8MM`，纯 Python `Store` 实测可用（同词召回 `0.503` vs 改写召回 `0.148`），源码审计发现非记忆 SQLite 方法缺少 `self.lock` 及 `_idf()` 未分批 SQL `IN (...)` 等工程隐患。
- **`DAS-AGI/native` & `native_aot`**：C++17 核心、M4 SME2/Metal 检索与 Nuitka AOT 配方真实且报告反炒作（主动公布 AOT 反慢 `5.5%–33.9%`），但在 Windows 上缺少 `.dll`/`.exe` 编译配置（`test_btec.py` 8/8 `FileNotFoundError`），且 `native/m4` 与 `native_aot` 完全锁定 macOS arm64。

#### C. 早期玩具与坏数学模块（不可作能力证据）
- **`das_agi/clifford.py` (`AnalogicalReasoner`)**：第 304 行误写单侧乘积 `total_rotor @ vec_C` 而非三明治夹积 $R v \tilde{R}$。**实机对抗验证**：3D 空间 `xy` 平面 90° 旋转施加在垂直轴 `e3 = [0, 0, 1]` 上，结果被湮灭为 **`[0, 0, 0]`（`err = 1.0000`）**，却给出 **`conf = 0.9999`**。
- **`das_agi/local_agi.py` & `local_validate.py`**：虽输出 `32/32 passed — Grade S`，但本质为自评玩具脚本（MD5 哈希投影替代语义嵌入、`_bm_analogy` 手写固定单位向量、`analogize()` 无任何 Clifford 调用、`_bm_learning` 用 `after >= before` 放水、`code_sandbox.py:86` 为无超时无内存限制的裸 `exec()`）。值得肯定的是，`DAS-AGI` 自身在 [reports/summary_20261128/](file:///d:/manhua/DAS-AGI/reports/summary_20261128/) 与 [DAS_ARCHITECTURE.md](file:///d:/manhua/DAS-AGI/DAS_ARCHITECTURE.md) 中已开始主动披露这些历史问题。

---

## 三、推荐的五层标准化交叉验证方法论（Verification Protocol）

为持续防止“测试全绿但物理/逻辑已破产”的假阳性（False Positive），建议对本地所有研究项目统一强制执行以下 **5 层交叉验证协议**：

| 验证层级 | 验证目标 | 具体操作方法与可复现命令 | 本次捕获的典型真问题 |
|---|---|---|---|
| **L1：静态与平台兼容审计** | 检查宣称机制是否真正参与前向/反向传播、是否存在死代码/硬编码/跨平台崩溃 | 检索关键权重是否被写入与读取；检查常量返回、平台宏与硬编码绝对路径 | 捕获 `quat_memory.rs` `readout_w` 恒零死代码、`main.rs` 2 个未启动守护进程、`shm.py` Win 崩溃、`macro_system` 硬编码 `15` |
| **L2：独立真值与有限差分交叉验证** | 脱离原项目测试集，用独立随机输入核对数学算子、梯度、感受野与群不变量 | 随机电路 SV vs Pauli/SO(2n)；扰动 $x_0$ 检查 $y_{t}$ 雅可比感受野；`matrix_rank` 实测；3D 正交轴旋转不变量测试 | 捕获 `H2Q-Transformer` 16-byte 孤岛与满秩 384、`das_agi/clifford.py` 3D 湮灭 `e3` |
| **L3：原始 JSON / 日志溯源核验** | 将所有 Markdown 报告数字逐项回溯核对到原始机器 JSON，重点检查文本截断与异常分母 | 读取 `agent_experiment.json`、`meta_experiment.json`、`benchmark_summary.json` 原始数组与预览文本，计算相对占比而非仅看绝对值 | 捕获 `v1.0` `1400-token` `agent agent...` 坍缩被报告隐瞒、`Exp 2B` 光锥 `std~1e-8`、`Exp 3C` 含噪实丢 `96.9%` |
| **L4：语义级形式化审查（反空心证明）** | 在 `lake build` + `#print axioms`（0 `sorry`）基础上，审查定理假设是否循环/与实际代码脱钩 | 核查 `Axioms.lean` 全量公理后，人工抽检每条定理是否以 `hsound`/`hsnap` 直接预设结论、以及运行时数值是否满足定理陈述 | 识别出 `DynamicAttnOnlineProofs` / `AgentLoopProofs` / `MetaAgentArchiveProofs` 21 条重言式与运行时 `260+768≠1024` 矛盾 |
| **L5：全量回归与跨语言一致测试** | 跨 Python / CUDA / Rust / Lean 同步执行测试并检验跨后端数值一致性 | `python -m unittest discover -s tests -v`<br>`cd rust && cargo test --release && .\target\release\hw.exe verify && .\target\release\hw.exe h2q-verify`<br>`cd hyperworld_lean && lake build && lake env lean HyperWorld/Axioms.lean` | 验证 `DAS-AGI` 核心层 131/131 Python + 47/47 Rust + 40/40 CLI + 124/124 Lean 全绿 |

---

## 四、按优先级排序的整改与清理建议

1. **【P0 — 立即修正高危失真与安全项】**：
   - 在 `DAS-AGI/reports/agi_agent_v10_20261204/AGENT_V10_REPORT.md` 补充勘误，如实披露 `1400-token` 的复读退化；为 `rust_live_llm` 增加多任务 PPL/开放生成防复读门控（替代单一 `"17+25=42"` 检查），禁用 `CorsLayer::permissive()` 并为状态变更/Git 推送接口增加本机令牌鉴权。
   - 修复 `rust_live_llm/src/qwen_dynamic.rs`：实际向 `quat_mem` 喂入被驱逐的 KV 向量、为 `readout_w` 接入可学习更新或诚实标注未启用，并在 `main.rs` 中修复未启动的守护进程或移除无效 UI 开关；修正 `meta_agent.rs` 目标完成判定，严禁 1 条平凡定理标记 `"1000 theorems"` 目标完成。
2. **【P1 — 修复核心代码数学与物理 Bug】**：
   - `H2Q-Transformer/main.py`: 在 `QuaternionAttention.forward` 第 202–203 行补上 `.transpose(1, 2)`（恢复完整 128-token 感受野），改用真实 `text.encode('utf-8')` 字节流，并修正 README 关于 Rank-8 与流式演化的描述。
   - `hyperssm_massive_qsim/lie_algebra_hyperssm.py`: 将 Exp 2B 初态局域激发从 $R_z$ 改为 $R_x$/$R_y$ 或 $R_{xx}$ 激发以产生真实 Lieb-Robinson 光锥；在 Exp 3C 同时报告相对截断比例 `disc_L2 / (kept_L2 + disc_L2)` 并改用非零期望观测量；在 Exp 4 明确披露 `ctx_gate` 正则化机制或改做真正上下文依赖任务（如含噪声/参数漂移电路）以验证 Transformer 前端的真实贡献。
   - `DAS-AGI/das_agi/clifford.py`: 将 `AnalogicalReasoner` 第 304 行修复为标准 Clifford 三明治乘积 $R v \tilde{R}$，并删除或隔离 `code_sandbox.py` 中的裸 `exec()`。
3. **【P2 — 文档分层与平台清晰标识】**：
   - 在 `DAS-AGI/hyperworld_lean/README.md` 明确区分**核心代数/数论/量子定理**与**控制流状态机包装定理**；为 `btec/src/packer/shm.py` 增加 Windows `4096` 页大小回退；在 `DAS-AGI/README.md` 顶层目录明确标注 `btec`/`dasmind`/`native` 为 Apple Silicon M4 专属子项目，避免 Windows 用户踩坑。
