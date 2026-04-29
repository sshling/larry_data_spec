# 09_Backend Fields 后端字段

## 文件意图 / Purpose

本规范定义了**21 个不经过 LLM 的字段**——它们由数据库直接同步、系统计算、网页爬取或人工录入。是字段抽取流水线中"非 LLM 通道"的权威清单。

- 用途：明确哪些字段必须独立通道处理，避免错误地丢进 LLM 提示词母版
- 范围：DATABASE / COMPUTED / SCRAPE / MANUAL 四类
- 字段总数：107 中的 21 个非 LLM 字段（其余 86 个走 02_Prompt Master）

---

## 字段分类

| 类别 | 数量 | 字段 | 说明 |
|---|---|---|---|
| **DATABASE** | 3 | A2（中文校名）、A4（院校代码）、G1（省份） | 教育部公开数据库直接同步 |
| **COMPUTED** | 14 | B0、G5、G8、G12、G13、I4、I8、K11、M6、N1–N5 | 由其他字段计算派生 |
| **SCRAPE** | 3 | A10（Logo）、G14（校园照片）、M4（社交媒体） | 网页/CDN 爬取 |
| **MANUAL** | 1 | K10（数据参考年份） | 人工录入 |

---

## 关键计算字段

### B0 Quality Rating 综合质量评级

```
★★★★★ (5) = B1 options 2-4（双高学校 A/B/C 档）
★★★★ (4)  = B1 options 5-7（双高专业群 A/B/C 档）
★★★ (3)   = B5（升学率）≥ 30%
★★ (2)    = B4 ≠ "None" 且 B4 ≠ "Unknown"
★ (1)     = 其他
```

### I8 Institution Size 院校规模

| 等级 | 在校生范围 |
|---|---|
| Small | < 3,000 |
| Medium | 3,000 – 8,000 |
| Large | 8,000 – 15,000 |
| Extra Large | > 15,000 |

### G5 / G12 / G13 等

- G5（地理坐标）：由 G2（城市）+ G3（地址）经 Geocoding 计算
- G8（城市等级）：从 G2 城市名查表得到（一线/新一线/二线/三线/其他）
- G12（地区费用水平）：由 G8 + 省级中位数推算
- G13（月生活费）：由 J9 / 30 计算；J9 缺失时走省级 fallback

---

## 执行顺序

| 步骤 | 阶段 | 内容 |
|---|---|---|
| 1 | DATABASE | 加载 A2 / A4 / G1（教育部 Excel 同步） |
| 2 | SCRAPE | 爬取 A10 / G14 / M4（可与步骤 3 并行） |
| 3 | LLM Extraction | Tier 1 → Tier 2 → Fees |
| 4 | COMPUTED | 计算所有依赖字段 |
| 5 | MANUAL | K10 等人工录入 |
| 6 | TEMPLATES | 应用 Tier 3 模板（见 [`05-templates-(tier-3).md`](./05-templates-(tier-3).md)） |

---

## 对本项目的指引

- DATABASE 字段**不走** `POST /api/internal/colleges`：本项目用独立 artisan 命令同步教育部数据
- COMPUTED 字段**由 Observer 在 Eloquent 写入时计算**：数据团队推送时静默忽略（见 [`summary-data-contract.md`](./summary-data-contract.md) §拒收规则）
- SCRAPE 字段**只接受 URL，不存二进制**：媒体存储归属待 ADR（[`docs/待确定/P0-1a-媒体文件存储归属.md`](../待确定/P0-1a-媒体文件存储归属.md)）
- MANUAL 字段（K10）从管理后台人工录入或运营数据补齐
