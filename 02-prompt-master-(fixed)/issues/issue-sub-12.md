# Field ID Numbering Gaps — B2/B3, A3/A7, C3/C13 Missing

## Problem

The Field ID numbering scheme contains unexplained gaps across three series. B series jumps from B1 directly to B4 (B2 and B3 absent); A series has no A3 or A7; C series skips C3 and C13. These gaps were never documented as reserved or deprecated, creating ambiguity for anyone adding new fields — it is unclear whether filling a gap would overwrite a retired field or whether the number is simply available.

| seq | Field ID | EN Label | ZH Label |
|-----|----------|----------|----------|
| 12 | B0 | Quality Rating | 综合质量等级 |
| 13 | B1 | National "Double High" Status | 双高计划 |
| 14 | B4 | Provincial Recognition | 省级示范/骨干 |
| 15 | B5 | Bachelor's Upgrade Rate | 专升本率 |
| 1 | A1 | College Name (English) | 英文校名 |
| 2 | A2 | College Name (Chinese) | 中文校名 |
| 4 | A4 | National Institution Code | 院校代码 |
| 5 | A5 | Institution Level | 办学层次 |
| 6 | A6 | Public / Private | 办学性质 |
| 8 | A8 | Year Established | 创办时间 |
| 9 | A9 | Subject Specialization | 院校类别 |
| 10 | A10 | Logo | 校徽URL |
| 11 | A11 | Official Website | 官方网站 |
| 12 | A12 | International Office Website | 国际处网站 |
| 13 | A13 | About | 院校简介 |
| 16 | C1 | Total Programs Offered | 招生专业数 |
| 17 | C2 | Program Directory | 专业目录 |
| 18 | C4 | Featured Programs | 重点/骨干/品牌专业 |
| 19 | C5 | Program Duration | 标准学制 |
| 20 | C6 | Study & Internship Model | 培养模式 |
| 21 | C7 | Internship Arrangement | 实习安排 |
| 22 | C8 | Programs for International Students | 留学生可选专业 |
| 23 | C9 | English-Taught Programs | 英语/双语授课专业 |
| 24 | C10 | Chinese Language Preparation | 汉语预科/培训 |
| 25 | C11 | Short-Term & Exchange Programs | 短期/交换项目 |
| 26 | C12 | Qualification Awarded | 授予学历/证书 |
| 27 | C14 | Professional Certifications | 可获职业资格证书 |
| 28 | C15 | Post-Diploma Pathway (Zhuanben) | 专升本说明 |

## Recommended Solutions

**Option A — Declare gaps permanently reserved for backward compatibility**

Formally document that B2, B3, A3, A7, C3, and C13 are retired/deprecated field IDs and the gaps must never be reused. Add a "Numbering Policy" section to `prompt-master-(fixed).md` stating that deprecated IDs are permanently retired to maintain backward compatibility with any downstream systems that may reference them. New fields always receive the next available sequential number.

- Pros: Eliminates ambiguity permanently; downstream integrations that cache old IDs remain safe.
- Cons: The B series will always have a non-contiguous numbering scheme (B0, B1, B4, B5...).

**Option B — Treat gaps as available for future use**

Formally declare that the missing IDs were placeholders never assigned to a real field and are therefore available. Update the master index with a note that gaps in numbering do not imply reserved status.

- Pros: Simpler policy; gaps can be used if a natural B2/B3 field emerges later.
- Cons: If an old deprecated field ID is later reused without a clear migration path, historical data referencing that ID could be misinterpreted.

**Option C — Merge Option A with a migration checklist**

Same as Option A (gaps permanently reserved), but additionally task the data team with auditing all existing data pipelines and downstream consumers to confirm none reference the gap IDs before closing this issue. A brief "Field ID Migration Checklist" note is added to the index.

- Pros: Provides a clear audit trail; safest for long-term data stability.
- Cons: Requires coordination with data team before the issue can be fully closed; lowest urgency work may stall.

## 问题（中文）

字段 ID 编号体系在三个系列中存在未作说明的缺口。B 系列从 B1 直接跳到 B4（B2 和 B3 缺失）；A 系列没有 A3 和 A7；C 系列跳过了 C3 和 C13。这些缺口从未被说明是"保留"还是"已弃用"，给新增字段的人带来歧义——无法判断补上这个缺口是复用一个已废弃的字段，还是使用一个空闲编号。

## 推荐方案（中文）

**方案 A — 声明缺口永久保留，维持向后兼容**

正式将 B2、B3、A3、A7、C3、C13 这几个 ID 定性为已退役/已弃用的字段编号，这些编号永久不可复用。在 `prompt-master-(fixed).md` 中增加"编号策略"章节，说明已弃用的 ID 永远保留以确保与可能引用这些 ID 的下游系统的向后兼容；新字段一律使用下一个可用顺序编号。

- 优点：彻底消除歧义；引用了旧 ID 的下游系统始终安全。
- 缺点：B 系列编号将永远不连续（B0、B1、B4、B5……）。

**方案 B — 将缺口视为可用于未来扩展**

正式声明缺失的编号从未被分配过真实字段，因此属于可用编号。更新主索引，注明编号缺口不表示"保留"状态。

- 优点：策略更简单；如果未来自然出现 B2/B3 类字段可以直接使用。
- 缺点：如果旧弃用 ID 被复用但缺乏清晰的迁移路径，引用该 ID 的历史数据可能被错误解读。

**方案 C — 在方案 A 基础上增加迁移核查清单**

与方案 A 相同（缺口永久保留），但额外要求数据团队审查所有现有数据管道和下游消费者，确认没有系统引用这些缺口 ID 后再结案。在索引中增加一条"字段 ID 迁移核查清单"备注。

- 优点：提供清晰的审计轨迹；对长期数据稳定性最安全。
- 缺点：需要数据团队协调才能结案；低优先级工作可能拖延。

---

## Glossary

> **backward compatibility**: 向后兼容（保持与先前发布版本的兼容性，确保旧版本系统仍能正常工作）
> **deprecated**: 已弃用（某个字段/功能已不再使用，但编号被永久保留不再复用）
> **downstream consumer**: 下游消费者（依赖本系统数据的外部系统或模块）
> **numbering gap**: 编号缺口（编号序列中缺失的号码）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| backward compatibility | 向后兼容（保持与先前发布版本的兼容性） | backward compatibility |
| deprecated | 已弃用 | deprecated |
| downstream consumer | 下游消费者（依赖本系统数据的外部系统或模块） | downstream consumer |
| numbering gap | 编号缺口（编号序列中缺失的号码） | numbering gap |
