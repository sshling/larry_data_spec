# 12_Summary 字段总览

## 文件意图 / Purpose

本规范是**全部 107 字段的 Tier 分布与成本估算**——给出完整字段抽取流水线的"宏观视图"。

- 用途：评估数据采集成本、字段优先级、Tier 选型
- 关键产出：107 个字段总数 = 70 (Tier 1) + 10 (Tier 2) + 6 (Tier 3) + 21 (Non-LLM)
- 关联：[`02-prompt-master-(fixed).md`](./02-prompt-master-(fixed).md)（Tier 1/2 提示词）+ [`05-templates-(tier-3).md`](./05-templates-(tier-3).md)（Tier 3 模板）+ [`09-backend-fields.md`](./09-backend-fields.md)（Non-LLM 21 字段）

---

## 字段 Tier 分布

| Tier | 数量 | 来源 | 成本 |
|---|---|---|---|
| **Tier 1**（China LLM） | 70 | 中国 LLM 直接抽取（Qwen-Max / ERNIE-4.0） | ~$90 USD（1,554 院校全量） |
| **Tier 2**（Claude/GPT） | 10 | Claude/GPT 翻译 + 复杂推理 | ~$10 USD |
| **Tier 3**（Templates） | 6 | 通用模板填充（80% 院校共用） | ~$4 USD |
| **Non-LLM** | 21 | DATABASE / COMPUTED / SCRAPE / MANUAL | $0 |
| **总计** | 107 | — | **~$104 USD** |

---

## 关键指标汇总

| 指标 | 值 |
|---|---|
| 总字段数 | 107 |
| API 调用（批处理） | 18,648（见 [`10-batch-groups.md`](./10-batch-groups.md)） |
| API 调用（原始细粒度） | 186,480 |
| 成本降低比例 | 90% |
| 交叉验证规则数 | 50（见 [`11-cross-validation.md`](./11-cross-validation.md)） |

---

## 对本项目的指引

- 107 字段 = 数据团队推送 + 本项目 COMPUTED：`POST /api/internal/colleges` 接收 86 LLM 字段 + 3 SCRAPE URL（共 89 字段）；DATABASE 3 字段 + COMPUTED 14 字段 + MANUAL 1 字段共 18 字段由本项目独立通道处理
- **成本不在本项目侧**：~$104 USD/全量是数据团队的开销，本项目侧仅承担 ingest API 处理与 Observer 计算的服务器开销
- **字段优先级**：Tier 1 > Tier 2 > Tier 3 > Non-LLM 是**抽取顺序**，不代表展示重要性。展示侧的字段优先级见 [`01-card-view-spec.md`](./01-card-view-spec.md)
