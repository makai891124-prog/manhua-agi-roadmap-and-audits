# 验收标准与实验档案

2026-12-17　·　[组合评估与评分依据](../PORTFOLIO.md)　·　[开发路线](../ROADMAP.md)

**manhua-agi-roadmap-and-audits**　/　主线　/　非分叉　/　MIT　/　1 星

**目标 83　研究偏好 81　交付偏好 82**

研究 4/5 · 工程 4/5 · 自主 5/5 · 商业 3/5 · 开放 4/5

**将它定位成项目组合的公共评测账本。最有说服力的部分是保存没有通过的尝试，让后续人能发现某个提升只来自一道题。**

### 可以核查的成果

T18 的 20 个任务中，零、一、三示例分别成功 13、13、12 次。T21 的三种子比较中，现有最佳 8/24，处理组 9/24。按题聚合后净改善只在 ts_02 出现。

### 主要限制

公开的 sealed_eval 已可阅读，可当回归集。再把它用于迭代选择就会损害盲测解释。T20 等待真实时间，T22 缺独立外部任务和人工基线，不能用测试脚本已通过填平。

### 使用者与商业路径

复现实验、失败归档和模型迁移验收对实验室和模型采购团队有用。仅有模板容易被复制，差异来自独立的长期配对数据、清晰版本和可复算负例。

### 下一项验收

建立公开开发集、保密计分集、退役复盘集三套目录策略。发布生成规则与承诺哈希，候选冻结后单次评分。任一结果能由独立检出恢复到同一输入、程序、分母和判定。

[源码 543eb6dd5](https://github.com/makai891124-prog/manhua-agi-roadmap-and-audits/tree/543eb6dd586a84abe27dd8acfb034f5c340a5136)　[数学初审](https://github.com/makai891124-prog/manhua-agi-roadmap-and-audits/blob/543eb6dd586a84abe27dd8acfb034f5c340a5136/research/math-audit-2026-12-16/REPORT.md)　[修复与复测](https://github.com/makai891124-prog/manhua-agi-roadmap-and-audits/blob/543eb6dd586a84abe27dd8acfb034f5c340a5136/research/math-fixes-2026-12/INDEX.md)
