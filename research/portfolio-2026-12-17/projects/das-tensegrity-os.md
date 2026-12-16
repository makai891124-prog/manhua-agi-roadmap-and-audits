# 小模型训练与低显存序列计算

2026-12-17　·　[组合评估与评分依据](../PORTFOLIO.md)　·　[开发路线](../ROADMAP.md)

**das-tensegrity-os**　/　验证　/　非分叉　/　MIT　/　1 星

**目标 77　研究偏好 78　交付偏好 76**

研究 4/5 · 工程 4/5 · 自主 4/5 · 商业 3/5 · 开放 4/5

**作为能够自己训练、逐词解释、随时替换的学习底座保留。先恢复可信学习曲线，再谈压缩和推理速度。**

### 可以核查的成果

分块遗忘与全批路由改为逐词衰减和单序列历史秩。6 项测试覆盖逐步对照、梯度和 CUDA。此前 BF16 逆向重构会使参数梯度最大差达到约 0.0523，新路径改为分块保存入口重算。

### 主要限制

逆变换成立并不保证保辛或硬路由浮点稳定。混合精度检查点随层数增长，旧显存、困惑度和激活率都要重测。训练与导出后端还需同输入逐词对齐。

### 使用者与商业路径

适合做弱硬件上的轻量预测器、失败分类器和路由器。对客户的有效指标是同样准确率下的内存、等待和能耗，模型名字与理论位宽并不直接转化为节约。

### 下一项验收

取一个固定中文与代码混合小语料，按文档隔离，跑等训练 token 的普通 Transformer、逐步递推与分块模型。发布 3 个种子的 NLL、实测峰值和吞吐。质量或资源均无优势时保留为研究后端。

[源码 2e6d38d71](https://github.com/makai891124-prog/das-tensegrity-os/tree/2e6d38d71e6b62deea61ee579286ff5fed522048)　[数学初审](https://github.com/makai891124-prog/das-tensegrity-os/blob/2e6d38d71e6b62deea61ee579286ff5fed522048/research/math-audit-2026-12-16/REPORT.md)　[修复与复测](https://github.com/makai891124-prog/das-tensegrity-os/blob/2e6d38d71e6b62deea61ee579286ff5fed522048/research/math-fixes-2026-12/REPORT.md)
