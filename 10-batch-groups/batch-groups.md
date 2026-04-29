# 10_Batch Groups 批处理分组

## 文件意图 / Purpose

本规范定义 LLM 字段抽取的**批处理分组策略**——将相关字段合并成一次 LLM 调用，把原 120 次/院校的细粒度调用降到 12 batches/院校。

- 用途：数据团队的提取流程优化；本项目仅作"数据来源说明"参考
- 关键产出：12 个批次 × 1,554 院校 = 18,648 次 API 调用（原 186,480 次，降 90%）
- 优化对象：API 成本、提取时长、context 一致性

> **本项目侧只读**：本批处理策略归数据团队执行；本项目仅在排查"为什么某些字段一起为空 / 一起异常"时作为线索。

---

## 12 个批次

| Batch | 主题 | 字段 | 字段数 | Token 估算 |
|---|---|---|---|---|
| 1 | Identity & Classification | A1, A5, A6, A8, A9, A11, A12, A13 | 8 | ~1000 |
| 2 | Quality Designations | B1, B4, B5 | 3 | ~400 |
| 3 | Academic Programs | C1, C2, C4–C12, C14 | 12 | ~1700 |
| 4 | Industry Partnerships | D1, D2, D7–D10 | 6 | ~500 |
| 5 | International Services | E1, E2, E3, E6–E10, E12, E13 | 10 | ~1200 |
| 6 | Admissions Logistics | F1, F2, F7, F8 | 4 | ~700 |
| 7 | Campus & Location | G2, G3, G4, G9, G10, G11 | 6 | ~600 |
| 8 | Campus Livability | H1–H6, H8 | 7 | ~600 |
| 9 | Enrollment & Faculty | I1, I2, I3, I5, I6, I7 | 6 | ~500 |
| 11 | Graduate Outcomes | K1, K2, L6 | 3 | ~400 |
| 12 | Credentials & Contact | M1, M2, M3, M5 | 4 | ~600 |
| F | Fees (International) | J2a, J2b, J3, J6, J8, J9 | 6 | ~300 |

> 注：编号跳过 10 是历史原因；批次 F 单独记。

---

## API 调用统计

| 指标 | 值 |
|---|---|
| 总 API 调用 | 12 batches × 1,554 = **18,648** |
| 原始细粒度方案 | 120 × 1,554 = 186,480 |
| 减少比例 | **90%** |

---

## 对本项目的指引

- **批次失败模式**：若某批次（如 Batch 4 工业合作）整批失败，对应字段族（D1/D2/D7–D10）会**同时**为 NULL；ingest API 收到时**不应误判为单字段问题**
- **重试粒度**：Batch 失败 → 整批重试；不要单字段重试，会破坏 context 一致性
- **字段族联动校验**：FormRequest 写交叉验证时（如 `If A5=2 → C9 ∈ {2,3}`），优先校验同批次内字段（一致性概率高），跨批次字段建议宽松校验
