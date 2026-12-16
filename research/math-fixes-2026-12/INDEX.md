# 五项数学问题的修复与交叉验证

2026-12-17 · [25 库初审](../math-audit-2026-12-16/INDEX.md) · [固定版本与文件哈希](manifest.json) · [证明复核](verify.py) · [独立压力测试](cross_check.py)

**最影响实验结论的三点**　两套语言模型已消除已知的未来信息路径，原困惑度和持续学习排名需要重测。投机解码已修复拒绝后的重复抽样，但真实权重上两种执行路径仍会分叉，贪婪模式默认保持串行。稀疏模拟不再把极小的平方质量损失当作精确证书。在部分大电路上，现有估计仍不足以比较两套校准。

本轮按初审列出的五项优先问题处理。四个智能体分别负责主审与实现、语言模型、解码、量子模拟。语言模型组反向复核扩秩和类比，主审用额外前缀、独立复振幅、逆变换和存档样例复测。解码与量子组交换验证。各组共享工作区，属于同一模型分工，不能替代外部同行评议。

## 固定版本与验收结果

点击项目名打开对应版本的中文报告。提交列显示具体改动。测试列按项目主测试命令统计，合计 **139 项通过**，包含原有测试。参数化循环、随机电路、独立脚本和模型回放不再计入。

|项目与分报告|提交|主测试|Lean 声明|核心验收|
|---|---|---:|---:|---|
|[das-tensegrity-os](https://github.com/makai891124-prog/das-tensegrity-os/blob/2e6d38d71e6b62deea61ee579286ff5fed522048/research/math-fixes-2026-12/REPORT.md)|[2e6d38d71](https://github.com/makai891124-prog/das-tensegrity-os/commit/2e6d38d71e6b62deea61ee579286ff5fed522048)|6|[5](https://github.com/makai891124-prog/das-tensegrity-os/blob/2e6d38d71e6b62deea61ee579286ff5fed522048/research/math-fixes-2026-12/Proof.lean)|逐词遗忘、历史路由、混合精度梯度|
|[das-autoevolve-agi](https://github.com/makai891124-prog/das-autoevolve-agi/blob/6f2983fad55ae6f3fdfa364961ff86295685a1f6/research/math-fixes-2026-12/REPORT.md)|[6f2983fad](https://github.com/makai891124-prog/das-autoevolve-agi/commit/6f2983fad55ae6f3fdfa364961ff86295685a1f6)|10|[6](https://github.com/makai891124-prog/das-autoevolve-agi/blob/6f2983fad55ae6f3fdfa364961ff86295685a1f6/research/math-fixes-2026-12/Proof.lean)|方向门与分集留出评估|
|[qwen4-hyperstream](https://github.com/makai891124-prog/qwen4-hyperstream/blob/723df42a874419e94cfb525a60aee5dc8c8350b5/research/math-fixes-2026-12/REPORT.md)|[723df42a8](https://github.com/makai891124-prog/qwen4-hyperstream/commit/723df42a874419e94cfb525a60aee5dc8c8350b5)|17|[4](https://github.com/makai891124-prog/qwen4-hyperstream/blob/723df42a874419e94cfb525a60aee5dc8c8350b5/research/math-fixes-2026-12/Proof.lean)|目标回放、缓存、终止和串行保护|
|[das-unified-ql-agi](https://github.com/makai891124-prog/das-unified-ql-agi/blob/1448992b0c0e0465dedb5d41799966252a474a7c/research/math-fixes-2026-12/REPORT.md)|[1448992b0](https://github.com/makai891124-prog/das-unified-ql-agi/commit/1448992b0c0e0465dedb5d41799966252a474a7c)|16|[4](https://github.com/makai891124-prog/das-unified-ql-agi/blob/1448992b0c0e0465dedb5d41799966252a474a7c/research/math-fixes-2026-12/Proof.lean)|截断与算术预算、缺参考时拒绝通过|
|[hyperssm-massive-qsim](https://github.com/makai891124-prog/hyperssm-massive-qsim/blob/fb1a2f63cd669322a2f891a1d89ad27521f9a91b/research/math-fixes-2026-12/REPORT.md)|[fb1a2f63c](https://github.com/makai891124-prog/hyperssm-massive-qsim/commit/fb1a2f63cd669322a2f891a1d89ad27521f9a91b)|6|[4](https://github.com/makai891124-prog/hyperssm-massive-qsim/blob/fb1a2f63cd669322a2f891a1d89ad27521f9a91b/research/math-fixes-2026-12/Proof.lean)|噪声与多重剪枝的观测区间|
|[QRLM-CUDA](https://github.com/makai891124-prog/QRLM-CUDA/blob/69548375176141e1444ccbec8920a6d5386be2d7/research/math-fixes-2026-12/REPORT.md)|[695483751](https://github.com/makai891124-prog/QRLM-CUDA/commit/69548375176141e1444ccbec8920a6d5386be2d7)|5|[5](https://github.com/makai891124-prog/QRLM-CUDA/blob/69548375176141e1444ccbec8920a6d5386be2d7/research/math-fixes-2026-12/Proof.lean)|新增参数更新、旧存档与恢复|
|[DAS-AGI](https://github.com/makai891124-prog/DAS-AGI/blob/2fd602ec4f1fba43ca4d799bfa5b7fbc285f3948/research/math-fixes-2026-12/REPORT.md)|[2fd602ec4](https://github.com/makai891124-prog/DAS-AGI/commit/2fd602ec4f1fba43ca4d799bfa5b7fbc285f3948)|79|[5](https://github.com/makai891124-prog/DAS-AGI/blob/2fd602ec4f1fba43ca4d799bfa5b7fbc285f3948/research/math-fixes-2026-12/Proof.lean)|双侧旋转及退化输入|

### 1. 两库语言模型的因果性

- **原质询**　即使注意力有因果掩码，整块遗忘率、批内路由及整窗方向门仍能让后文影响前缀。单测模块或只截短一次，可能漏掉块首与批伙伴效应。
- **修改**　按词递推衰减，用下三角求解保留分块执行。按单序列历史窗口决定跳过，同分专家采用稳定顺序。适配时只读当前及过去的查询，支持段更新在查询评分之前完成。两库须一起更新。
- **复测**　分别扰动后缀、截短、替换同批样本，在长度 1–4 和 31、32、33、63、64、65 等处比较。CUDA 小模型主干最大前缀差约 $1.04\times10^{-6}$，演化模型适配后约 $5.07\times10^{-7}$。独立脚本把序列延到 259，换行位置并用全 7 后缀，两个模型各 26 次比较，CPU 最大差分别约 $4.32\times10^{-7}$ 和 $8.42\times10^{-7}$。
- **交叉审计带来的变化**　逆向减法在 BF16 下可能翻转硬路由，曾出现约 0.0523 的梯度差。混合精度改为按块保存入口、反向重算，检查点数量随深度线性增长。FP32 仍保留可逆路径。新增留出评估 v2 将校准、保护评估、支持与查询分开，逐集计算遗忘正部。跨语料重叠仍须由数据提供方检查。原演化门禁与历史分数保留，尚未重新训练或重排冠军。

### 2. 投机解码的抽样与整模型分叉

命中草稿就交付，拒绝则保留已抽到的目标 token。此前拒绝后再次抽样，二元均匀分布下会把普通草稿的命中概率从 $1/2$ 提高到 $3/4$。现在拒绝路径携带原目标并回滚草稿位置，终止、流式和预算逻辑共享同一交付过程。交叉审计还修复了跨 token 停止串提前输出的问题。短序列枚举覆盖 2,430 种输入、预算和模式组合。

**整模型实测**　同一 25 个输入 token、24 个输出 token、33 个 FP8 权重分片。比较位置从 1 起算。[原始回放记录](https://github.com/makai891124-prog/qwen4-hyperstream/blob/723df42a874419e94cfb525a60aee5dc8c8350b5/research/math-fixes-2026-12/cuda_greedy.json)含两版可执行文件指纹和 12 次运行。权重不随报告分发。

|受控变化|观察|可下结论|
|---|---|---|
|相同冷启动配置重复运行|24 个 ID 相同|该提示下能复现|
|串行冷启动与专家预热|第 19 个分叉|预热或伴随的分派变化就可能改变输出|
|固定预热，串行与显式实验性 MTP|第 15 个分叉，实验组 14 次草稿、10 次命中|无法声称整模型逐 token 等价|
|固定路由专家在 CPU，其他计算仍用 CUDA|24 个相同，实验组 15 次草稿、9 次命中|值得继续查设备与迁移策略，单提示不能定位唯一原因|
|预热串行与仅 `--enable-mtp` 的贪婪保护|24 个相同，均 23 次前向、0 次草稿|确认回退生效，不能把它当成投机路径的成功样例|

贪婪成对前向需要另加 `--experimental-greedy-mtp`。随机模式的交付证明以给定的目标抽样为前提。若成对与串行推理得到的条件分布不同，交付正确也不能保证端到端同分布。后续先在分叉前保存每层 top-2 间距、专家驻留设备和路由顺序，再改变一个因素重复试验。

### 3. 两个稀疏 Pauli 模拟器的误差证书

每次删除的非零系数绝对值、浮点传播和读出舍入分别记账。`no_truncation`、`certifies_exact`、`within_tolerance` 与独立参考验证分别回答不同问题。统一框架无独立参考时返回未验证。交叉复查发现空电路在保留条数为零时能绕过过滤，现已加入回归。

- 100 次小角旋转、只留一项时，累计删除平方质量约 0.02437，观测偏差却约 0.98774。保守绝对预算约 1.56118，覆盖相干累积。19 位长序列也不再被错误放行。
- `cross_check.py` 直接演化三比特复振幅。种子 903、200 个 24 门电路、3 组筛选设置、2 个传播器，共 1,200 次比较。全部落在预算及参考计算 $2\times10^{-13}$ 裕量内。114 次预算为零，220 次区间覆盖整个 $[-1,1]$，最大观测绝对误差约 0.82565。测试裕量不参与产品判定。
- 50 位含 T 门及 127 位校准压力样例也出现全区间。建议下一步同时评价界的覆盖率和宽度。先按反对易 Pauli 组计算组内平方和开根号，再在组间相加，并对比额外时间。尚未实现这项收紧策略。

### 4. QRLM-CUDA 的动态扩秩与恢复

共享 A 从零开始，局部 B 从带符号置换矩阵开始。新增项初始输出为零，A 仍有一阶学习通路。按对象身份去重后向 AdamW 增加新组，旧组保留顺序与矩估计。CPU、CUDA AMP 以无权重衰减的两层小模型连续扩秩，每轮 5 个新张量两步后全部更新。交叉复核进一步检查旧单组存档、已衰减的学习率、同形参数顺序及上限。模拟训练从 2,999 步旧存档进入真实扩秩分支，最佳与定期存档均恢复到下一步 3,001。旧版未保存的新参数动量无法恢复。未检验完整数据流与随机状态的逐步复现。

### 5. DAS-AGI 的 Clifford 类比

用双侧旋转子作用替换单侧乘法后，$e_1\to e_2$ 时 $e_3$ 保持原值。与显式矩阵双侧作用比对后，二审再对接近反向的输入交换两源，发现初版逆变换误差约 $6.27\times10^{-4}$。改用和、差方向组成的对称标架后，独立脚本 1,200 次九维反演最大误差约 $4.00\times10^{-15}$。三维及以上严格反向时平面不唯一，约定确定性半转并给零分。几何可靠度的语义解释仍需独立标注集。

## Lean 核验边界

Lean 4.36.0 编译七份独立的 `Proof.lean`，再用 `leanchecker --fresh` 分目录重检。共 **33 条具名定理声明**，两库共用的量子误差引理按文件分别计数。其中 7 条无公理依赖，其余只涉及 Lean 标准的 `propext`、`Quot.sound` 或 `Classical.choice`。没有自定义公理和 `sorry` 占位。每份源码保留 `#print axioms`。

|已经证明|仍由实现、测试或实验承担|
|---|---|
|历史读出与状态递推、前缀不变性、校准包络和分集遗忘不等式|浮点并列、显存、真实泛化和语料隔离|
|给定抽样时逐 ID 交付与任意有限票数事件质量相等|条件 logits、随机数生成及缓存数值一致性|
|有界响应和定点残差模型的累计误差界、零预算、判定及局部收缩|各量子门的完整矩阵语义、浮点与数学库实现|
|新增身份无遗漏、顺序保留、零项不变、一阶增量|PyTorch 对象、优化器状态、训练收敛|
|正交标架上的双侧乘法、保长、逆与方向对齐|数值构造标架、近退化阈值和语义有效性|

## 复现

将清单中的七个仓库按原名放在同一个父目录，检出各自 `commit`。请用干净副本，避免覆盖正在开发的分支。准备 Git、Python、项目各自的依赖、Elan 与指定 Lean 工具链。以下命令从本报告所在目录运行，将 `ROOT` 替换为七库的父目录。

```sh
python -B verify.py ROOT --fresh --jobs 2
python -B cross_check.py ROOT
```

第一条检查提交、已跟踪文件状态和本轮改动文件的 SHA-256，然后在独立临时目录编译与重检证明。第二条需要 NumPy、PyTorch 和相关仓库依赖，执行独立数值复测。七库主测试另按 [manifest.json](manifest.json) 的 `suite_command` 从各仓库根目录运行，CUDA 与真实权重回放条件见分报告。上一轮检查脚本有意断言旧反例，复现历史结果请使用清单中的 `base`。

各项目中的代码、验证数据、证明与报告随对应仓库的许可证发布。
