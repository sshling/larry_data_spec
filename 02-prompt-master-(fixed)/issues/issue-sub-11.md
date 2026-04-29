# 14 Computed Fields — Formulas Scattered Across Multiple Docs

## Problem

The 02 xlsx defines 14 COMPUTED fields (B0, G5, G8, G12, G13, I4, I8, K11, M6, N1, N2, N3, N4, N5) whose values are derived from other field values via explicit formulas. Three critical questions remain unanswered:

1. Do all 14 fields appear in `09-backend-fields/backend-fields.md`?
2. Does each computation formula exist in only one place (SSOT), or are formulas duplicated across multiple documents?
3. Do the 02 field mds reference `09-backend-fields` instead of inlining the formulas?

No cross-document scan has confirmed any of the three points above.

## Recommended Solutions

| seq | Field ID | EN Label | ZH Label |
| --- | -------- | -------- | -------- |
| 12 | B0 | Quality Rating | 综合质量等级 |
| 59 | G5 | Map Coordinates | 地理坐标 |
| 60 | G8 | City Classification | 城市等级 |
| 64 | G12 | Climate & Weather | 气候类型 |
| 65 | G13 | Estimated Monthly Living Cost | 月生活费(元) |
| 77 | I4 | Student-to-Teacher Ratio | 生师比 |
| 81 | I8 | Institution Size | 办学规模 |
| 86 | K11 | Data Disclaimer | 数据说明 |
| 104 | M6 | Enquire via Alifa | 通过Alifa咨询 |
| 105 | N1 | Last Updated | 最后验证日期 |
| 106 | N2 | Data Sources | 数据来源 |
| 107 | N3 | Verification Status | 验证状态 |
| 108 | N4 | Profile Completeness | 完整度 |
| 109 | N5 | Claimed by Institution | 院校已认领 |

The 14 COMPUTED fields are incommensurable in their derivation logic — some are geo-coordinate lookups (G5), some are enum-to-string mappings (N3), some are ratio calculations (I4), and B0 is a multi-dimensional composite rating.

**Option A — Full cross-doc scan, designate 09 as the exclusive SSOT**

Run `docs/fix_refs.py` to verify coverage of all 14 formulas in `09-backend-fields/backend-fields.md`. For any formula missing from 09, add it. For any formula found only in a 02 field md (not in 09), move it to 09. Amend all 02 field mds to contain only a one-line reference to 09 instead of inline formulas.

- Pros: Single authoritative location for all COMPUTED logic, eliminates drift, easy for developers to find formulas
- Cons: Requires a dedicated scan session; if any formula is ambiguous, it may block the whole process

**Option B — Designate 09 as SSOT but accept partial coverage for now**

Same SSOT designation as Option A, but allow a phased backfill: 09 starts with confirmed formulas (e.g., G5, G8, G12, G13 which have clear computation paths). Unknown formulas (especially B0, which is the highest-profile) are flagged as open issues and resolved separately.

- Pros: Unblocks development for fields with clear formulas; graduated risk
- Cons: Partial coverage undermines SSOT confidence; B0 remains unimplementable without a decision

**Option C — Leave formulas where they are, establish 09 as the preferred-but-not-mandatory reference**

No restructuring. Computed formulas stay in their current locations (some in 02 field mds, some in 09). A note is added to both 02 field mds and 09 indicating that either location is acceptable until a future cleanup sprint.

- Pros: Zero immediate migration effort
- Cons: SSOT is never established; formulas will drift over time; B0 remains without an authoritative definition

## 问题（中文）

02 xlsx 定义了 14 个 COMPUTED 字段（B0、G5、G8、G12、G13、I4、I8、K11、M6、N1、N2、N3、N4、N5），它们的值通过明确公式从其他字段派生而来。三个关键问题尚未得到确认：

1. 这 14 个字段是否全部出现在 `09-backend-fields/backend-fields.md` 中？
2. 每个计算公式是否只存在于一个地方（SSOT），还是公式被复制到了多个文档中？
3. 02 字段 md 中的公式是否引用了 `09-backend-fields` 而不是内联？

目前没有任何跨文档扫描来确认上述三点。

这 14 个 COMPUTED 字段的派生逻辑各异——有地理坐标查询（G5）、枚举到字符串映射（N3）、比率计算（I4），而 B0 是多维复合评分。任何公式如果在 02 和 09 两处同时存在，最终都会漂移；而如果某公式在 09 中缺失，则运行时静默返回 NULL，不报错、不降级。B0 作为最可视化的 COMPUTED 字段，如果其公式不在 09 中，整个评分系统将没有权威定义。

## 推荐方案（中文）

**方案 A — 完整跨文档扫描，指定 09 为唯一权威源（SSOT）**

运行 `docs/fix_refs.py` 验证所有 14 个公式在 `09-backend-fields/backend-fields.md` 中的覆盖情况。09 中缺失的公式予以补全；仅存在于 02 字段 md 而不在 09 中的公式，迁移至 09。所有 02 字段 md 改为只含一行指向 09 的引用，不再内联公式。

- 优点：所有 COMPUTED 逻辑集中在一处，消除漂移，开发者查找公式路径清晰
- 缺点：需要专门的扫描环节；若某公式本身模糊，可能阻塞整个流程

**方案 B — 指定 09 为 SSOT，但接受部分覆盖、分阶段补全**

与方案 A 相同的 SSOT 指定，但允许分阶段回填：09 先收录已确认的公式（如 G5、G8、G12、G13 这些计算路径清晰的字段），公式不明确的（如 B0 等高复杂度字段）作为单独 open issue 后续解决。

- 优点：计算路径清晰的字段可以先行实现，降低阻塞风险
- 缺点：部分覆盖削弱 SSOT 信心；B0 短期内仍无法落地

**方案 C — 公式留在原处，09 作为推荐而非强制参考**

不做重构。计算公式保留在当前位置（部分在 02 字段 md，部分在 09）。在 02 字段 md 和 09 两处同时加上注释，说明在未来的清理 sprint 之前两处均可接受。

- 优点：零迁移成本
- 缺点：SSOT 永远无法确立；公式随时间必然漂移；B0 没有权威定义

---

## Glossary

> **drift**: 漂移（派生文件与权威源逐渐不一致）
> **incommensurable**: 不可通约的（不同类型/量纲无法直接比较）
> **silently fail**: 静默失败（无错误提示的运行时失败）
> **SSOT**: 单一权威源（Single Source of Truth）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
| --- | --- | --- |
| drift | 漂移（派生文件与权威源逐渐不一致） | drift |
| incommensurable | 不可通约的（不同类型/量纲无法直接比较） | incommensurable |
| silently fail | 静默失败（无错误提示的运行时失败） | silently fail |
| SSOT | 单一权威源（Single Source of Truth） | Single Source of Truth |
| COMPUTED | 计算字段（由其他字段派生，非 LLM 直抽） | COMPUTED field |
| cross-doc scan | 跨文档扫描（检查多份文档间一致性） | cross-document scan |
