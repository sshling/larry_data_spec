# C2 — Tier=NULL Foundation Field with Three Tier 1 Dependents

## Problem

C2 (Program Directory) is explicitly documented in its Cross-Validation column as the foundation for three Tier 1 fields — yet it carries Tier=NULL, has no Batch Group, and has no defined extraction priority. The scheduler therefore treats C2 as optional, but if C2 is extracted late or skipped, C4, C8, and C9 have no normalized taxonomy to match program names against — they fall back to raw LLM output without standardization. The extraction pipeline has a dependency blind spot: it cannot enforce "extract C2 first" without an explicit Tier or Batch Group signal.

## Recommended Solutions

| seq | Field ID | EN Label | ZH Label |
|---|---|---|---|
| 17 | C2 | Program Directory | 专业目录 |
| 18 | C4 | Featured Programs | 重点/骨干/品牌专业 |
| 22 | C8 | Programs for International Students | 留学生可选专业 |
| 23 | C9 | English-Taught Programs | 英语/双语授课专业 |

**Option A — Promote C2 to Tier=1 and assign lowest-numbered Batch Group**
Explicitly upgrade C2 to Tier=1 and assign it the lowest Batch Group number so it is extracted first, before any dependent fields run. Pros: self-documenting dependency, scheduler enforces correct order without extra rules, zero ambiguity. Cons: changes C2's tier classification (from NULL to 1), may affect downstream cost/scheduling estimates.

**Option B — Add scheduling rule in 13-system-prompt requiring foundation fields first**
Add a global rule in the 13-system-prompt document: "extract all foundation fields (C2, G2, A1) before their dependent fields." C2 stays Tier=NULL but the scheduler knows to handle it specially. Pros: no Tier reclassification needed, catches other foundation fields in one rule. Cons: requires documentation discipline to keep the rule in sync; scheduler behavior is implicit rather than self-enforcing.

**Option C — Hybrid — Tier=1 + batch rule for other foundation fields**
Promote C2 to Tier=1 (immediate fix for the most critical blind spot), and separately add a scheduling rule in 13-system-prompt for remaining foundation fields. Pros: addresses C2 immediately while leaving room for a broader future fix. Cons: two mechanisms instead of one, slightly more complexity.

## 问题（中文）

C2（专业目录）在其交叉验证（Cross-Validation）栏中明确标注为三个 Tier 1 字段的基础——但它自身却标记为 Tier=NULL，没有批次组（Batch Group），也没有定义提取优先级。因此调度器将 C2 视为可选字段。若 C2 提取较晚或被跳过，C4、C8、C9 就没有标准化的分类目录来匹配专业名称，只能退而使用未经标准化的原始 LLM 输出。整个提取流水线存在一个依赖盲点：没有显式的 Tier 或批次组信号来强制"优先提取 C2"。

## 推荐方案（中文）

**方案 A — 将 C2 升级为 Tier=1 并分配最低批次号**
显式地将 C2 升级为 Tier=1，并分配最低的批次号，确保其在所有依赖字段之前被提取。优点：依赖关系自文档化，调度器无需额外规则即可强制正确顺序，零歧义。缺点：改变 C2 的 Tier 分类（从 NULL 升至 1），可能影响下游成本/调度估算。

**方案 B — 在 13-system-prompt 中添加基础字段优先提取的调度规则**
在 13-system-prompt 文档中添加一条全局规则："所有基础字段（C2、G2、A1）须在其依赖字段之前提取。"C2 保持 Tier=NULL，但调度器会特殊处理。优点：无需重新分类 Tier，一条规则覆盖其他基础字段。缺点：依赖文档纪律保持规则同步；调度器行为是隐式的而非自执行的。

**方案 C — 混合方案 — C2 升 Tier=1 + 其他基础字段走批次规则**
将 C2 立即升级为 Tier=1（解决最关键的盲点），同时在 13-system-prompt 中为其他基础字段添加调度规则。优点：立即解决 C2 问题，同时为未来更广泛的修复留有余地。缺点：两套机制而非一套，稍增复杂性。

## Glossary

> **foundation field**: 基础字段——其他字段依赖它进行数据标准化
> **dependency blind spot**: 依赖盲点——调度器不知道字段间的依赖关系
> **silent contradiction**: 静默矛盾——字段属性信号与实际需求不一致
> **fallback prompt**: 后备提示词——主提取失败时使用的备选方案
> **extraction priority**: 提取优先级——字段在流水线中被处理的顺序

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| foundation field | 基础字段（其他字段依赖它进行数据标准化） | foundation field |
| dependency blind spot | 依赖盲点（调度器不知道字段间的依赖关系） | dependency blind spot |
| silent contradiction | 静默矛盾（字段属性信号与实际需求不一致） | silent contradiction |
| Tier=NULL | 优先级未定义 | Tier=NULL |
| Cross-Validation | 交叉验证规则 | Cross-Validation |
| Batch Group | 批处理分组 | Batch Group |
| fallback prompt | 后备提示词（主提取失败时使用的备选方案） | fallback prompt |
| extraction priority | 提取优先级（字段在流水线中被处理的顺序） | extraction priority |
