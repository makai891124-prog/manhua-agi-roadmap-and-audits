# Manhua AGI Engineering Roadmap, Audits & Resource Catalog

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

This repository open-sources the previously unpublished engineering roadmap, adversarial verification receipts (`T01`–`T22`), transfer/commercial feasibility review, cross-validation audits, and offline local resource index for the `D:\manhua` research ecosystem.

## 项目价值与本地自主进化路线

[25 个开源项目综合价值评估](research/portfolio-2026-12-17/PORTFOLIO.md) · [本地自主进化系统开发路线](research/portfolio-2026-12-17/ROADMAP.md) · [PDF、分项报告与复算资料](research/portfolio-2026-12-17/)

## 数学审计与修复

- [五项优先修复与交叉复核](research/math-fixes-2026-12/INDEX.md) · 2026-12-17 · 七个实现仓库、Lean 4 证明、真实权重回放与逐项复现入口
- [初审及研究方向](research/math-audit-2026-12-16/INDEX.md) · 2026-12-16 · 25 个仓库的修复前快照

## Contents

| Path | Description |
|---|---|
| [`manhua_agi_roadmap/`](manhua_agi_roadmap/) | Verifiable local AGI engineering roadmap ([`ROADMAP.md`](manhua_agi_roadmap/ROADMAP.md), [`ROADMAP.pdf`](manhua_agi_roadmap/ROADMAP.pdf)), 22-card dependency backlog ([`BACKLOG.json`](manhua_agi_roadmap/BACKLOG.json)), sample mission ([`MISSION_001.json`](manhua_agi_roadmap/MISSION_001.json)), machine-verified task receipts (`receipts/T01.json`–`T22.json`, live 3-seed `t21_live_3seed_report.json`, live `t18_live_report.json`), and sealed evaluation sets (`sealed_eval/`). |
| [`manhua_transfer_review/`](manhua_transfer_review/) | Independent academic, engineering, and transfer evaluation ([`REPORT.md`](manhua_transfer_review/REPORT.md), [`REPORT.pdf`](manhua_transfer_review/REPORT.pdf)) and paired local probe data ([`agent_probe.json`](manhua_transfer_review/agent_probe.json)). |
| [`LOCAL_RESOURCE_GUIDE.md`](LOCAL_RESOURCE_GUIDE.md) & [`local_resource_guide/`](local_resource_guide/) | Offline cross-repository inventory, searchable static HTML navigator (`local_resource_guide/index.html`), file/module/project CSVs, and verification JSONs. |
| [`manhua_projects_report/`](manhua_projects_report/) | Technical overview report (`manhua_projects_overview_report.pdf`, LaTeX source, and figure scripts). |
| [`d_manhua_cross_validation_audit.md`](d_manhua_cross_validation_audit.md) & [`.pdf`](d_manhua_cross_validation_audit.pdf) | Historical cross-validation audit documenting verified strengths and explicit negative findings. |

## Epistemic & Privacy Boundaries
- **Strictly public-safe:** Contains zero API keys, tokens, credentials, private runtime states (`live_llm_state/`), third-party model weights (`models/`), or large external datasets (`data_wikitext103*`).
- **Honest status reporting:** All negative empirical results (e.g., `T21` 3-seed live experiment retaining the simpler baseline; `T22` honestly marked `BLOCKED_EXTERNAL_QUARTERLY_HUMAN_BASELINE` with `is_agi_certificate = false`) are preserved verbatim without cherry-picking.

## Related Repositories
- Unified Autonomous Mission Runtime (`T01`–`T22` implementation): https://github.com/makai891124-prog/DAS-AGI
- Unified Local Quantum-Inspired Self-Iterating System (TCOP + Lean 4 + H-LoRA): https://github.com/makai891124-prog/das-unified-ql-agi
- HyperSSM Massive Quantum Simulation Prototype: https://github.com/makai891124-prog/hyperssm-massive-qsim
- Hypercomplex Matrix Theory & Local AGI: https://github.com/makai891124-prog/das-hypercomplex-matrix-agi
- Möbius Forcing & Lattice Confinement: https://github.com/makai891124-prog/das-mobius-forcing-confinement
