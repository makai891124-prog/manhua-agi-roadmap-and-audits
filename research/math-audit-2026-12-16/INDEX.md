# 25 个公开项目的数学审计与研究建议

2026-12-16 · makai891124-prog · [项目表](review.tsv) · [复核清单与版本](manifest.json) · [本仓库评估报告](REPORT.md)

## 建议先做的三个决定

**先修复影响实验结论的错误。** 四处改动最紧迫。语言模型必须通过同前缀换后缀测试，投机解码必须交付目标分布的样本，动态扩秩须让新参数真正更新，稀疏量子模拟要单独给出观测偏差界。修复前保留已有测量及其适用条件，暂停用这些数字推断无损、持续学习或通用量子优势。本批提交只新增研究、审计和复核材料，没有替换生产算法、权重或旧报告。

**优先发展有精确证书的研究。** 八元数左乘复合、射影设计与有限群、四维零锥重建、稀疏模拟误差及重复码相关性有可审查的最小问题。价值判断依据是能否明确量词、独立复算、给出失败条件以及能否服务多个项目。这里的“高”代表值得继续研究，未给论文真实性、发表概率或产品能力打分。

**把已通过的检查保留下来。** 例如 HDC 的 4440 次查询确实全部命中，九位 IQP 的 512 个振幅与独立计算逐一一致。旧版 H2Q 的注意力隔离结论已经不能套用到本次提交。这些正面证据与各自的失败样例应同时进入下一版回归测试。

## 范围与方法

本次以已登录 GitHub 账号的 owner 清单为准，两次清点均为 25 个公开仓库，组织成员列表为空。每项按本次新增材料之前的主分支快照核对。19 个项目有本地顶层版本。另取 gr-qc、H2Q-Evo、H2Q-MicroStream、HyperSSM、QRLM-CUDA、rlm 的远程内容。项目归属指仓库管理关系，原作者、镜像、上游论文、依赖与第三方许可均按原项目记录。

由四个智能体分工。基础组和物理组互为第二评审，模型组和系统组互为第二评审。各自从源码或命题类型提出质询，主审用证明、反例或复跑裁决。总编再次运行各项目的检查脚本。下表每行给出一项关键质询，点击项目查看完整论证、原始位置、复现指令、限定条件和进一步方向。各角色使用相同模型，结果不等于独立实验室复现或期刊同行评审。

**证据分层。** 一般命题需要推导或形式化证明。整数系数全展开能核实特定恒等式，有限样例只能证明存在性或否定全称命题。存档复算只核实记录之间的一致性，不能认证硬件来源。源码探针运行在选定参数上，不能估计真实部署的平均影响。检查程序通过也可能表示成功重现了缺陷。

## 逐项裁决

### 代数与证明

|项目与分报告|研究价值与优先级|二审质询|裁决与证据|下一步|
|---|---|---|---|---|
|[DAS-AGI](https://github.com/makai891124-prog/DAS-AGI/blob/dbbb01638ff0f03ea92ab651be623713b4a18253/research/math-audit-2026-12-16/REPORT.md)|高，群词精确基准|缺少符号位足以解释差距吗|均匀长度 12 的商群最佳读出为 2080/4096。三维类比另有高置信零输出|同容量查表对照，旋转换双侧作用|
|[das-distinction-foundations](https://github.com/makai891124-prog/das-distinction-foundations/blob/83dc66f68072ac3293dd6c72ab621de7d8373044/research/math-audit-2026-12-16/REPORT.md)|高，记忆写入的局部最优解|误差乘子是否恒收缩|单位键步长 3 放大残差。固定方向且计入旧键损失时有闭式最优步长|按键相关性比较新旧残差|
|[das-hypercomplex-matrix-agi](https://github.com/makai891124-prog/das-hypercomplex-matrix-agi/blob/4921e4f139b7c7c5484b279b60f450f528d9e07b/research/math-audit-2026-12-16/REPORT.md)|高，八元数扫描的精确误差谱|左乘算子能否合并为一次标量左乘|非退化时差算子的四个非零奇异值均为虚部平行四边形面积的两倍|用投影误差和算子预算做分块合并|
|[finite-simple-group-obstruction-forcing](https://github.com/makai891124-prog/finite-simple-group-obstruction-forcing/blob/997ff6cedcf9d061b3c3f32edf6c616a3306e87a/research/math-audit-2026-12-16/REPORT.md)|高，轨道和矩的可执行证书|矩表能否来自实际群轨道|从正二十面体恢复 60 个保向置换，12 射线六阶矩超出 1/2100|推广实指数单交叉证明并核验更大轨道|
|[das-mathpy-universal-toolkit](https://github.com/makai891124-prog/das-mathpy-universal-toolkit/blob/cb1ad00cd976dac629cfd09565cfacb7cc8a77f1/research/math-audit-2026-12-16/REPORT.md)|中高，有用的回归库|不同轨迹的安全和收缩能否合并|干净轨迹的 Lyapunov 性质不保证受扰轨迹安全。64 步几何和界约 0.03628|逐步输出同轨迹安全裕量|
|[mathpy](https://github.com/makai891124-prog/mathpy/blob/eeea77e048669beec288e19728f15686a17872ba/research/math-audit-2026-12-16/REPORT.md)|高，证明与稿件的版本对齐|目录收录等于证明覆盖吗|748 稿中 196 同时命中 YAML 来源与范围页。未将配置数计作已证明命题|优先核查 032、382–384 的外部推论和缺失前提|
|[das-self-evolving-orchestrator](https://github.com/makai891124-prog/das-self-evolving-orchestrator/blob/8be29f488923bef3f72b290d1fe249c66521f8b2/research/math-audit-2026-12-16/REPORT.md)|高，离散不确定性与有限博弈|固定函数族能否推出动态结构下界|GF(4) 的 256 种观测映射符合精确计数式。完整渐近结论仍依赖外部证明|补状态转移、字长与多轮归纳的形式类型|

### 量子与物理

|项目与分报告|研究价值与优先级|二审质询|裁决与证据|下一步|
|---|---|---|---|---|
|[gr-qc](https://github.com/makai891124-prog/gr-qc/blob/47e1687a1cd08757fc80e2c81fe171a6dd86ecf9/research/math-audit-2026-12-16/REPORT.md)|高，局部重建。宇宙学外推待检|零锥约束能唯一确定什么|四维对称型九个读数留下一个度规方向。3-4-5 混合方向最坏分量常数为 5/2|形式化噪声界，独立检查五篇的额外公理|
|[das-mobius-forcing-confinement](https://github.com/makai891124-prog/das-mobius-forcing-confinement/blob/f4c521d729116766c60d1c4bafe41a51141a6493/research/math-audit-2026-12-16/REPORT.md)|高，原始计数可重算|面积律能排除读出误差吗|四批各 4096 次测量可重建斜率，固定区域校准残差均小于 1.2 个标准误|等面积异周长与等周长异面积盲测|
|[das-quantum-advantage](https://github.com/makai891124-prog/das-quantum-advantage/blob/59b73e2620a9fd5e4edf99ea4677310ffc665f6f/research/math-audit-2026-12-16/REPORT.md)|高，结构化振幅算法|贪心覆盖和碰撞矩能否证明最优或优势|九位实例覆盖 3 对最优 2，Rust 函数与整数枚举 512 个振幅全同|按覆盖差与真实成本分层，保留错置标签对照|
|[das-unified-ql-agi](https://github.com/makai891124-prog/das-unified-ql-agi/blob/8cf82c6d8a5513e3730a9763baa9368a022cda22/research/math-audit-2026-12-16/REPORT.md)|急需修正，截断证书价值高|小平方质量能否限制观测误差|19 位对照关闭时精确标记可通过，偏差超过指定容差。单比特族偏差可趋近 2|逐层残差一范数与舍入预算|
|[hyperssm-massive-qsim](https://github.com/makai891124-prog/hyperssm-massive-qsim/blob/b7f190571f65a4a84c03512d8fb98d2df1e4bf25/research/math-audit-2026-12-16/REPORT.md)|高，稀疏模拟的失败边界|小系数是否意味着无关|1024 项合计平方质量 1/1024，源码裁剪后的期望偏差为 1|按可观测量和传播深度报告误差|
|[quat-qec-sim](https://github.com/makai891124-prog/quat-qec-sim/blob/9bccf595766a1dbb4ede3db9ce51ab611e5e0e87/research/math-audit-2026-12-16/REPORT.md)|高，重复码相关性研究|长时偏差能否归因于净相干项|特定窗口的非同质尾比为 0.381315，循环错位中位数为 0.947638|改变索引、噪声与综合征，检验同轮相关性|
|[quat-qft-sim](https://github.com/makai891124-prog/quat-qft-sim/blob/c225559f257cbb6562d5622e87a5d079a6baf4bb/research/math-audit-2026-12-16/REPORT.md)|高，商空间闭合与数值误差|函数复合是否证明浮点折叠等价|同一正交变换在有理数下得 5，binary32 两种路径得 0 与 5|分开关系理想保持、量化和实机误差|

### 模型与计算

|项目与分报告|研究价值与优先级|二审质询|裁决与证据|下一步|
|---|---|---|---|---|
|[HyperSSM](https://github.com/makai891124-prog/HyperSSM/blob/63a59398fc15516e5105d38b59f26a6133f0b98a/research/math-audit-2026-12-16/REPORT.md)|高，顺序与计算量基准|交换乘子是否排除所有顺序记忆|仿射写入可以区分次序。当前 1024 长扫描累计 9217 个乘积位置|比较总工作量线性的扫描和现有实现|
|[H2Q-Transformer](https://github.com/makai891124-prog/H2Q-Transformer/blob/80f599ce63934f59798230aa5e8ec69771b1a3ee/research/math-audit-2026-12-16/REPORT.md)|中高，注意力与径向激活|旧报告的局部隔离还能复现吗|当前版本已转置，首 token 改变末端。径向变换缩幅，四元数组布局要核对|交错布局和随机分组的等预算比较|
|[H2Q-MicroStream](https://github.com/makai891124-prog/H2Q-MicroStream/blob/f24638780babca8b01b22c1a0b1b7ea207fdbdd7/research/math-audit-2026-12-16/REPORT.md)|中，低成本序列对照|八个因子是否意味着普通秩八|默认投影实测普通秩 384、重排秩 8，中文码点会被映射为空格|替换可逆字节编码，按完整显存与留出损失评估|
|[H2Q-Evo](https://github.com/makai891124-prog/H2Q-Evo/blob/7fe4a5c444804297d90c445f756f1464afed34ac/research/math-audit-2026-12-16/REPORT.md)|需先修正，适合反例回归|动态门槛和基础群实现可靠吗|Z2 常值复合违反单位律。例中距离返回向量而非标量|群公理穷举，冻结独立验收阈值|
|[QRLM-CUDA](https://github.com/makai891124-prog/QRLM-CUDA/blob/19456d9c221abb35fe1c4498549cc522108c81fb/research/math-audit-2026-12-16/REPORT.md)|需先修正，扩秩可控实验|新参数是否被优化|CPU 最小例三个新增张量有梯度却未更新，正交分量也可使能量放大四倍|注册参数后对照随机注入与固定结构|
|[qwen4-hyperstream](https://github.com/makai891124-prog/qwen4-hyperstream/blob/f8d63c2dcb07825bf2c34bc51310d25d9bef7a79/research/math-audit-2026-12-16/REPORT.md)|急需修正，采样概率与状态回滚|前向减少能否推出输出等价|既有贪婪记录第 11 个 token 分叉。独立重采样分支的单步总变差可达 1/4|复用目标样本并逐前缀核对缓存|
|[das-tensegrity-os](https://github.com/makai891124-prog/das-tensegrity-os/blob/89fe526ee37e5940a46bbd302a4688aeb90c6174/research/math-audit-2026-12-16/REPORT.md)|急需修正，几何和因果检验价值高|可逆是否保辛，整块是否因果|同层逆误差约 6e−8，辛缺陷约 3.99。门控与跳过两条路径均有后缀依赖|单步条件势函数，按前缀冻结门控|
|[das-autoevolve-agi](https://github.com/makai891124-prog/das-autoevolve-agi/blob/20243bed0d5d38cafc0210b676f35fca1658fe18/research/math-audit-2026-12-16/REPORT.md)|急需修正，保留负结果|单集适配是否等同持续学习|G10 测试 PPL 较 G9 高 7.06。保护与评分窗口复用，方向门读取全窗|拆分校准和最终盲测，分开连续及重置协议|
|[das-vital-agi](https://github.com/makai891124-prog/das-vital-agi/blob/3fdfb49c4cad4fb041fa509c479e2a8702645704/research/math-audit-2026-12-16/REPORT.md)|中高，绑定与检索的容量研究|顺序敏感能否排除精确碰撞|原 4440 次检索复现全对。长度 10242 的换位例编码距离为 0|报告候选规模与最小检索间隔，独立分段位置码|
|[rlm](https://github.com/makai891124-prog/rlm/blob/4c04f1006ac6bf2116cf204e14a4d1a52e729e00/research/math-audit-2026-12-16/REPORT.md)|中高，递归资源约束|局部并发和深度能否限制总调用|可复用并发槽位。构造预算例中事后检查可超出 800 token|共享预算预留，模拟后端测试最坏超支|

### 评估与证据

|项目与分报告|研究价值与优先级|二审质询|裁决与证据|下一步|
|---|---|---|---|---|
|[manhua-agi-roadmap-and-audits](REPORT.md)|高，跨仓版本和配对证据|重复种子能否当作独立题目|T21 对当前最佳的净增益集中于一道题，删除后归零|增加新题族并冻结预算与最终盲测|


## 重点研究的交叉分析

### 1　少量截断能否系统性改变观测

[量子学习项目](https://github.com/makai891124-prog/das-unified-ql-agi/blob/8cf82c6d8a5513e3730a9763baa9368a022cda22/research/math-audit-2026-12-16/REPORT.md) 暴露了时间累积风险。将总角度 c 均分给 N 个旋转，每步只留最大项，累计平方质量损失约为 $c^2/N$，偏差却趋于 $1-\cos c$。[大规模模拟项目](https://github.com/makai891124-prog/hyperssm-massive-qsim/blob/b7f190571f65a4a84c03512d8fb98d2df1e4bf25/research/math-audit-2026-12-16/REPORT.md) 暴露了另一种风险。1024 个同号对角串可以让平方质量仅为 1/1024 而零态期望贡献为 1。两个例子分别要求控制**步数**和**相干叠加项数**。

对幺正传播，先合并同类项，将每层残差系数记为 $r_j$。任意归一化态上的期望偏差至多 $\sum_j\|r_j\|_1$。若总共丢弃 M 个非零坐标，Cauchy–Schwarz 再给出 $\sqrt{M\sum_j\|r_j\|_2^2}$。这解释了为什么仅看平方和会漏掉两种风险。可与 [2026 年算子复杂度研究](https://www.nature.com/articles/s42005-026-02789-z) 的先验路线对照。先用已知真值的小电路校准，再优化给定容差下的内存。若区间没有覆盖真值，先停止宣称有保证的精度。

### 2　知道扫描正确，还要知道合并是否正确

[八元数项目](https://github.com/makai891124-prog/das-hypercomplex-matrix-agi/blob/4921e4f139b7c7c5484b279b60f450f528d9e07b/research/math-audit-2026-12-16/REPORT.md) 以整数系数证明差算子 $D=L(a)L(b)-L(ab)$ 满足 $D^\top=-D$ 和 $D^3+4GD=0$，G 是两个虚部的 Gram 行列式。与 $\operatorname{tr}(D^\top D)=16G$ 联用得到最坏误差因子 $2\sqrt G$，非退化时仅有四个非零奇异值。直接复合实矩阵具有结合律，压回一个八元数则有可量化的信息损失。建议让每次压缩返回局部误差预算，并与 [HyperSSM](https://github.com/makai891124-prog/HyperSSM/blob/63a59398fc15516e5105d38b59f26a6133f0b98a/research/math-audit-2026-12-16/REPORT.md) 的串行基准同测。先验证代数路径，再核算计算量。[2026 年八元数张量秩预印本](https://arxiv.org/abs/2608.16649) 关心二元乘法的代价，不能单独解决重括号误差。

[有限群项目](https://github.com/makai891124-prog/finite-simple-group-obstruction-forcing/blob/997ff6cedcf9d061b3c3f32edf6c616a3306e87a/research/math-audit-2026-12-16/REPORT.md) 同样需要把数字表还原为具体对象。正二十面体生成、群作用、Gram 表、阶矩、射影设计逐层可验。下一步对更大的射线集，在提取阶矩之前先检验相位相容性和秩。实指数单交叉推广目前有纸笔推导与部分整数样例，适合作为下一条 Lean 目标。

### 3　有限观测何时能识别物理参数

[五篇物理论文](https://github.com/makai891124-prog/gr-qc/blob/47e1687a1cd08757fc80e2c81fe171a6dd86ecf9/research/math-audit-2026-12-16/REPORT.md) 中，第三篇的局部零锥条件可化为十维对称型空间上的九条独立线性约束。它们仅能固定到一个度规倍数。对给定 3-4-5 设计，逐分量重建误差常数 5/2 可达，在受限设计族中等权方向可降到 $1+\sqrt2$。这不解决观测如何转化为读数、场方程的其余假设或积分常数。[有向到达时间的重建研究](https://arxiv.org/abs/2611.14554) 可用来比较时钟与坐标假设。

[格点禁闭实验](https://github.com/makai891124-prog/das-mobius-forcing-confinement/blob/f4c521d729116766c60d1c4bafe41a51141a6493/research/math-audit-2026-12-16/REPORT.md) 也有可识别性问题。读出翻转和物理翻转都能产生面积相关衰减。优先改变几何形状并做独立标定。[重复码](https://github.com/makai891124-prog/quat-qec-sim/blob/9bccf595766a1dbb4ede3db9ce51ab611e5e0e87/research/math-audit-2026-12-16/REPORT.md) 则可以固定单比特边际而改变跨位配对，观察高阶尾概率。当前 36 个切片的重算结果支持优先研究同轮相关性，仍需在独立生成机制和带噪综合征中复验。可参考[相关相干误差的累积量研究](https://arxiv.org/abs/2607.22503)。

### 4　模型收益需要分解为信息、概率与成本

给相同前缀两种后缀，比较原模块逐位置输出。若不同，整段教师强制损失不能直接当作流式预测的证据。若通过，下一步再核对拒绝草稿时是否保留首次目标样本。对于固定非终止草稿、目标概率 a、拒绝时独立重采样的分支，单步总变差为 $a(1-a)$。该式在贪婪模式下为零，无法解释已有贪婪记录的分叉，缓存、路由和浮点次序需要另查。可对照[精确投机采样的校正规则](https://proceedings.mlr.press/v202/leviathan23a.html)。

最后在固定输出质量下比较成本。测量范围包括编译、预热、被拒绝的样本、递归调用与失败重试。核心指标为每个正确答案的实际成本，另报尾部延迟、模型 token 和总调用。T21 中处理组相对原最佳多通过 1 题，却多用 5 次调用和 3033 个 token。下一轮应冻结选择预算并留出新题族。[2026 年自适应基准复用研究](https://arxiv.org/abs/2609.32109) 提供了多指标反馈的理论背景。

## 本地材料与公开项目的对应关系

|材料|处理与数学边界|
|---|---|
|DAS-AGI 功能分支 0bc084a 与主线 3f1c735|分开核查。主线运行群词、谱与 Clifford 探针，功能分支附注列出具体声明。未将功能代码并入主线。|
|quat_qec_sim 历史副本与 quat-qec-sim|十个同名顶层 Python 文件中七个逐字节相同。差异涉及 qsv 说明、exp_e1 外部参照导入和 exp_nn 四元数依赖。采用公开版为基线，历史副本不重复计票。|
|hyperssm_massive_qsim|与公开连字符仓库匹配。独立核查对角串反例及光锥。|
|工具目录的四变量 Fröberg 资料|外部定理按特征零、一般齐次形式理解。另在 quat-qft-sim 实跑四组有理秩和重复二次式负控。引用外部资料不意味着独立重建全套证明。|
|工作区交叉报告、项目总览、路线图、资源目录、转化评估|核对版本、重复内容、任务卡和历史结论。以本次源码和原始收据裁决。业务预测不作为数学证据。|
|数据、模型、运行状态、本地草稿和个人文件|本次只发布新增审计内容与必要的复核代码，不分发数据副本、模型、凭证、运行日志或非公开草稿。|

## 如何复核

[清单](manifest.json) 列出各项目主分支基线、分报告版本、脚本 SHA-256 与实际复核命令。命令从对应仓库根目录运行。建议在可信的独立检出中执行，先装项目声明的依赖。跨库实验固定相邻依赖版本。对总报告所在仓库，采用本页所在提交，清单避免引用自身未来的提交号。

本轮使用 Python 3.10.11，数值探针涉及 NumPy 2.2.6 和 PyTorch 2.5.1，部分检查另用 SciPy、Rust 和 Lean。四个小型 Lean 项目在独立目录执行构建和指定目标的 `leanchecker --fresh`，实际版本为 4.36.0，区分理论项目是异版本兼容性检查。mathpy 的 [逐稿台账](https://github.com/makai891124-prog/mathpy/blob/eeea77e048669beec288e19728f15686a17872ba/research/math-audit-2026-12-16/ledger.tsv)、[摘要问题](https://github.com/makai891124-prog/mathpy/blob/eeea77e048669beec288e19728f15686a17872ba/research/math-audit-2026-12-16/abstracts.tsv) 与 [结果族表](https://github.com/makai891124-prog/mathpy/blob/eeea77e048669beec288e19728f15686a17872ba/research/math-audit-2026-12-16/families.tsv) 分别重建并逐字节核对。摘要筛查有 725 行规则命中、23 行按原摘要另拟问题，正文重点审查四族。未逐篇重证，未重跑全部历史训练、设备实验、长期代理和全套 Lean 工程。文献区分期刊、会议与预印本，本次推导未作首创性或同行评审认定。
