# Data Spec 数据规范与对外契约

本目录是 **数据模型与卡片原型的唯一真相源**。

每个 series 一个目录，目录内含源 xlsx + 总文件 + 子文件（含字段文件）。

---

## xlsx 衍生（按 series 编号）

| 序号 | 目录 | 源文件 | 内容 |
|---|---|---|---|
| 01 | [`01-card-view-spec/`](./01-card-view-spec/) | 01_Card View Spec.xlsx | 列表卡片视图规范（字段、布局、展示规则） |
| 02 | [`02-prompt-master-(fixed)/`](./02-prompt-master-(fixed)/) | 02_Prompt Master (FIXED).xlsx | 101 字段 LLM 提示词母版（109 字段总索引） |
| 03 | [`03-china-llm-extraction/`](./03-china-llm-extraction/) | 03_China LLM Extraction.xlsx | CN→EN 翻译流程（Route/Tier/Batch，11 字段详解） |
| 04 | [`04-fees-extraction/`](./04-fees-extraction/) | 04_Fees Extraction.xlsx | 费用提取与计算（8 字段详解） |
| 05 | [`05-templates-(tier-3)/`](./05-templates-(tier-3)/) | 05_Templates (Tier 3).xlsx | Tier 3 通用模板（所有院校共用，零 API 成本） |
| 06 | [`06-program-taxonomy/`](./06-program-taxonomy/) | 06_Program Taxonomy.xlsx | 专业分类标准化（19 大类 + 187 高频专业中英对照） |
| 07 | [`07-enum-mappings/`](./07-enum-mappings/) | 07_Enum Mappings.xlsx | 22 字段 × 129 行枚举映射（整数 ↔ 中英文） |
| 08 | [`08-cn-en-system-prompt/`](./08-cn-en-system-prompt/) | 08_CN-EN System Prompt.xlsx | 中国 LLM 三路由提示词架构（避免 Chinglish） |
| 09 | [`09-backend-fields/`](./09-backend-fields/) | 09_Backend Fields.xlsx | 21 个非 LLM 字段（DATABASE / COMPUTED / SCRAPE / MANUAL） |
| 10 | [`10-batch-groups/`](./10-batch-groups/) | 10_Batch Groups.xlsx | LLM 批处理分组（12 batches，降 90% 调用量） |
| 11 | [`11-cross-validation/`](./11-cross-validation/) | 11_Cross-Validation.xlsx | 50 条字段交叉验证规则（Flag / Auto-correct） |
| 12 | [`12-summary/`](./12-summary/) | 12_Summary.xlsx | 107 字段 Tier 分布与成本估算（~$104 USD/全量） |
| 13 | [`13-system-prompt/`](./13-system-prompt/) | 13_System Prompt.xlsx | LLM 7 条提示词原则 + 重试梯度（数据团队侧） |
| 14 | [`14-review-findings/`](./14-review-findings/) | 14_Review Findings.xlsx | 12 项已修复历史问题（B0/I8 来历、批处理来历） |

## 总结类（本项目自产）

| 目录 | 内容 |
|---|---|
| [`summary-data-contract/`](./summary-data-contract/) | **数据团队 API 对接契约**（鉴权、字段、错误码） |
| [`summary-issues/`](./summary-issues/) | 需求类疑问合并清单（已剔除采集类 issue） |

## 定位

- 01–08：核心规范文档。回答"**数据长什么样、怎么抽取、怎么映射**"——本项目维护者必读。
- 09–14：抽取流水线规范。多数为数据团队职责，本项目维护者作为参考。其中 09（后端字段）/ 11（交叉验证）对 ingest API 设计有直接指导价值。
- `summary-data-contract/`：**对外接口文档**。数据团队推送写入院校数据时参考这份，本项目维护者负责保持它与实际端点一致。
- `summary-issues/`：**需求疑问跟踪**。原 VCPS 各 md 旁边的疑问清单合并、去重、剔除采集类 issue 后的结果。

## 字段查询入口

全部 109 个字段的身份索引（中英文名 / Tier / Source）→ [`02-prompt-master-(fixed)/field-index.md`](./02-prompt-master-(fixed)/field-index.md)。

## 与 `docs/requirements/` 的区别

| `data-spec/` | `requirements/` |
|---|---|
| 数据本身长什么样（字段、示例、枚举） | 业务规则（什么数据应该展示、什么数据要拦截） |
| 对外（数据团队）的契约 | 对内（本项目维护者）的规则 |

## 源 xlsx

14 个源 xlsx 与对应 md 同处一个 series 子目录（如 `02-prompt-master-(fixed)/02_Prompt Master (FIXED).xlsx`）。
