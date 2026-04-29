# Computation Timing and Format Parsing

## Problem

J7a (Year 1 Total — Degree Program) and J7b (Year 1 Total — Language Prep) are COMPUTED fields derived from multiple source fields. The core questions are: (1) Should J7a/J7b be pre-computed and stored at ingest time, or computed on-demand at query time? (2) J3 (Accommodation Fee) accepts three distinct raw string formats — `"2-bed:2400,4-bed:1200"` (tiered), `"800-2400"` (range), and `"1200"` (single value) — how should these be normalized? (3) J2b (Language Program Tuition) is reported per period, but annualization requires a coefficient — is it semester × 2 or trimester × 3? (4) The `"10 months"` constant used in J7a/J7b formulas (J9m × 10) assumes a 10-month active academic term, but schools may use 9-month or 12-month structures — what is the validity basis for 10?

## Recommended Solutions

| seq | Field ID | EN Label | ZH Label |
|-----|----------|----------|----------|
| 090 | J2a | Degree Program Tuition | 学历教育学费 |
| 091 | J2b | Language Program Tuition | 汉语培训学费 |
| 092 | J3 | Accommodation Fee | 住宿费 |
| 094 | J7a | Year 1 Total — Degree Program | 首年总费用（学历） |
| 095 | J7b | Year 1 Total — Language Prep | 首年总费用（语言预科） |
| 097 | J9 | Average Meal Cost | 平均餐费 |
| 098 | J9m | Est Monthly Meal Cost | 预估月餐费 |

**Option A — Pre-compute at ingest, store in DB columns**

Add a `FeeComputationService` at the ingest API layer (Observer pattern) that computes J7a/J7b immediately after source fields are validated and written. Store results in `colleges.first_year_total_cost_degree` and `colleges.first_year_total_cost_language` columns. Query-time reads are direct column lookups with zero computation cost. Pros: minimal query latency, data consistency guaranteed at ingest, no redundant computation on each request. Cons: any source field correction invalidates the pre-computed value requiring a re-ingest or update trigger.

**Option B — Compute at query time from source fields**

Keep J7a/J7b as purely derived values computed on-demand each time they are requested. Source field values (J2a, J2b, J3, J5, J9m) are stored individually; the formula is applied at read time. Pros: source corrections automatically reflect in results without re-ingest. Cons: every list/detail request pays computation cost, adding latency; risk of inconsistent results if source fields are updated mid-session.

**Option C — Hybrid: pre-compute at ingest with invalidation on source update**

Similar to Option A, but add an Observer on J2a/J2b/J3/J5/J9m update paths that recomputes and updates the J7a/J7b columns whenever any source field changes. Pros: fast reads in normal operation, automatic consistency on updates. Cons: more complex Observer logic, requires careful handling of update ordering.

For J3 parsing, introduce a `FeeParser` service at the ingest layer that normalizes all three string formats into a structured JSONB output:

```json
{ "type": "tier", "values": [{ "beds": 2, "price": 2400 }, { "beds": 4, "price": 1200 }], "unit": "rmb_per_year" }
{ "type": "range", "values": [800, 2400], "unit": "rmb_per_year" }
{ "type": "single", "values": [1200], "unit": "rmb_per_year" }
```

Store the normalized JSONB in a `fees` sub-table linked to `colleges.id`. For J2b annualization, add a `colleges.term_count` column (default `2`) set by data team at ingest; J2b annual cost = J2b × term_count. For the 10-month constant, extract to `config/fees.php` as `intl_active_months = 10` (adjustable per deployment) rather than hardcoding.

---

## 问题（中文）

J7a（首年总费用 — 学历）和 J7b（首年总费用 — 语言预科）均为计算字段（COMPUTED），由多个源字段派生而来。核心问题有四个：

1. **计算时机**：J7a/J7b 应在数据摄入时预计算并存库，还是在查询时实时计算？预计算可降低查询延迟并保证一致性，但源字段修正需要触发重新计算；实时计算则相反，修正自动生效但每次查询付出计算成本。
2. **J3 格式归一化**：J3（住宿费）的原始字符串有三种格式——`"2-bed:2400,4-bed:1200"`（分档）、`"800-2400"`（区间）和`"1200"`（单一值）——需要统一的解析策略。
3. **J2b 年化系数**：J2b（汉语培训学费）按学期/期段报价，但年化需要乘以学期数——默认用 semester × 2，但三学期制学校应乘以 3，系数如何确定？
4. **10 个月常量**：J7a/J7b 公式中 J9m × 10 隐含了 10 个月在校月这个假设，但学校学制可能是 9 个月或 12 个月，这个常量的有效性依据是什么？

---

## 推荐方案（中文）

**方案 A — 摄入时预计算，存入数据库列**

在摄入 API 层（Observer 模式）添加 `FeeComputationService`，在源字段通过校验并写入后立即计算 J7a/J7b，将结果存入 `colleges.first_year_total_cost_degree` 和 `colleges.first_year_total_cost_language` 两列。查询时直接读列，无计算开销。优点：查询延迟最低，数据在摄入时即保证一致，无重复计算；缺点：源字段修正需要触发重新计算或更新操作。

**方案 B — 查询时实时计算**

J7a/J7b 完全作为派生值，每次请求时按公式实时计算。源字段 J2a、J2b、J3、J5、J9m 各自独立存储，公式在读数据时应用。优点：源字段修正后自动反映到结果中，无需重新摄入；缺点：每次列表/详情请求都要计算，增加延迟，且存在源字段更新过程中数据不一致的风险。

**方案 C — 混合方案：摄入预计算 + 源字段更新时失效重算**

类似方案 A，但在 J2a/J2b/J3/J5/J9m 的更新路径上挂载 Observer，一旦任意源字段变更则自动重新计算并更新 J7a/J7b 列。优点：正常读取时延迟最低，源字段更新后自动保持一致；缺点：Observer 逻辑复杂，需要仔细处理更新时序。

针对 J3 解析问题，在摄入层引入 `FeeParser` 服务，将三种字符串格式归一化为结构化 JSONB 输出：

```json
{ "type": "tier", "values": [{ "beds": 2, "price": 2400 }, { "beds": 4, "price": 1200 }], "unit": "rmb_per_year" }
{ "type": "range", "values": [800, 2400], "unit": "rmb_per_year" }
{ "type": "single", "values": [1200], "unit": "rmb_per_year" }
```

归一化后的 JSONB 存入 `fees` 子表并关联到 `colleges.id`。针对 J2b 年化，添加 `colleges.term_count` 列（默认 `2`），由数据团队在摄入时设置；J2b 年化费用 = J2b × term_count。针对 10 个月常量，提取到 `config/fees.php` 配置文件作为 `intl_active_months = 10`（可按部署环境调整），避免硬编码。

---

## Glossary

> **pre-computed at ingest**: 在数据摄入时一次性计算并存储，后续读取直接获取存储值，无需重复计算
> **latency**: 请求到响应之间的时间延迟，影响用户感知的性能
> **annualization**: 将非年度数值乘以一年内的期数来折算年度等价值（例如学期学费 × 2）
> **trimester**: 三学期制学制体系，一年分为三个学期，年化系数为 3
> **coefficient**: 用于单位或期间换算的固定乘数（例如学期制学校用 2，三学期制学校用 3）
> **normalization**: 将多种输入格式转换为单一结构化输出格式
> **deployment**: 软件安装并运行的具体环境（开发、预发布、生产）
> **Observer pattern**: 设计模式，对象维护依赖列表并在状态变更时自动通知观察者
> **JSONB**: PostgreSQL 二进制 JSON 存储格式，支持类型化索引和高效的结构化数据查询

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|------|----------|----------|
| pre-computed at ingest | 在数据摄入时计算完毕并存储，后续直接读取无需重算 | pre-computed at ingest |
| latency | 请求到响应之间的时间差，影响用户体验 | latency |
| annualization | 将非年度数值折算为年度等价值（如学期学费 × 2） | annualization |
| trimester | 一年三学期制，需要乘以 3 进行年化 | trimester |
| coefficient | 用于期数换算的固定乘数（如学期制 × 2，三学期制 × 3） | coefficient |
| normalization | 将多种格式统一为单一结构化格式 | normalization |
| deployment | 软件部署的具体环境（开发/预发布/生产） | deployment |
| Observer pattern | 对象维护依赖列表并自动通知状态变更的设计模式 | Observer pattern |
| JSONB | PostgreSQL 二进制 JSON 存储格式，支持类型索引和高效查询 | JSONB |
