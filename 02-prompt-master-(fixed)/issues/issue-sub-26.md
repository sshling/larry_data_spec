# I8/K11/M6 — Three COMPUTED Fields With No Formula Defined

## Problem

I8, K11, and M6 are three fields marked as COMPUTED (Tier=NULL) in the xlsx, yet none of them has a formula, template, or any other definition anywhere in the data spec. At runtime, all three silently produce NULL with no error raised. The three fields are:

- **I8** (Institution Size): Should map an enrollment number to a size category (small/medium/large/university), but the enrollment-to-category mapping rule is absent.
- **K11** (Data Disclaimer): Expected to output a constant template string such as "Data as of {K10}", but no template text is defined.
- **M6** (Enquire via Alifa): Appears to be a UI CTA string, not a data field — it may be misclassified as COMPUTED when it should be TEMPLATE.

Additionally, 09-backend-fields has no entries for I8/K11/M6, confirming that no formula or template has been documented for any of them.

Are these three fields placeholders awaiting formula/template definition, or are they dead fields that should be removed?

## Recommended Solutions

| seq | Field ID | EN Label | ZH Label |
|-----|----------|----------|----------|
| 81 | I8 | Institution Size | 办学规模 |
| 86 | K11 | Data Disclaimer | 数据说明 |
| 104 | M6 | Enquire via Alifa | 通过Alifa咨询 |

**Option A — Hand off to 09-backend-fields for formula/template specification**
Arch/Dev creates entries in 09-backend-fields for I8, K11, and M6, defining the enrollment-to-category mapping for I8, the constant template string for K11, and the constant CTA text for M6. The three fields are reclassified in xlsx as appropriate (I8=K11=COMPUTED; M6=COMPUTED or TEMPLATE). Pros: single source of truth, future-proof, resolves misclassification. Cons: requires PM/RA confirmation before M6 final classification; 09-backend-fields is a shared artifact requiring cross-team coordination.

**Option B — Treat as pending, assign Tier and defer formula to later**
Assign Tier=2 to I8, K11, and M6 to unblock downstream. Mark them as pending formula/template definition with a tracking ticket. Pros: unblocks scheduling; no rework if PM changes mind later. Cons: fields remain unimplementable; the pending status may persist indefinitely without a clear owner.

**Option C — Archive as dead fields, remove from field-index**
Conclude that I8, K11, and M6 are dead fields with no runtime use. Remove them from the field-index and suppress them in extraction. Pros: eliminates dead code; no maintenance burden. Cons: may break any downstream references that rely on these fields existing in the schema; irreversible if later found to be needed.

## 问题（中文）

I8、K11、M6 是在 xlsx 中标记为 COMPUTED（Tier=NULL）的三个字段，但它们都没有任何公式、模板或任何其他定义。在运行时，三个字段都会静默产生 NULL 而不抛出任何错误。三个字段的情况如下：

- **I8**（办学规模）：应该将招生人数映射到规模类别（小/中/大/大学），但人数到类别的映射规则完全缺失。
- **K11**（数据说明）：预期输出类似"数据截至 {K10}"的常量模板字符串，但没有定义模板文本。
- **M6**（通过Alifa咨询）：看起来是一个 UI 行动号召字符串，而非数据字段——它可能被错误分类为 COMPUTED，实际上应该是 TEMPLATE。

此外，09-backend-fields 中也没有 I8/K11/M6 的任何条目，进一步确认三个字段都没有已文档化的公式或模板。

这三个字段是"等待公式/模板定义的占位符"，还是应该删除的死字段？

## 推荐方案（中文）

| 序号 | 字段ID | 英文名 | 中文名 |
|------|--------|--------|--------|
| 81 | I8 | Institution Size | 办学规模 |
| 86 | K11 | Data Disclaimer | 数据说明 |
| 104 | M6 | Enquire via Alifa | 通过Alifa咨询 |

**方案 A — 移交给 09-backend-fields 定义公式/模板**
由 Arch/Dev 在 09-backend-fields 中为 I8、K11、M6 创建条目，分别定义 I8 的人数到类别映射规则、K11 的常量模板字符串、M6 的常量 CTA 文本。三个字段在 xlsx 中重新分类为合适的类型（I8/K11 保持 COMPUTED；M6 确认为 COMPUTED 或改为 TEMPLATE）。优点：单一数据源、可追溯、解决错误分类问题；缺点：M6 最终分类需 PM/RA 确认；09-backend-fields 是跨团队共享工件，需要协调。

**方案 B — 标为 pending，赋予 Tier 后暂缓公式定义**
给 I8、K11、M6 分配 Tier=2 以解除阻塞，并将其标记为"等待公式/模板定义"，同时创建跟踪工单。优点：解除阻塞；对 PM 后续变更更宽容；缺点：字段短期内仍无法实现；pending 状态可能无限期持续，缺乏明确负责人。

**方案 C — 归档为死字段，从 field-index 中移除**
认定 I8、K11、M6 为运行时从未被使用的死字段。从 field-index 中移除它们，并在抽取阶段抑制。优点：消除死代码；无维护负担；缺点：可能破坏依赖这些字段存在的下游引用；如果后续发现需要则不可逆。

## Glossary

> **dead field**: 死字段（运行时始终为空且从未被使用）
> **enrollment-to-category mapping**: 招生人数到类别映射（将人数转换为规模分类的规则）
> **CTA text**: 行动号召文本（按钮或链接上的提示文本）
> **misclassification**: 错误分类（字段实际性质与其标注的来源类型不符）
> **silently fail**: 静默失败（无错误提示的失败）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| dead field | 死字段（运行时始终为空且从未被使用） | dead field |
| enrollment-to-category mapping | 招生人数到类别映射（将人数转换为规模分类的规则） | enrollment-to-category mapping |
| CTA text | 行动号召文本（按钮或链接上的提示文本） | CTA text |
| misclassification | 错误分类（字段实际性质与其标注的来源类型不符） | misclassification |
| silently fail | 静默失败（无错误提示的失败） | silently fail |
| COMPUTED | 计算字段（由其他字段派生，非 LLM 直抽） | COMPUTED |
| TEMPLATE | 模板字段（常量值，无需 LLM 提取） | TEMPLATE |
| Tier=NULL | 优先级未定义 | Tier=NULL |
| hand off | 移交给 | hand off |
