# Data Spec Issues 索引

`docs/data-spec/` 各 series 的疑问汇总入口。每个 series 的 `issues.md` 在该 series 自己目录下，本文件只做索引。每条疑问 = 一个 H1，详细格式见 `../CLAUDE.md` §"Issues 文件格式"。

## 按 series 分布

| 序号 | Series | Issues 文件 | 状态 |
|---|---|---|---|
| 01 | Card View Spec | [`01-card-view-spec/issues.md`](../01-card-view-spec/issues.md) | 4 条 |
| 02 | Prompt Master (FIXED) | [`02-prompt-master-(fixed)/issues.md`](../02-prompt-master-(fixed)/issues.md) | 29 条（xlsx 穷尽分析；4 条 definite bug 已修复并出列表） |
| 03 | China LLM Extraction | [`03-china-llm-extraction/issues.md`](../03-china-llm-extraction/issues.md) | 骨架 / 待补 |
| 04 | Fees Extraction | [`04-fees-extraction/issues.md`](../04-fees-extraction/issues.md) | 3 条 |
| 05 | Templates (Tier 3) | [`05-templates-(tier-3)/issues.md`](../05-templates-(tier-3)/issues.md) | 3 条 |
| 06 | Program Taxonomy | [`06-program-taxonomy/issues.md`](../06-program-taxonomy/issues.md) | 3 条 |
| 07 | Enum Mappings | [`07-enum-mappings/issues.md`](../07-enum-mappings/issues.md) | 2 条 |
| 08 | CN-EN System Prompt | [`08-cn-en-system-prompt/issues.md`](../08-cn-en-system-prompt/issues.md) | 1 条 |
| 09 | Backend Fields | [`09-backend-fields/issues.md`](../09-backend-fields/issues.md) | 骨架 / 待补 |
| 10 | Batch Groups | [`10-batch-groups/issues.md`](../10-batch-groups/issues.md) | 骨架 / 待补 |
| 11 | Cross-Validation | [`11-cross-validation/issues.md`](../11-cross-validation/issues.md) | 骨架 / 待补 |
| 12 | Summary | [`12-summary/issues.md`](../12-summary/issues.md) | 骨架 / 待补 |
| 13 | System Prompt | [`13-system-prompt/issues.md`](../13-system-prompt/issues.md) | 骨架 / 待补 |
| 14 | Review Findings | [`14-review-findings/issues.md`](../14-review-findings/issues.md) | 骨架 / 待补 |

## 横切疑问（不属任何 xlsx）

[`./issues-cross-cutting.md`](./issues-cross-cutting.md) — 多维排序 tie-break、hreflang 注入位置等

## 变更历史

- 2026-04-27 拆分为 per-series issues.md，本文件改为索引
