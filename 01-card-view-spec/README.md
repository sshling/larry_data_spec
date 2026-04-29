# Data Spec 数据规范与对外契约

从原 `docs/VCPS-excel/` 升级而来。定位是 **数据模型与卡片原型的唯一真相源**。

## 阅读顺序

### xlsx 衍生（按 series 编号）

| 序号 | 文件 | 用途 |
|---|---|---|
| 01 | [`01-card-view-spec.md`](./01-card-view-spec.md) | 院校卡片视图规范（字段、布局、展示规则） |
| 02 | [`02-prompt-master-(fixed).md`](./02-prompt-master-(fixed).md) | 提示词母版（修复版） |
| 03 | [`03-china-llm-extraction.md`](./03-china-llm-extraction.md) | 中文源数据 LLM 抽取规范 |
| 04 | [`04-fees-extraction.md`](./04-fees-extraction.md) | 费用字段抽取规范 |
| 05 | [`05-templates-(tier-3).md`](./05-templates-(tier-3).md) | Tier 3 模板 |
| 06 | [`06-program-taxonomy.md`](./06-program-taxonomy.md) | 专业分类法 |
| 07 | [`07-enum-mappings.md`](./07-enum-mappings.md) | 枚举值映射表 |
| 08 | [`08-cn-en-system-prompt.md`](./08-cn-en-system-prompt.md) | 中英系统提示词 |
| 09 | [`09-backend-fields.md`](./09-backend-fields.md) | 21 个非 LLM 字段（DATABASE / COMPUTED / SCRAPE / MANUAL） |
| 10 | [`10-batch-groups.md`](./10-batch-groups.md) | LLM 批处理分组（12 batches，降 90% 调用量） |
| 11 | [`11-cross-validation.md`](./11-cross-validation.md) | 50 条字段交叉验证规则（Flag / Auto-correct） |
| 12 | [`12-summary.md`](./12-summary.md) | 107 字段 Tier 分布与成本估算 |
| 13 | [`13-system-prompt.md`](./13-system-prompt.md) | LLM 系统提示词与重试策略（数据团队侧） |
| 14 | [`14-review-findings.md`](./14-review-findings.md) | 12 项已修复关键问题（历史决策溯源） |

### 总结类（本项目自产，`summary-` 前缀）

| 文件 | 用途 |
|---|---|
| [`summary-data-contract.md`](./summary-data-contract.md) | **数据团队 API 对接契约**（鉴权、字段、错误码） |
| [`summary-issues.md`](./summary-issues.md) | 需求类疑问合并清单（已剔除采集类 issue） |

## 定位

- xlsx 衍生（01–08）：核心规范文档。回答"**数据长什么样、怎么抽取、怎么映射**"——本项目维护者必读。
- xlsx 衍生（09–14）：抽取流水线规范。多数为数据团队职责，本项目维护者作为参考。其中 09（后端字段）/ 11（交叉验证）对 ingest API 设计有直接指导价值。
- `summary-data-contract.md`：**对外接口文档**。数据团队推送写入院校数据时参考这份，本项目维护者负责保持它与实际端点一致。
- `summary-issues.md`：**需求疑问跟踪**。原 VCPS 各 md 旁边的疑问清单合并、去重、剔除采集类 issue 后的结果。

## 与 `docs/requirements/` 的区别

| `data-spec/` | `requirements/` |
|---|---|
| 数据本身长什么样（字段、示例、枚举） | 业务规则（什么数据应该展示、什么数据要拦截） |
| 对外（数据团队）的契约 | 对内（本项目维护者）的规则 |

两者互为引用。如果 `requirements/10-domain/03-program-taxonomy.md` 规定了分类法，那么 `data-spec/06-program-taxonomy.md` 就用它作为枚举来源。

## 归档

`VCPS-excel/*.xlsx` 14 个源文件保留在 `docs/data-spec/VCPS-excel/`。原 VCPS 项目的 HTML 开发指南、Python 生成脚本等内部工件归档到 `other/VCPS-excel/`，不在本目录维护。
