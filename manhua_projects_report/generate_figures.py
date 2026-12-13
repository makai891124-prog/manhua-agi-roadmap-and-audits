#!/usr/bin/env python3
"""
Generate 6 publication-grade 300-DPI figures for the illustrated d:\manhua
project guide & forensic cross-validation TeX/PDF report.

Reflects the complete live workspace state as of 2026-12-04 (HEAD v0.1-v1.2
plus uncommitted v1.3 audit remediation & 28-layer CUDA QLoRA artifacts),
combining verbatim JSON telemetry with live code probes.
"""

import json
import math
import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
from matplotlib.gridspec import GridSpec

# --- Editorial Typography & Palette ---
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.dpi"] = 150
plt.rcParams["savefig.dpi"] = 300
plt.rcParams["axes.edgecolor"] = "#CBD5E1"
plt.rcParams["axes.linewidth"] = 0.9

NAVY = "#1B365D"
TEAL = "#0D7377"
CYAN = "#0891B2"
EMERALD = "#15803D"
MINT = "#10B981"
AMBER = "#D97706"
GOLD = "#F59E0B"
CRIMSON = "#B91C1C"
CORAL = "#EF4444"
SLATE = "#475569"
BORDER = "#CBD5E1"

OUT_DIR = r"d:\manhua\manhua_projects_report\figures"
os.makedirs(OUT_DIR, exist_ok=True)


def save_fig(fig, name: str):
    path = os.path.join(OUT_DIR, name)
    fig.savefig(path, dpi=300, bbox_inches="tight", facecolor="white", pad_inches=0.20)
    plt.close(fig)
    print(f"[OK] Saved {path} ({os.path.getsize(path):,} bytes)")


# ==============================================================================
# FIGURE 1: Panoramic Workspace Architecture & Credibility Map (Zero Overlaps)
# ==============================================================================
def make_fig1():
    fig, ax = plt.subplots(figsize=(15.0, 8.6))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")

    # Header Banner
    ax.add_patch(FancyBboxPatch((0.8, 91.0), 98.4, 8.0, boxstyle="round,pad=0.35,rounding_size=1.2",
                                facecolor=NAVY, edgecolor="none"))
    ax.text(50, 96.1, "d:\\manhua 本地项目全景架构与实证可信度分层图谱",
            color="white", fontsize=16.2, fontweight="bold", ha="center", va="center")
    ax.text(50, 92.6, "覆盖 3 大代码仓库 + 本地 7B GGUF 与 v1.3 LoRA 权重 + WikiText 语料（含 HEAD 基线与工作区 v1.3 实时整改核验）",
            color="#CBD5E1", fontsize=9.6, ha="center", va="center")

    def draw_band(y0, h, label, bg, accent):
        ax.add_patch(FancyBboxPatch((0.8, y0), 98.4, h, boxstyle="round,pad=0.28,rounding_size=1.0",
                                    facecolor=bg, edgecolor=accent, linewidth=1.1, alpha=0.96))
        ax.add_patch(FancyBboxPatch((0.8, y0), 3.4, h, boxstyle="round,pad=0.0,rounding_size=0.8",
                                    facecolor=accent, edgecolor="none"))
        ax.text(2.5, y0 + h / 2, label, color="white", fontsize=9.5, fontweight="bold",
                ha="center", va="center", rotation=90)

    def draw_card(x, y, w, h, title, subtitle, metrics, grade, grade_color):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.18,rounding_size=0.9",
                                    facecolor="white", edgecolor="#94A3B8", linewidth=1.0))
        ax.add_patch(FancyBboxPatch((x, y + h - 2.8), w, 2.8, boxstyle="round,pad=0.0,rounding_size=0.6",
                                    facecolor=grade_color, edgecolor="none", alpha=0.13))
        pill_w = 5.4 if len(grade) > 2 else 4.2
        ax.add_patch(FancyBboxPatch((x + w - pill_w - 0.6, y + h - 2.6), pill_w, 2.2,
                                    boxstyle="round,pad=0.1,rounding_size=0.55",
                                    facecolor=grade_color, edgecolor="none"))
        ax.text(x + w - pill_w / 2 - 0.6, y + h - 1.5, grade, color="white", fontsize=8.4,
                fontweight="bold", ha="center", va="center")
        ax.text(x + 0.9, y + h - 1.5, title, color=NAVY, fontsize=9.0,
                fontweight="bold", ha="left", va="center")
        ax.text(x + 0.9, y + h - 4.3, subtitle, color=SLATE, fontsize=7.8,
                ha="left", va="center")
        ax.text(x + 0.9, y + 0.9, metrics, color="#1E293B", fontsize=7.65,
                ha="left", va="bottom", linespacing=1.36)

    # Band 1: Live LLM & Agent Systems
    draw_band(70.5, 18.8, "应用与代理层", "#FEF2F2", "#DC2626")
    draw_card(5.5, 72.0, 30.2, 15.8, "rust_live_llm (v0.9–v1.3 工作区)",
              "Candle CUDA 实时改写 / 24h代理 / DGM / QLoRA",
              "• v1.3补丁已修: Token鉴权、KV守恒260+764=1024、防复读\n• 新增28层QLoRA(77MB safetensors)与5.1MB快权重导出\n• 残留: norm=16.61>10、n=21过拟合(Ep3最优)、尚未提交",
              "B-", AMBER)
    draw_card(36.9, 72.0, 30.2, 15.8, "Multi-Sage v1.2 三贤议会",
              "3×7B 时分复用 CUDA 热切换 + Lean 交叉认证",
              "• 8次实机热切换(5.72–7.71s)，峰值显存仅~5.5GB\n• 联合证明四元数极化恒等式 (sorryAx=0，3/3全票)\n• 局限: 7条新证明仍为控制流壳；D:\\路径硬编码",
              "B", CYAN)
    draw_card(68.3, 72.0, 29.8, 15.8, "DAS-AGI / das_agi 引擎与沙盒",
              "Q8非交换秩序审计 + Clifford类比 + 代码沙盒",
              "• order_audit 精确 4096/4096 vs XOR 2080/4096\n• v1.3工作区已修: Clifford三明治夹积(err=0)与AST子进程\n• 残留: local_validate仍偏自评；工作区补丁未提交",
              "B-", AMBER)

    # Band 2: Core Verified Math, Rust & Quantum Layer
    draw_band(48.0, 20.8, "核心可信引擎层", "#ECFDF5", EMERALD)
    draw_card(5.5, 49.5, 22.2, 17.8, "hyperworld + CUDA",
              "Python/PyTorch + sm_89 内核",
              "• 131/131 unittest 全通过 (69.2s)\n• Q8/SO(2n)/精确群运算底座\n• 跨版本高可靠回归测试基线",
              "A", EMERALD)
    draw_card(28.8, 49.5, 22.2, 17.8, "DAS-AGI / rust (v0.4–0.5)",
              "零外部依赖纯 Rust + CLI",
              "• cargo test 47/47 PASS (4.33s)\n• hw verify 30/30 + h2q 10/10\n• 工程严谨，无过度宣称",
              "A", EMERALD)
    draw_card(52.1, 49.5, 22.2, 17.8, "hyperworld_lean (4.36)",
              "机器验证形式化定理库",
              "• 131(Axioms)+7(Auto) 条定理\n• 103+7条硬核代数/数论/幺正\n• 28条v0.9–1.2壳(已在README分层)",
              "A-", TEAL)
    draw_card(75.4, 49.5, 22.7, 17.8, "qsystem (v0.7–v0.8)",
              "8基板路由 / 1024Q / Fan-Factory",
              "• 6/6 审计门控全通过；40-bit 16/16\n• 极分解重置降漂移 33,363×\n• v1.3修F2总线；筛法仍为CPU NumPy",
              "B+", TEAL)

    # Band 3: Standalone Research & Apple M4 Hardware Backends
    draw_band(25.5, 20.8, "研究原型与专有硬件", "#FFFBEB", AMBER)
    draw_card(5.5, 27.0, 30.2, 17.8, "btec + dasmind + native/aot",
              "Apple Silicon M4 专属 C++20/NEON/I8MM/SME2/Metal",
              "• 真实底层汇编与内核，报告极度诚实披露硬件瓶颈\n• v1.3已修shm.py Windows兼容，但核心仍锁死ARM64/M4\n• dasmind纯Python检索实测：同词0.503 vs 改写0.148",
              "B+", CYAN)
    draw_card(36.9, 27.0, 30.2, 17.8, "hyperssm_massive_qsim (独立工程)",
              "1Q GST / 1024Q SO(2n) / 127Q Pauli / 混合LLM",
              "• 8Q核心数学精确至 1e-15 (SV vs PP/SO2n)\n• 05:53已修代码(R_xx真光锥 + max_deg≤3)，实测生效\n• 残留: 磁盘benchmark_summary.json仍为旧版(01:59)未重跑",
              "B", CYAN)
    draw_card(68.3, 27.0, 29.8, 17.8, "H2Q-Transformer (独立原型)",
              "字节级四元数注意力 Transformer (1.13M 参数)",
              "• 工作区已修UTF-8流与.transpose(1,2)(128B因果连续)\n• 残留3项硬伤: pos_emb锁死T=128致T=256崩溃；\n  宣称Rank-8实测满秩384；y=y/norm*r令纯虚输出塌缩",
              "C-", CORAL)

    # Band 4: Local Models & Datasets
    draw_band(5.0, 18.8, "权重与数据底座", "#F1F5F9", SLATE)
    draw_card(5.5, 6.5, 45.6, 15.8, "本地 7B GGUF 与 v1.3 LoRA 权重资产",
              "d:\\manhua\\models\\sages + Ollama + DAS-AGI\\weights",
              "• Qwen2.5-Coder-7B & DeepSeek-R1-Distill-Qwen-7B (各 4.36 GB Q4_K_M)\n• Architect Qwen2.5-7B-Instruct (4.36 GB，位于 D:\\JZDSLx\\ollama_models)\n• v1.3 实训权重: 28层 QLoRA adapter (77.05 MB) + FastWeights (5.10 MB)",
              "实体", NAVY)
    draw_card(52.3, 6.5, 45.8, 15.8, "WikiText-103 / WikiText-2 本地语料库",
              "d:\\manhua\\data_wikitext103* 与 H2Q-Transformer/data_wikitext",
              "• data_wikitext103: 单分片 3.78 MB（早停/截断样本子集）\n• data_wikitext103_full: 双分片 Parquet + 538.3 MB .u8（含冗余157MB .part）\n• H2Q-Transformer/data_wikitext: WikiText-2 原始集 (10.9 / 1.1 / 1.3 MB)",
              "数据", SLATE)

    ax.text(50, 1.8, "评级说明：  [A / A-] 核心高度可信   |   [B+ / B] 扎实可用但存平台锁定或小瑕   |   [B-] 工作区已大幅整改但存残留问题   |   [C-] 原型仍含结构硬伤",
            color=SLATE, fontsize=8.4, ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.35", facecolor="#F8FAFC", edgecolor=BORDER))

    save_fig(fig, "fig1_workspace_architecture.png")


# ==============================================================================
# FIGURE 2: 12-Subsystem x 5-Dimension Credibility Heatmap (Clean Bottom Cbar)
# ==============================================================================
def make_fig2():
    subsystems = [
        "DAS-AGI / rust (v0.4–v0.5)",
        "DAS-AGI / hyperworld + CUDA",
        "DAS-AGI / hyperworld_lean (核心103+7)",
        "DAS-AGI / hyperworld/qsystem (v0.8)",
        "DAS-AGI / btec + dasmind + native (M4)",
        "DAS-AGI / Multi-Sage Council (v1.2)",
        "hyperssm_massive_qsim (含05:53补丁)",
        "DAS-AGI / rust_live_llm (v0.9–v1.3)",
        "DAS-AGI / das_agi (含v1.3补丁)",
        "DAS-AGI / hyperworld_lean (壳28条)",
        "H2Q-Transformer (含工作区补丁)",
        "models/sages + weights + WikiText",
    ]
    dims = [
        "代码完整度",
        "数学/逻辑\n严密性",
        "Win x86_64\n可复现性",
        "报告与代码\n诚实度",
        "自动化/形式\n验证深度",
    ]
    scores = np.array([
        [9.5, 9.5, 9.8, 9.5, 9.4],  # rust
        [9.4, 9.2, 9.6, 9.0, 9.5],  # hyperworld
        [9.5, 9.8, 9.6, 9.4, 9.8],  # lean core
        [8.9, 8.4, 9.4, 8.0, 8.9],  # qsystem
        [9.0, 8.8, 2.2, 9.6, 7.2],  # M4 stack
        [8.4, 7.6, 8.6, 7.6, 7.8],  # Multi-Sage v1.2
        [8.4, 8.2, 9.2, 6.8, 7.5],  # hyperssm (code fixed, json stale)
        [8.2, 7.2, 8.5, 6.8, 7.4],  # rust_live_llm v0.9-1.3 (remediated w/ minor drift)
        [7.8, 7.6, 8.8, 6.6, 7.0],  # das_agi (clifford+sandbox fixed)
        [7.8, 4.5, 9.6, 6.2, 5.2],  # lean 28 wrappers (README now discloses tier!)
        [5.8, 4.2, 6.2, 4.5, 3.5],  # H2Q (transpose+utf8 fixed; T=256/rank384/r-gate remain)
        [9.3, 9.0, 9.5, 9.0, 8.8],  # assets
    ])
    grades = ["A", "A", "A", "B+", "B+ (M4)", "B", "B", "B-", "B-", "C", "C-", "资产"]
    grade_colors = [EMERALD, EMERALD, EMERALD, TEAL, CYAN, CYAN, CYAN, AMBER, AMBER, GOLD, CORAL, NAVY]

    fig = plt.figure(figsize=(13.6, 7.6))
    gs = GridSpec(2, 2, height_ratios=[18, 1.1], width_ratios=[5.5, 1.05], hspace=0.14, wspace=0.05)
    ax = fig.add_subplot(gs[0, 0])
    ax_g = fig.add_subplot(gs[0, 1])
    ax_cb = fig.add_subplot(gs[1, 0])

    cmap = matplotlib.colors.LinearSegmentedColormap.from_list(
        "cred", ["#DC2626", "#F59E0B", "#FEF3C7", "#A7F3D0", "#0D7377"]
    )
    im = ax.imshow(scores, cmap=cmap, aspect="auto", vmin=1.5, vmax=10.0)

    ax.set_xticks(np.arange(len(dims)))
    ax.set_xticklabels(dims, fontsize=10.0, fontweight="bold", color=NAVY)
    ax.xaxis.tick_top()
    ax.set_yticks(np.arange(len(subsystems)))
    ax.set_yticklabels(subsystems, fontsize=9.4, color="#1E293B")
    ax.set_xticks(np.arange(-0.5, len(dims), 1), minor=True)
    ax.set_yticks(np.arange(-0.5, len(subsystems), 1), minor=True)
    ax.grid(which="minor", color="white", linestyle="-", linewidth=2.2)
    ax.tick_params(which="minor", bottom=False, left=False, top=False)
    for sp in ax.spines.values():
        sp.set_visible(False)

    for i in range(len(subsystems)):
        for j in range(len(dims)):
            val = scores[i, j]
            txt_col = "white" if (val <= 3.8 or val >= 8.7) else "#0F172A"
            note = "\n(仅M4)" if (i == 4 and j == 2) else ""
            ax.text(j, i, f"{val:.1f}{note}", ha="center", va="center",
                    color=txt_col, fontsize=9.2, fontweight="bold")

    # Right column: Dedicated Clean Grade Pills (Zero overlap!)
    ax_g.set_xlim(0, 1)
    ax_g.set_ylim(len(subsystems) - 0.5, -0.5)
    ax_g.axis("off")
    ax_g.text(0.5, -0.78, "综合评级", ha="center", va="bottom",
              color=NAVY, fontsize=10.2, fontweight="bold")
    for i, (g, gc) in enumerate(zip(grades, grade_colors)):
        ax_g.add_patch(FancyBboxPatch((0.08, i - 0.34), 0.84, 0.68,
                                      boxstyle="round,pad=0.03,rounding_size=0.16",
                                      facecolor=gc, edgecolor="none"))
        ax_g.text(0.5, i, g, ha="center", va="center", color="white", fontsize=9.2, fontweight="bold")

    # Bottom Colorbar
    cbar = fig.colorbar(im, cax=ax_cb, orientation="horizontal")
    cbar.set_label("实证可信度评分 (0–10，基于 2026-12-04 实机测试 + 源码逐行核验 + 工作区补丁实测)",
                   fontsize=9.2, color=NAVY, fontweight="bold")
    cbar.ax.tick_params(labelsize=8.8)

    fig.suptitle("d:\\manhua 全部 12 个子系统五维交叉验证可信度评分矩阵",
                 fontsize=14.0, fontweight="bold", color=NAVY, y=0.985)

    save_fig(fig, "fig2_credibility_heatmap.png")


# ==============================================================================
# FIGURE 3: DAS-AGI Core Verification, Q8 Order Audit, & 138 Lean Theorems
# ==============================================================================
def make_fig3():
    fig = plt.figure(figsize=(15.8, 5.6))
    gs = GridSpec(1, 3, width_ratios=[1.0, 1.05, 1.35], wspace=0.56)

    # Panel A
    ax1 = fig.add_subplot(gs[0])
    suites = [
        "Python unittest\n(tests/ 69.2s)",
        "Lean Axioms.lean\n(4.36.0 sorry=0)",
        "Rust cargo test\n(release 4.33s)",
        "hw.exe CLI verify\n(30+10 4.85s)",
        "Lean AutoVerified\n(自动验证代数)",
        "qsystem v0.8 门控\n(6/6 全通过)",
    ]
    counts = [131, 131, 47, 40, 7, 6]
    colors = [EMERALD, TEAL, NAVY, CYAN, "#2563EB", MINT]
    y_pos = np.arange(len(suites))[::-1]
    bars = ax1.barh(y_pos, counts, height=0.60, color=colors, edgecolor="none", alpha=0.92)
    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(suites, fontsize=8.6, color="#1E293B")
    ax1.set_xlabel("实机通过条目数", fontsize=9.4, fontweight="bold", color=NAVY)
    ax1.set_title("(A) 核心自动化与形式化实测", fontsize=10.5, fontweight="bold", color=NAVY, pad=10)
    ax1.set_xlim(0, 158)
    ax1.grid(axis="x", linestyle="--", alpha=0.45, color="#94A3B8")
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)
    for b, c in zip(bars, counts):
        ax1.text(b.get_width() + 3, b.get_y() + b.get_height() / 2, f"{c}",
                 va="center", ha="left", fontsize=9.2, fontweight="bold", color=NAVY)

    # Panel B
    ax2 = fig.add_subplot(gs[1])
    lengths = np.array([0, 1, 2, 4, 8, 12])
    words = np.array([1, 2, 4, 16, 256, 4096])
    cliff_acc = np.array([1, 2, 4, 16, 256, 4096]) / words * 100.0
    xor_acc = np.array([1, 2, 3, 10, 136, 2080]) / words * 100.0

    ax2.plot(lengths, cliff_acc, "-o", color=EMERALD, linewidth=2.4, markersize=6.2,
             label="Clifford $Q_8$ 左乘 (100%)")
    ax2.plot(lengths, xor_acc, "-s", color=CRIMSON, linewidth=2.4, markersize=6.2,
             label="阿贝尔 XOR 最佳分类器")
    ax2.axhline(50.0, color=SLATE, linestyle=":", linewidth=1.3, label="50% 符号盲区下界")
    ax2.fill_between(lengths, xor_acc, cliff_acc, color="#FEE2E2", alpha=0.42)

    for L, ya, dx, dy in [(2, 75.0, 10, 3), (4, 62.5, 10, 3), (8, 53.125, 0, 9), (12, 50.781, -8, -14)]:
        ax2.annotate(f"{ya:.1f}%", (L, ya), textcoords="offset points", xytext=(dx, dy),
                     ha="center", fontsize=8.1, fontweight="bold", color=CRIMSON)
    ax2.annotate("4096/4096", (12, 100.0), textcoords="offset points", xytext=(-24, -14),
                 ha="center", fontsize=8.2, fontweight="bold", color=EMERALD)

    ax2.set_xlabel("词序列长度 $L$ (穷举 $2^L$ 个字)", fontsize=9.4, fontweight="bold", color=NAVY)
    ax2.set_ylabel("状态判定准确率 (%)", fontsize=9.4, fontweight="bold", color=NAVY)
    ax2.set_title("(B) $Q_8$ 非交换群秩序审计", fontsize=10.5, fontweight="bold", color=NAVY, pad=10)
    ax2.set_ylim(42, 108)
    ax2.set_xlim(-0.5, 13.0)
    ax2.grid(True, linestyle="--", alpha=0.45, color="#94A3B8")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)
    ax2.legend(loc="lower left", fontsize=7.9, frameon=True, facecolor="white", framealpha=0.94)

    # Panel C
    ax3 = fig.add_subplot(gs[2])
    lean_mods = [
        "Basic (四元数/双四元数)",
        "Tracking (对称性/误差界)",
        "FieldChainControl (Z[ω])",
        "FanFactoryAndPauli",
        "MacroSystemProofs",
        "AgentAutoVerified (+7)",
        "Affine (仿射群)",
        "DynamicAttnOnline (v0.9)",
        "MultiSageQuorum (v1.2)",
        "AgentLoopProofs (v1.0)",
        "MetaAgentArchive (v1.1)",
    ]
    lean_cnts = [25, 24, 22, 16, 11, 7, 5, 10, 7, 6, 5]
    is_core = [True, True, True, True, True, True, True, False, False, False, False]
    bar_cols = [NAVY if c else GOLD for c in is_core]

    y3 = np.arange(len(lean_mods))[::-1]
    bars3 = ax3.barh(y3, lean_cnts, height=0.65, color=bar_cols, alpha=0.92)
    ax3.set_yticks(y3)
    ax3.set_yticklabels(lean_mods, fontsize=8.3, color="#1E293B")
    ax3.set_xlabel("#print axioms 审计定理数 (sorryAx = 0)", fontsize=9.4, fontweight="bold", color=NAVY)
    ax3.set_title("(C) Lean 4.36.0 定理库分层 (131+7 条)", fontsize=10.5, fontweight="bold", color=NAVY, pad=10)
    ax3.set_xlim(0, 31)
    ax3.grid(axis="x", linestyle="--", alpha=0.45, color="#94A3B8")
    ax3.spines["top"].set_visible(False)
    ax3.spines["right"].set_visible(False)
    for b, c in zip(bars3, lean_cnts):
        ax3.text(b.get_width() + 0.6, b.get_y() + b.get_height() / 2, str(c),
                 va="center", ha="left", fontsize=8.4, fontweight="bold", color="#1E293B")

    p_core = mpatches.Patch(color=NAVY, label="第一层: 硬核代数/量子/数论 (103+7)")
    p_wrap = mpatches.Patch(color=GOLD, label="第二层: v0.9–1.2 控制流壳 (28)")
    ax3.legend(handles=[p_core, p_wrap], loc="lower right", fontsize=7.6, frameon=True, facecolor="white")

    fig.suptitle("DAS-AGI 核心可信底座实证：测试全绿、非交换群优势与 Lean 4 形式化分层",
                 fontsize=13.6, fontweight="bold", color=NAVY, y=1.02)
    save_fig(fig, "fig3_core_verification_lean.png")


# ==============================================================================
# FIGURE 4: qsystem v0.8 Quantitative Ablations & Multi-Sage v1.2 CUDA Telemetry
# ==============================================================================
def make_fig4():
    v08 = json.load(open(r"d:\manhua\DAS-AGI\reports\unified_v08_20261204\v08_ablation_audit.json", encoding="utf-8"))
    v12 = json.load(open(r"d:\manhua\DAS-AGI\reports\multi_sage_v12_20261204\council_experiment.json", encoding="utf-8"))

    fig, axes = plt.subplots(2, 2, figsize=(15.0, 9.5))
    plt.subplots_adjust(hspace=0.35, wspace=0.44)

    # (A) 4-Way Hybrid LLM Extrapolation
    ax = axes[0, 0]
    ext = v08["gate3_hybrid_llm"]["extrapolation_by_length"]
    Ls = [r["seq_len_L"] for r in ext]
    ax.axvspan(12, 24, color="#E0F2FE", alpha=0.55, label="训练区间 (L≤24)")
    ax.plot(Ls, [r["standard_transformer_mae"] for r in ext], "-^", color=CRIMSON, lw=2.2, ms=6.2, label="Standard Transformer (201K)")
    ax.plot(Ls, [r["gauge_obstructed_10gen_mae"] for r in ext], "-s", color=AMBER, lw=2.2, ms=5.8, label="Gauge-10Gen (35.6K)")
    ax.plot(Ls, [r["h2q_rank8_skew_mae"] for r in ext], "-D", color=CYAN, lw=2.2, ms=5.8, label="H2Q-Rank8 Skew (35.7K)")
    ax.plot(Ls, [r["full_so8_hybrid_mae"] for r in ext], "-o", color=EMERALD, lw=2.6, ms=6.8, label="Full SO(8) Hybrid (37.1K)")

    ax.annotate("0.0133 MAE\n(33.1× 优于 Transformer)", (160, 0.01327),
                xytext=(84, 0.10), arrowprops=dict(arrowstyle="->", color=EMERALD, lw=1.4),
                fontsize=8.4, fontweight="bold", color=EMERALD,
                bbox=dict(boxstyle="round,pad=0.25", facecolor="#ECFDF5", edgecolor=EMERALD))
    ax.annotate("0.4399", (160, 0.43994), xytext=(142, 0.456), fontsize=8.3, fontweight="bold", color=CRIMSON)
    ax.set_xlabel("测试序列长度 $L$", fontsize=9.4, fontweight="bold", color=NAVY)
    ax.set_ylabel(r"量子期望值 $\langle Z \rangle$ MAE (越低越好)", fontsize=9.4, fontweight="bold", color=NAVY)
    ax.set_title("(A) 4-Way 神经代数混合模型 6.7× 长度外推消融", fontsize=10.6, fontweight="bold", color=NAVY)
    ax.set_xlim(12, 168)
    ax.set_ylim(-0.02, 0.50)
    ax.grid(True, linestyle="--", alpha=0.45)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper left", fontsize=7.9, frameon=True, facecolor="white")

    # (B) Zero-Point Polar Reset
    ax = axes[0, 1]
    zp = v08["gate2_so2n_1024q"]["zero_point_polar_reset_64q_depth200"]
    steps = [c["step"] for c in zp["checkpoints"]]
    no_rst = [c["no_reset_rms_err"] for c in zp["checkpoints"]]
    polar = [c["polar_reset_rms_err"] for c in zp["checkpoints"]]

    ax.semilogy(steps, no_rst, "-o", color=CRIMSON, lw=2.3, ms=5.5, label="无重置漂移 (终点 0.2281)")
    ax.semilogy(steps, polar, "-s", color=TEAL, lw=2.3, ms=5.5, label=r"零点极分解重置 (终点 $6.84\times 10^{-6}$)")
    ax.fill_between(steps, polar, no_rst, color="#FEF2F2", alpha=0.32)
    ax.annotate("漂移抑制 33,363×\n(每16步极分解投影)", (160, 3e-5), xytext=(55, 1.8e-3),
                arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.4),
                fontsize=8.5, fontweight="bold", color=TEAL,
                bbox=dict(boxstyle="round,pad=0.28", facecolor="#F0FDFA", edgecolor=TEAL))
    ax.text(0.03, 0.05, "1,024Q SO(2n) Depth-50 (RTX 4070 Ti SUPER):\n" + r"29.24 ms | 88.14 MB VRAM | RMS 正交误差 $2.18\times 10^{-6}$",
            transform=ax.transAxes, fontsize=8.0, color=NAVY,
            bbox=dict(boxstyle="round,pad=0.28", facecolor="#F8FAFC", edgecolor=BORDER))

    ax.set_xlabel("线路深度 Step (64-Qubit $SO(128)$)", fontsize=9.4, fontweight="bold", color=NAVY)
    ax.set_ylabel("RMS 正交漂移误差 (对数坐标)", fontsize=9.4, fontweight="bold", color=NAVY)
    ax.set_title("(B) 64Q 深度-200 零点极分解稳定性与 1024Q 扩展", fontsize=10.6, fontweight="bold", color=NAVY)
    ax.set_ylim(2e-6, 1.0)
    ax.grid(True, which="both", linestyle="--", alpha=0.4)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="center right", fontsize=8.0, frameon=True, facecolor="white")

    # (C) Fan-Factory 40-bit Sieve + Relations (Clean spacing, zero box-bar collision)
    ax = axes[1, 0]
    fw = v08["gate4_fan_factory"]["fan_width_ablation"]
    widths = [f"Fan W={r['fan_width']}" for r in fw]
    pos_k = [r["mean_sieve_positions_per_key"] / 1000.0 for r in fw]
    rel_c = [r["mean_relations_per_key"] for r in fw]
    x = np.arange(len(widths))

    b1 = ax.bar(x - 0.17, pos_k, width=0.33, color=NAVY, alpha=0.90, label="单密钥筛法位置 (千次)")
    ax.set_ylabel("单密钥平均筛法位置 ($\\times 10^3$)", fontsize=9.3, fontweight="bold", color=NAVY)
    ax.set_xticks(x)
    ax.set_xticklabels(widths, fontsize=9.1, fontweight="bold", color=NAVY)
    ax.set_ylim(0, 42.0)
    for bar, val in zip(b1, pos_k):
        ax.text(bar.get_x() + bar.get_width() / 2, val + 0.75, f"{val:.2f}k",
                ha="center", va="bottom", fontsize=8.3, fontweight="bold", color=NAVY)

    ax_r = ax.twinx()
    b2 = ax_r.bar(x + 0.17, rel_c, width=0.33, color=TEAL, alpha=0.88, label="单密钥捕获平滑关系数")
    ax_r.set_ylabel("单密钥平均平滑关系数", fontsize=9.3, fontweight="bold", color=TEAL)
    ax_r.set_ylim(0, 740)
    for bar, val in zip(b2, rel_c):
        ax_r.text(bar.get_x() + bar.get_width() / 2, val + 14, f"{val:.0f}",
                  ha="center", va="bottom", fontsize=8.3, fontweight="bold", color=TEAL)

    ax.annotate("筛位骤降 4.27×\n(16/16 40-bit 全素证)",
                xy=(2 - 0.17, 7.6), xytext=(0.18, 30.0),
                arrowprops=dict(arrowstyle="->", color=EMERALD, lw=1.4),
                fontsize=8.0, fontweight="bold", color=EMERALD,
                bbox=dict(boxstyle="round,pad=0.22", facecolor="#ECFDF5", edgecolor=EMERALD))
    ax.text(0.02, 0.90, "批摊销 K=16 节时 22.82% | BitSliced GF(2) 183.7× (3.34 vs 613.8 ms) | Regev 4/4",
            transform=ax.transAxes, fontsize=7.5, color="#1E293B",
            bbox=dict(boxstyle="round,pad=0.24", facecolor="#FFFBEB", edgecolor=GOLD))

    ax.set_title("(C) Fan-Factory 批分解与 Bit-Sliced GF(2) 消融", fontsize=10.6, fontweight="bold", color=NAVY)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.spines["top"].set_visible(False)
    ax_r.spines["top"].set_visible(False)
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = ax_r.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, loc="upper right", bbox_to_anchor=(0.99, 0.87), fontsize=7.6, frameon=True, facecolor="white")

    # (D) v1.2 Multi-Sage Council Execution Breakdown
    ax = axes[1, 1]
    delib = v12["interactive_deliberation"]["perspectives"]
    votes = v12["lean_mutual_certification_round"]["votes"]
    lean_ms = v12["lean_mutual_certification_round"]["lean_audit"]["duration_ms"] / 1000.0

    labels = [
        "商议: Coder 7B",
        "商议: Reasoner 7B",
        "商议: Architect 7B",
        "认证: Coder 提案",
        "认证: Lean 4 门控",
        "认证: Reasoner 审校",
        "认证: Architect 仲裁",
    ]
    swap_s = [
        delib[0]["switch_ms"] / 1000.0,
        delib[1]["switch_ms"] / 1000.0,
        delib[2]["switch_ms"] / 1000.0,
        votes[0]["switch_ms"] / 1000.0,
        0.0,
        votes[1]["switch_ms"] / 1000.0,
        votes[2]["switch_ms"] / 1000.0,
    ]
    inf_s = [
        delib[0]["inference_ms"] / 1000.0,
        delib[1]["inference_ms"] / 1000.0,
        delib[2]["inference_ms"] / 1000.0,
        votes[0]["inference_ms"] / 1000.0,
        0.0,
        votes[1]["inference_ms"] / 1000.0,
        votes[2]["inference_ms"] / 1000.0,
    ]
    gate_s = [0.0, 0.0, 0.0, 0.0, lean_ms, 0.0, 0.0]

    yd = np.arange(len(labels))[::-1]
    ax.barh(yd, swap_s, height=0.58, color=NAVY, alpha=0.90, label="CUDA 权重热切换 (5.72–7.71s)")
    ax.barh(yd, inf_s, left=swap_s, height=0.58, color=CYAN, alpha=0.90, label="7B GGUF 实时推理耗时")
    ax.barh(yd, gate_s, left=np.array(swap_s) + np.array(inf_s), height=0.58, color=EMERALD, alpha=0.92,
            label="Lean 4.36 严苛门控 (3.18s)")

    for i in range(len(labels)):
        tot = swap_s[i] + inf_s[i] + gate_s[i]
        ax.text(tot + 0.35, yd[i], f"{tot:.1f}s", va="center", ha="left",
                fontsize=8.2, fontweight="bold", color="#1E293B")

    ax.axhline(3.5, color=SLATE, linestyle=":", lw=1.2)
    ax.text(18.8, 5.7, "商议总计\n44.66 s", fontsize=7.9, fontweight="bold", color=NAVY, ha="center",
            bbox=dict(boxstyle="round,pad=0.22", facecolor="#F1F5F9", edgecolor=BORDER))
    ax.text(18.8, 2.2, "互认总计\n40.40 s\n(3/3 全票)", fontsize=7.9, fontweight="bold", color=EMERALD, ha="center",
            bbox=dict(boxstyle="round,pad=0.22", facecolor="#ECFDF5", edgecolor=EMERALD))

    ax.set_yticks(yd)
    ax.set_yticklabels(labels, fontsize=8.4, color="#1E293B")
    ax.set_xlabel("实机耗时 (秒，峰值显存 ~5.5GB / 16GB)", fontsize=9.1, fontweight="bold", color=NAVY)
    ax.set_title("(D) v1.2 三贤议会 3×7B 时分复用实测耗时分解", fontsize=10.6, fontweight="bold", color=NAVY)
    ax.set_xlim(0, 22.0)
    ax.grid(axis="x", linestyle="--", alpha=0.45)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="lower right", fontsize=7.5, frameon=True, facecolor="white")

    fig.suptitle("核心量化实测数据：qsystem v0.8 六大门控与 Multi-Sage v1.2 三模型协同",
                 fontsize=13.8, fontweight="bold", color=NAVY, y=0.985)
    save_fig(fig, "fig4_qsystem_and_multisage.png")


# ==============================================================================
# FIGURE 5: 4-Panel Live Before-vs-After Adversarial Forensics & Residual Bugs
# ==============================================================================
def compute_h2q_receptive_field_live():
    import torch
    sys.path.insert(0, r"d:\manhua\H2Q-Transformer")
    import main as h2q_main
    torch.manual_seed(42)
    device = h2q_main.device_compute
    model = h2q_main.H2Q_Transformer_Stream(256, h2q_main.CONFIG).to(device).eval()
    T = 128
    base_x = torch.randint(32, 122, (1, T), dtype=torch.long, device=device)
    with torch.no_grad():
        base_out = model(base_x)[0][0]
        sens = np.zeros((T, T), dtype=np.float64)
        for start in range(0, T, 32):
            end = min(T, start + 32)
            batch = base_x.repeat(end - start, 1)
            for k, pos in enumerate(range(start, end)):
                batch[k, pos] = (batch[k, pos] + 17) % 120 + 1
            out = model(batch)[0]
            diff = (out - base_out.unsqueeze(0)).abs().max(dim=-1).values
            sens[start:end, :] = diff.cpu().numpy()
    return sens


def compute_patched_lightcone_live():
    import torch
    sys.path.insert(0, r"d:\manhua\hyperssm_massive_qsim")
    import lie_algebra_hyperssm as lah
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    n, depth = 1024, 50
    theta = torch.full((1, depth, n), 0.25, dtype=torch.float32, device=device)
    phi = torch.full((1, depth, n - 1), 0.35, dtype=torch.float32, device=device)
    phi[:, 0, n // 2] += math.pi / 2.0
    R = torch.eye(2 * n, dtype=torch.float32, device=device).unsqueeze(0)
    out = {}
    for step_idx in range(1, depth + 1):
        R = lah.apply_rz_layer_so2n(R, theta[:, step_idx - 1, :])
        R = lah.apply_rxx_chain_so2n(R, phi[:, step_idx - 1, :])
        if step_idx in {1, 10, 25, 50}:
            out[step_idx] = lah.readout_z_from_so2n(R)[0, 412:612].detach().cpu().numpy()
    return out


def make_fig5():
    sens = compute_h2q_receptive_field_live()
    patched_lc = compute_patched_lightcone_live()
    bm = json.load(open(r"d:\manhua\hyperssm_massive_qsim\results\benchmark_summary.json", encoding="utf-8"))
    old_lc = bm["experiment_2_massive_so2n"]["massive_scaling"]["lightcone_1024q"]
    q_idx = np.array(old_lc["center_window_indices"])
    old_snaps = {s["step"]: np.array(s["z_window"], dtype=float) for s in old_lc["snapshots"]}

    ft = json.load(open(r"d:\manhua\DAS-AGI\weights\hyperworld_qwen25_7b_lora_v13\finetune_eval_report.json", encoding="utf-8"))
    rem = json.load(open(r"d:\manhua\DAS-AGI\reports\audited_v13_20261204\audit_remediation.json", encoding="utf-8"))

    fig, axes = plt.subplots(2, 2, figsize=(14.8, 9.4))
    plt.subplots_adjust(hspace=0.36, wspace=0.28)

    # (A) H2Q-Transformer Live Working-Tree Receptive Field + Residual Bugs
    ax = axes[0, 0]
    im = ax.imshow(np.log10(sens + 1e-12), cmap="inferno", aspect="equal", vmin=-6, vmax=1.5, origin="upper")
    ax.set_xlabel("受影响输出字节位置 $t_{out}$ (0–127)", fontsize=9.3, fontweight="bold", color=NAVY)
    ax.set_ylabel("单点扰动输入位置 $t_{in}$ (0–127)", fontsize=9.3, fontweight="bold", color=NAVY)
    ax.set_title("(A) H2Q-Transformer 工作区补丁后实测感受野与残留硬伤", fontsize=10.3, fontweight="bold", color=NAVY)
    cbar = fig.colorbar(im, ax=ax, fraction=0.044, pad=0.03)
    cbar.set_label(r"$\log_{10}(\max|\Delta\mathrm{logits}|)$", fontsize=8.4)
    ax.text(63, 102,
            "[已修] 工作区已修 .transpose(1,2) & UTF-8\n   (128B 因果三角已恢复连续)\n"
            "[残留1] T=256 仍崩溃 (pos_emb 锁死128)\n"
            "[残留2] 宣称Rank-8 实测满秩 384/384\n"
            "[残留3] y=y/norm*r 令纯虚输出塌缩",
            ha="center", va="center", fontsize=7.75, fontweight="bold", color="white", linespacing=1.35,
            bbox=dict(boxstyle="round,pad=0.30", facecolor="#1E293B", edgecolor="#FCA5A5", alpha=0.93))

    # (B) hyperssm_massive_qsim Exp 2B: Stale Saved JSON (flat) vs Live Patched Code (true lightcone!)
    ax = axes[0, 1]
    ax.plot(q_idx, old_snaps[1], "--", color=SLATE, lw=1.7, alpha=0.85, label="旧版磁盘JSON Step 1 (平线 std=4.2e-9)")
    ax.plot(q_idx, old_snaps[50], ":", color=SLATE, lw=1.7, alpha=0.85, label="旧版磁盘JSON Step 50 (平线 std=2.0e-8)")
    ax.plot(q_idx, patched_lc[1], "-", color=CRIMSON, lw=2.2, label="05:53补丁实测 Step 1 (真激发 min=-0.322)")
    ax.plot(q_idx, patched_lc[10], "-", color=AMBER, lw=2.0, label="05:53补丁实测 Step 10 (波前扩散 std=0.030)")
    ax.plot(q_idx, patched_lc[25], "-", color=CYAN, lw=1.9, label="05:53补丁实测 Step 25 (std=0.023)")
    ax.plot(q_idx, patched_lc[50], "-", color=EMERALD, lw=1.9, label="05:53补丁实测 Step 50 (std=0.015)")
    ax.axvline(512, color=NAVY, ls=":", lw=1.1, alpha=0.7)

    ax.text(0.03, 0.04,
            "取证结论：05:53 补丁改用 R_xx(π/2) 局域激发后，真实 Lieb-Robinson 波前已出现！\n"
            "但磁盘 benchmark_summary.json 仍停留在 01:59 旧版（需重跑以同步结果与图表）。",
            transform=ax.transAxes, fontsize=7.8, color="#1E293B",
            bbox=dict(boxstyle="round,pad=0.28", facecolor="#FFFBEB", edgecolor=GOLD))
    ax.set_xlabel("量子比特索引 (1,024Q 中心窗口 412–611)", fontsize=9.3, fontweight="bold", color=NAVY)
    ax.set_ylabel(r"局域期望值 $\langle Z_i \rangle$", fontsize=9.3, fontweight="bold", color=NAVY)
    ax.set_title("(B) hyperssm Exp 2B：旧版平线 JSON vs 补丁后真光锥对比", fontsize=10.3, fontweight="bold", color=NAVY)
    ax.set_ylim(-0.48, 1.05)
    ax.grid(True, ls="--", alpha=0.4)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="lower right", bbox_to_anchor=(1.0, 0.19), fontsize=7.3, frameon=True, facecolor="white")

    # (C) Live Before-vs-After Verification on Clifford 3D Rotation & KV Conservation
    ax = axes[1, 0]
    metrics = [
        "Clifford 3D 旋转\n轴向误差 (越低越好)",
        "KV 驱逐守恒偏差\n|act+ev-pos| / 4",
        "Quat 记忆读出范数\nreadout_w L2 (×10)",
        "快权重范数 vs 声称上限\n(实际16.61 / 上限10)",
    ]
    before_v = [1.000, 1.000, 0.000, 0.000]  # HEAD: cliff err=1.0; |260+768-1024|/4=1.0; quat norm=0; n/a
    after_v = [0.000, 0.000, 0.500, 1.661]   # v1.3: cliff err=0.0; |260+764-1024|=0; norm=0.05*10=0.5; 16.605/10=1.661

    y5 = np.arange(len(metrics))[::-1]
    ax.barh(y5 + 0.18, before_v, height=0.32, color=CRIMSON, alpha=0.85, label="HEAD (v0.9–v1.2 基线实测)")
    ax.barh(y5 - 0.18, after_v, height=0.32, color=TEAL, alpha=0.90, label="v1.3 工作区补丁实测")
    ax.axvline(1.0, color=AMBER, ls="--", lw=1.3, label="阈值 / 宣称上限参考线 (1.0)")

    ann = [
        (3, 1.00, "1.00 (e3湮灭)", 0.00, "0.00 [已彻底修复]"),
        (2, 1.00, "偏差4 (260+768)", 0.00, "0 [已修: 260+764=1024]"),
        (1, 0.00, "0.00 (死代码)", 0.50, "0.050 [已激活学习]"),
        (0, 0.00, "未检测", 1.661, "16.61 [超限 > 10!]"),
    ]
    for yi, bv, bt, av, at in ann:
        ax.text(bv + 0.04, yi + 0.18, bt, va="center", ha="left", fontsize=7.8, color=CRIMSON, fontweight="bold")
        col_a = CRIMSON if yi == 0 else EMERALD
        ax.text(av + 0.04, yi - 0.18, at, va="center", ha="left", fontsize=7.8, color=col_a, fontweight="bold")

    ax.set_yticks(y5)
    ax.set_yticklabels(metrics, fontsize=8.4, color="#1E293B")
    ax.set_xlabel("归一化实测指标值", fontsize=9.3, fontweight="bold", color=NAVY)
    ax.set_title("(C) 关键漏洞修复前后实测对照（含 v1.3 新检出超限）", fontsize=10.3, fontweight="bold", color=NAVY)
    ax.set_xlim(0, 2.75)
    ax.grid(axis="x", ls="--", alpha=0.4)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper right", fontsize=7.4, frameon=True, facecolor="white")

    # (D) v1.3 28-Layer CUDA QLoRA Training vs Held-Out Validation Loss Curve (Small-N Overfitting Forensics)
    ax = axes[1, 1]
    eps = [0] + [r["epoch"] for r in ft["loss_curve"]]
    tr_l = [ft["train_loss_before"]] + [r["train_loss"] for r in ft["loss_curve"]]
    va_l = [ft["held_out_val_loss_before"]] + [r["held_out_val_loss"] for r in ft["loss_curve"]]

    ax.plot(eps, tr_l, "-o", color=NAVY, lw=2.4, ms=6.2, label="Train Loss (n=21: 3.67 → 0.11)")
    ax.plot(eps, va_l, "-s", color=CRIMSON, lw=2.4, ms=6.2, label="Held-Out Val Loss (n=4: 4.23 → 1.96)")
    ax.axvline(3, color=EMERALD, ls="--", lw=1.4)
    ax.scatter([3], [1.771], color=EMERALD, s=90, zorder=5)
    ax.annotate("最佳泛化点 Epoch 3\nVal Loss = 1.771", (3, 1.771), xytext=(1.2, 0.90),
                arrowprops=dict(arrowstyle="->", color=EMERALD, lw=1.4),
                fontsize=8.2, fontweight="bold", color=EMERALD,
                bbox=dict(boxstyle="round,pad=0.25", facecolor="#ECFDF5", edgecolor=EMERALD))
    ax.annotate("过拟合反弹!\nEp4=2.241, Ep5=1.965", (4, 2.2414), xytext=(3.15, 3.10),
                arrowprops=dict(arrowstyle="->", color=CRIMSON, lw=1.4),
                fontsize=8.1, fontweight="bold", color=CRIMSON,
                bbox=dict(boxstyle="round,pad=0.25", facecolor="#FEF2F2", edgecolor=CRIMSON))

    ax.text(0.03, 0.04,
            "v1.3 QLoRA 实训核验 (196层 / 40.37M参数 / 7.65GB VRAM / 77.05MB safetensors):\n"
            "回忆输出出现实体轻微畸变: 'HyperRogue, Reasoner, Reasoner' 与 'council_r1_a0_ex3_ex3'\n"
            "（因样本仅 21 条且训练 5 轮过拟合；需早停于 Ep3 并扩充多样本集与精确匹配门控）",
            transform=ax.transAxes, fontsize=7.45, color="#1E293B",
            bbox=dict(boxstyle="round,pad=0.26", facecolor="#F8FAFC", edgecolor=BORDER))

    ax.set_xlabel("训练轮次 Epoch (0 = 微调前基线)", fontsize=9.3, fontweight="bold", color=NAVY)
    ax.set_ylabel("交叉熵损失 Cross-Entropy Loss", fontsize=9.3, fontweight="bold", color=NAVY)
    ax.set_title("(D) v1.3 28层 CUDA QLoRA 训练/验证曲线与小样本过拟合取证", fontsize=10.3, fontweight="bold", color=NAVY)
    ax.set_xticks(eps)
    ax.set_ylim(-0.15, 4.65)
    ax.grid(True, ls="--", alpha=0.45)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(loc="upper right", fontsize=7.7, frameon=True, facecolor="white")

    fig.suptitle("独立对抗性交叉验证：HEAD 缺陷现场复现、v1.3 修复实测与残留风险取证",
                 fontsize=13.6, fontweight="bold", color=NAVY, y=0.985)
    save_fig(fig, "fig5_adversarial_forensics.png")


# ==============================================================================
# FIGURE 6: Cross-Platform Compatibility Matrix & P0/P1/P2 Remediation Roadmap
# ==============================================================================
def make_fig6():
    fig = plt.figure(figsize=(15.0, 6.8))
    gs = GridSpec(1, 2, width_ratios=[1.0, 1.35], wspace=0.18)

    # Left: Platform Matrix
    ax1 = fig.add_subplot(gs[0])
    mods = [
        "hyperworld + CUDA sm_89",
        "DAS-AGI / rust (v0.4–0.5)",
        "hyperworld_lean (4.36.0)",
        "hyperworld/qsystem (v0.8)",
        "rust_live_llm (v0.9–v1.3)",
        "hyperssm_massive_qsim",
        "DAS-AGI / das_agi",
        "H2Q-Transformer",
        "DAS-AGI / btec (Metal/SHM)",
        "DAS-AGI / dasmind (I8MM)",
        "DAS-AGI / native + native_aot",
    ]
    mat = np.array([
        [3, 2],
        [3, 3],
        [3, 3],
        [3, 2],
        [2, 2],
        [2, 2],
        [2, 2],
        [1, 1],
        [0, 3],
        [1, 3],
        [0, 3],
    ])
    labels_txt = {
        (3, 0): "实机全通过", (3, 1): "原生支持",
        (2, 0): "可运行(含瑕)", (2, 1): "需适配/含瑕",
        (1, 0): "部分降级/崩溃", (1, 1): "仍有缺陷",
        (0, 0): "平台阻断", (0, 1): "M4 专属",
    }
    cmap_p = matplotlib.colors.ListedColormap(["#DC2626", "#F59E0B", "#38BDF8", "#15803D"])
    ax1.imshow(mat, cmap=cmap_p, vmin=0, vmax=3, aspect="auto")
    ax1.set_xticks([0, 1])
    ax1.set_xticklabels(["Windows x86_64\n+ RTX 4070 Ti SUPER\n(本机实测)", "Apple Silicon M4\n+ Metal / SME2 / I8MM\n(设计目标)"],
                        fontsize=8.9, fontweight="bold", color=NAVY)
    ax1.xaxis.tick_top()
    ax1.set_yticks(np.arange(len(mods)))
    ax1.set_yticklabels(mods, fontsize=8.7, color="#1E293B")
    ax1.set_xticks(np.arange(-0.5, 2, 1), minor=True)
    ax1.set_yticks(np.arange(-0.5, len(mods), 1), minor=True)
    ax1.grid(which="minor", color="white", lw=2.2)
    ax1.tick_params(which="minor", bottom=False, left=False, top=False)
    for sp in ax1.spines.values():
        sp.set_visible(False)

    for i in range(len(mods)):
        for j in range(2):
            v = mat[i, j]
            txt = labels_txt[(v, j)]
            if i == 9 and j == 0:
                txt = "仅Python降级"
            if i == 7 and j == 0:
                txt = "T=256崩溃/满秩"
            if i == 4 and j == 0:
                txt = "v1.3已通(未提交)"
            if i == 5 and j == 0:
                txt = "代码已修/JSON旧"
            tcol = "white" if v in (0, 3) else "#0F172A"
            ax1.text(j, i, txt, ha="center", va="center", color=tcol, fontsize=8.3, fontweight="bold")

    ax1.set_xlabel("(A) 跨硬件平台实测兼容性矩阵", fontsize=10.5, fontweight="bold", color=NAVY, labelpad=10)

    # Right: P0 / P1 / P2 Remediation Roadmap (Clean wrapping, zero overflow)
    ax2 = fig.add_subplot(gs[1])
    ax2.axis("off")
    ax2.set_xlim(0, 100)
    ax2.set_ylim(0, 100)

    tiers = [
        ("已完成并待提交：v1.3 工作区 P0 止血修复（已实测生效）", EMERALD, "#ECFDF5", 98, 28, [
            "[已修] rust_live_llm: X-HyperWorld-Token 鉴权、KV 精准守恒(260+764=1024)、防复读门控。",
            "[已修] das_agi: clifford.py 改为标准 R v R†(误差 0.0)；code_sandbox.py 改为 AST + 隔离进程。",
            "[已修] H2Q-Transformer: 修复 .transpose(1,2) 与 UTF-8 流；hyperssm: 修复 R_xx 真光锥与 max_deg≤3。",
            "[待办] 评审并 git commit 上述 18 个跨仓工作区变更，避免线上 HEAD 与本地状态脱节。",
        ]),
        ("P1 残留正确性与实验一致性纠偏（高优先级）", AMBER, "#FFFBEB", 67, 31, [
            "1. rust_live_llm v1.3: 修复 fast_weight_norm_clamped_le_10 实测 16.61>10 的裁剪失效。",
            "2. QLoRA 28层微调: 扩充训练集(摆脱 n=21 小样本过拟合)、早停于 Ep3 并收紧精确匹配门控。",
            "3. hyperssm_massive_qsim: 重跑 run_all_experiments.py 更新磁盘旧 JSON 与配图，披露噪声态 96.9% L2 丢弃。",
            "4. H2Q-Transformer: 改为 RoPE/动态位置编码修复 T=256 崩溃，核查秩-384与 r/norm 门控退化。",
        ]),
        ("P2 形式化契约闭环与可移植性工程加固（中期建设）", TEAL, "#F0FDFA", 33, 30, [
            "1. Lean 4 与 Rust 契约绑定: 通过共享规格与属性测试将 28 条控制流定理落到运行时断言，消除 AgentAutoVerified 警告。",
            "2. 去硬编码与筛法加速: 将 multi_sage.rs 中 D:\\manhua 路径改为环境变量配置；为 Fan-Factory 补齐真 CUDA 筛法。",
            "3. 数据与仓库治理: 清理 data_wikitext103_full 中冗余的 157 MB .part 文件，并在根 README 明示 M4/Windows 边界。",
        ]),
    ]
    for hdr, col, bg, y_top, h, lines in tiers:
        ax2.add_patch(FancyBboxPatch((0.8, y_top - h), 98.4, h,
                                     boxstyle="round,pad=0.25,rounding_size=1.2",
                                     facecolor=bg, edgecolor=col, lw=1.3))
        ax2.add_patch(FancyBboxPatch((0.8, y_top - 5.2), 98.4, 5.2,
                                     boxstyle="round,pad=0.0,rounding_size=0.9",
                                     facecolor=col, edgecolor="none"))
        ax2.text(2.8, y_top - 2.6, hdr, color="white", fontsize=8.9, fontweight="bold", va="center")
        body = "\n".join(lines)
        ax2.text(2.6, y_top - 6.8, body, color="#0F172A", fontsize=7.65, va="top", linespacing=1.42)

    ax2.text(50, -3.5, "(B) v1.3 整改验收与后续 P1 / P2 工程路线图", fontsize=10.5,
             fontweight="bold", color=NAVY, ha="center", va="top")

    fig.suptitle("跨硬件平台兼容性边界与分级工程整改路线图（2026-12-04 实时版）",
                 fontsize=13.8, fontweight="bold", color=NAVY, y=1.02)
    save_fig(fig, "fig6_platform_and_remediation.png")


if __name__ == "__main__":
    print("Regenerating all 6 publication-grade figures (v1.3 live edition)...")
    make_fig1()
    make_fig2()
    make_fig3()
    make_fig4()
    make_fig5()
    make_fig6()
    print("ALL 6 FIGURES REGENERATED SUCCESSFULLY.")
