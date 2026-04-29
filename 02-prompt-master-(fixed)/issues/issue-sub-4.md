# 19 Fields — Validation Rule is NULL

## Problem

A Validation Rule is the ingest layer's last line of defense before a field value enters the database. Nineteen fields have no rule defined (Validation Rule = NULL in xlsx) — what should the intake API accept or reject for them? Without a Validation Rule, any string passes through, including malformed data produced by a hallucinating LLM.

The 19 affected fields span four Source types with different risk profiles:

| seq | Field ID | EN Label | ZH Label |
|---|---|---|---|
| 17 | C2 | Program Directory | 专业目录 |
| 30 | D2 | Employer-Sponsored Classes | 订单班/冠名班 |
| 34 | D10 | Internship Access for International Students | 留学生实习机会 |
| 36 | E2 | International Student Count | 留学生人数 |
| 48 | F2 | Application Deadline | 报名截止日期 |
| 54 | F8 | How to Apply | 报名方式 |
| 66 | G14 | Campus Photos | 校园照片 |
| 68 | H2 | Religious Facilities Nearby | 附近宗教设施 |
| 73 | H8 | Surrounding Area | 校园周边 |
| 75 | I2 | Faculty Count | 教职工总数 |
| 81 | I8 | Institution Size | 办学规模 |
| 83 | K2 | Average Starting Salary | 平均起薪 |
| 86 | K11 | Data Disclaimer | 数据说明 |
| 87 | L2 | Credential Verified (CHESICC) | 学信网可查 |
| 89 | L6 | International Quality Marks | 国际质量认证 |
| 100 | M2 | Phone | 联系电话 |
| 104 | M6 | Enquire via Alifa | 通过Alifa咨询 |
| 106 | N2 | Data Sources | 数据来源 |
| 28 | C15 | Post-Diploma Pathway (Zhuanben) | 专升本说明 |

G14 (Campus Photos, SCRAPE) is the most exposed case: no Validation Rule AND no scraping spec exist, so the ingest layer accepts any string content as valid.

I2 (Faculty Count) has two independent safety gaps stacked on the same field: no Validation Rule AND no Hallucination Risk rating.

## Recommended Solutions

**Option A — Add Validation Rule for LLM/COMPUTED/SCRAPE fields; mark TEMPLATE fields explicitly**

- LLM fields (C2, D2, D10, E2, F2, F8, H2, H8, I2, K2, L6, M2): add a Validation Rule with type + nullable annotation, e.g., `string|null`, `integer|0-999999`, `date|YYYY-MM-DD`. Minimum viable rule is a type declaration.
- COMPUTED fields (I8, K11, M6, N2): write the formula or dependency list in the Validation Rule column so the rule is explicit rather than implied. If the formula itself is also missing (see separate issue), note that as a dependency.
- TEMPLATE fields (L2, C15): mark explicitly as `[TEMPLATE: validation N/A]` so the intent is unambiguous — the field holds a constant string, not LLM output.
- SCRAPE field (G14): specify the accepted format (URL only? alt text required? comma-separated list?).

> Without a Validation Rule, LLM-extracted fields have no format gate between output and database storage.

**Option B — Validate only LLM fields; leave COMPUTED/TEMPLATE/SCRAPE as-is**

Focus enforcement on the highest-risk category. LLM output is hallucination-prone and requires a type gate. COMPUTED fields derive from other fields and already carry implicit structural constraints. TEMPLATE fields are constants. SCRAPE fields (G14) need a separate scraping spec before validation can be defined — defer to data team.

> Pros: lighter lift, addresses the primary risk. Cons: G14 remains unvalidated, COMPUTED formulas still implicit.

**Option C — Fill all 19 now, treat it as a sprint backlog item**

Assign the 19 fields across three buckets (LLM / COMPUTED+SCRAPE / TEMPLATE) and have a developer fill in Validation Rule for each bucket in one pass. PR includes validation rules for all 19 + a comment in the xlsx noting completion.

> Pros: complete coverage in one effort. Cons: large PR, higher review burden, may introduce errors if done without RA复核.

## 问题（中文）

Validation Rule（验证规则）是摄入层在字段值进入数据库前的最后一道防线。xlsx 中有 19 个字段的 Validation Rule 为 NULL——摄入 API 应该如何决定接受还是拒绝这些字段的值？没有 Validation Rule，任意字符串都能通过，包括 LLM 幻觉产生的畸形数据。

这 19 个字段分属四种 Source 类型，风险特征各异：

| 序号 | 字段ID | 英文名 | 中文名 |
|---|---|---|---|
| 17 | C2 | Program Directory | 专业目录 |
| 30 | D2 | Employer-Sponsored Classes | 订单班/冠名班 |
| 34 | D10 | Internship Access for International Students | 留学生实习机会 |
| 36 | E2 | International Student Count | 留学生人数 |
| 48 | F2 | Application Deadline | 报名截止日期 |
| 54 | F8 | How to Apply | 报名方式 |
| 66 | G14 | Campus Photos | 校园照片 |
| 68 | H2 | Religious Facilities Nearby | 附近宗教设施 |
| 73 | H8 | Surrounding Area | 校园周边 |
| 75 | I2 | Faculty Count | 教职工总数 |
| 81 | I8 | Institution Size | 办学规模 |
| 83 | K2 | Average Starting Salary | 平均起薪 |
| 86 | K11 | Data Disclaimer | 数据说明 |
| 87 | L2 | Credential Verified (CHESICC) | 学信网可查 |
| 89 | L6 | International Quality Marks | 国际质量认证 |
| 100 | M2 | Phone | 联系电话 |
| 104 | M6 | Enquire via Alifa | 通过Alifa咨询 |
| 106 | N2 | Data Sources | 数据来源 |
| 28 | C15 | Post-Diploma Pathway (Zhuanben) | 专升本说明 |

G14（校园照片，SCRAPE 类型）是最危险的一个：既无 Validation Rule，也无采集规范，摄入层接受任意字符串内容为有效值。

I2（教职工总数）更特殊：该字段同时存在两个独立的安全漏洞——无 Validation Rule 且无 Hallucination Risk 评级，两层防护缺失叠加在同一字段上。

## 推荐方案（中文）

**方案 A — 为 LLM/COMPUTED/SCRAPE 字段补 Validation Rule；TEMPLATE 字段明确标注**

- LLM 类字段（C2、D2、D10、E2、F2、F8、H2、H8、I2、K2、L6、M2）：添加类型+可空标注作为 Validation Rule，例如 `string|null`、`integer|0-999999`、`date|YYYY-MM-DD`。最低要求是填明类型。
- COMPUTED 类字段（I8、K11、M6、N2）：在 Validation Rule 列写入公式或依赖列表，使验证规则显式化而非隐式依赖。若公式本身也缺失（见其他 issue），则注明前置依赖。
- TEMPLATE 类字段（L2、C15）：明确标注为 `[TEMPLATE: validation N/A]`，意图清晰——字段内容是常量字符串，非 LLM 输出，无需验证。
- SCRAPE 类字段（G14）：明确接受格式（仅 URL？需要 alt 文本？逗号分隔列表？），由数据团队提供采集规范。

> 无 Validation Rule = LLM 抽取字段在输出与存储之间没有任何格式关卡。

**方案 B — 仅对 LLM 字段添加验证；COMPUTED/TEMPLATE/SCRAPE 暂不处理**

优先级放在最高风险类别。LLM 输出具有幻觉倾向，必须有类型门控。COMPUTED 字段由其他字段派生，本身携带隐式结构约束。TEMPLATE 字段是常量值。SCRAPE 字段（G14）需先由数据团队提供采集规范，方能定义验证规则，暂不处理。

> 优点：工作量小，聚焦主风险。缺点：G14 仍无验证，COMPUTED 公式仍为隐式依赖。

**方案 C — 一次性补全全部 19 个字段，纳入冲刺待办**

将 19 个字段按三个 bucket 分组（LLM / COMPUTED+SCRAPE / TEMPLATE），由开发者在一次迭代中完成 Validation Rule 填写。PR 包含全部 19 个字段的验证规则，同时在 xlsx 中备注完成状态。

> 优点：一次完成，覆盖全面。缺点：PR 体量大，review 负担重；若未经 RA 复核可能引入错误。

---

## Glossary

> **format gate**: 格式关卡（数据进入数据库前的边界检查）
> **implicit validation**: 隐式验证（通过计算逻辑而非显式规则进行的校验）
> **nullability**: 可空性（字段值是否允许为 NULL）
> **garbage in**: 无效数据输入（质量不合格的数据进入系统）
> **stack**: 叠加（多个独立安全漏洞同时作用于同一字段）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| format gate | 格式关卡（数据进入数据库前的边界检查） | format gate |
| implicit validation | 隐式验证（通过计算逻辑而非显式规则进行的校验） | implicit validation |
| nullability | 可空性（字段值是否允许为 NULL） | nullability |
| garbage in | 无效数据输入（质量不合格的数据进入系统） | garbage in |
| stack | 叠加（多个独立安全漏洞同时作用于同一字段） | stack |
| Validation Rule | 验证规则（字段的格式、类型、可空性约束） | Validation Rule |
