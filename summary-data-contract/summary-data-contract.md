# 数据团队对接契约（Data Ingestion API Contract）

**版本**：v1（2026-04-21 初稿）

本文档是数据团队向 Alifa 项目写入院校数据的**唯一权威契约**。数据团队只需按此文档操作，无需额外沟通。

---

## 总览

- **端点**：`POST {BASE_URL}/api/internal/colleges`
- **语义**：UPSERT（按 `moe_code` 唯一）
- **内容类型**：`application/json; charset=utf-8`
- **鉴权**：三档可配置（详见下方"鉴权"）
- **幂等**：**是**。重复提交同一 `moe_code` 的载荷安全；最后写赢（last-write-wins）
- **批量**：支持单个对象或对象数组（单次最多 100 条）

## BASE_URL

| 环境 | URL |
|---|---|
| 本地联调 | `http://localhost:8000` |
| 测试 | `https://staging.alifa.example.com` |
| 生产 | `https://alifa.example.com` |

---

## 鉴权

请求头根据环境策略携带凭证。当前环境策略由 Alifa 运维在管理后台动态配置，运行时可通过 `GET /api/internal/health` 查询（见"健康检查"）。数据团队只需按下发的模式携带相应凭证即可，不需要知道 Alifa 内部的配置存储方式。

### 模式 1 — `open`（裸端点）

**用途**：本地联调，没有鉴权。

请求头：无需 `Authorization`。

### 模式 2 — `token`（仅 Bearer Token，推荐前期）

**用途**：IP 尚未固定、需要 token 轮换。

请求头：

```
Authorization: Bearer <INGEST_TOKEN>
```

`<INGEST_TOKEN>` 由 Alifa 项目分配，通过安全渠道（1Password / 加密邮件）提供给数据团队。支持多 token 并存，便于轮换。

### 模式 3 — `strict`（Token + IP 白名单，稳态）

**用途**：生产稳态，双重校验。

请求头同 `token` 模式。

额外要求：请求来源 IP 必须在 Alifa 配置的白名单内（CIDR 形式）。若变更出口 IP，请**提前通知**以便更新白名单。

### 错误响应

| 状态码 | 含义 | 响应体 |
|---|---|---|
| 401 | token 无效或缺失 | `{"error": "invalid_token"}` |
| 403 | IP 不在白名单（strict 模式） | `{"error": "ip_not_allowed", "your_ip": "x.x.x.x"}` |

---

## 请求头（完整）

```
POST /api/internal/colleges HTTP/1.1
Host: <BASE_URL>
Content-Type: application/json; charset=utf-8
Authorization: Bearer <INGEST_TOKEN>
X-Ingest-Version: 1
X-Request-Id: <uuid>                # 可选，便于追踪
Accept: application/json
```

### `X-Ingest-Version`

契约版本号。**当前固定为 1**。

Alifa 侧发生不兼容变更时会在此文档公告并升版，老版本保留兼容期（至少 2 周）。

---

## 请求体

### 单个对象

```json
{
  "moe_code": "12345",
  "name_zh": "北京职业学院",
  "name_en": "Beijing Vocational College",
  "intl_enrollment_status": 1,
  "province_zh": "北京",
  "province_en": "Beijing",
  "city_zh": "北京",
  "city_en": "Beijing",
  "about_zh": "……（院校介绍中文，300-500 字）",
  "about_en": "……（About in English, 300-500 words）",
  "logo_url": "https://example.edu.cn/logo.png",
  "website_url": "https://example.edu.cn",
  "quality_rating": 4,
  "enrollment_year": 2026,
  "programs": [
    {
      "program_zh": "护理",
      "program_en": "Nursing",
      "taxonomy_l1": "医学",
      "taxonomy_l2": "护理学类",
      "duration_years": 3
    }
  ],
  "fees": {
    "tuition_cny_per_year": 15000,
    "accommodation_cny_per_year_min": 1200,
    "accommodation_cny_per_year_max": 2400,
    "insurance_cny_per_year": 800
  },
  "metadata": {
    "source_version": "v3.0",
    "extracted_at": "2026-04-20T10:00:00Z",
    "verified": true
  }
}
```

### 批量（数组）

```json
{
  "colleges": [
    { /* 对象 1 */ },
    { /* 对象 2 */ }
  ]
}
```

**最多 100 条/请求**。超过请分批。

---

## 字段清单

> 以下是 v1 契约的**必填字段**与 **建议字段**。完整字段字典见 [`../01-card-view-spec/card-view-spec.md`](../01-card-view-spec/card-view-spec.md) 与 [`../02-prompt-master-(fixed)/prompt-master-(fixed).md`](../02-prompt-master-(fixed)/prompt-master-(fixed).md)。

### 必填（缺失则整条记录拒收）

| 字段 | 类型 | 说明 |
|---|---|---|
| `moe_code` | string | 教育部代码，全局唯一。UPSERT 的幂等键 |
| `name_zh` | string | 中文院校名 |
| `name_en` | string | 英文院校名 |
| `intl_enrollment_status` | integer(0-3) | 国际招生状态（3 = 已终止，将被本站拦截不展示） |
| `province_en`、`city_en` | string | 省市英文（用于路由与 SEO） |

### 建议（缺失不拒收，但影响展示质量）

| 字段 | 类型 | 说明 |
|---|---|---|
| `about_zh`、`about_en` | string | 院校介绍双语 |
| `logo_url` | string (URL) | logo 图 |
| `website_url` | string (URL) | 官网 |
| `programs[]` | array | 专业列表 |
| `fees.*` | object | 各类费用 |

### 拒收规则

- 字段类型错误 → 422
- 必填缺失 → 422
- 枚举值越界（如 `intl_enrollment_status=9`）→ 422
- 交叉验证失败（见 [`summary-issues.md` F1](../summary-issues/summary-issues.md#f-数据一致性验证本项目侧)） → 422
- 未知字段 → **忽略**（不拒收，但日志记录）
- `verified: false` 的数据 → 拒收（Alifa 不展示未验证数据）
- **服务端计算字段（数据团队不应传）** → **静默忽略**（不拒收，不告警，但忽略传入值，由 Observer 计算覆盖）：
  - `quality_rating` — B0 综合质量等级，由 Observer 根据 B1/B4/B5 按 [`docs/data-spec/02-prompt-master-(fixed)/field-011-b0-quality-rating.md`](../02-prompt-master-(fixed)/field-011-b0-quality-rating.md) 规则计算
  - `slug` — URL 标识符，由 Observer 按 `A1 name_en + G1 province` 走 6 步 ASCII 清洗生成（见"已决议题"第 1 条）
  - `city_tier`、`monthly_living_cost_range`、`institution_size_tier`、`student_teacher_ratio`、`profile_completeness`、`enquire_url`、`latitude`、`longitude` — 派生字段，数据团队无需传

---

## 响应

### 成功

#### 单个对象

```json
HTTP/1.1 200 OK
{
  "status": "ok",
  "moe_code": "12345",
  "action": "created" | "updated",
  "revalidated_path": "/colleges/beijing-vocational-college"
}
```

#### 批量

```json
HTTP/1.1 200 OK
{
  "status": "ok",
  "processed": 100,
  "created": 12,
  "updated": 85,
  "failed": 3,
  "failures": [
    {"index": 5, "moe_code": "67890", "errors": {"fees.tuition_cny_per_year": ["must be a positive integer"]}}
  ]
}
```

**批量部分失败的策略**：成功的记录正常入库，失败的在 `failures` 数组里逐条返回。响应状态码仍为 200。

### 校验失败

```json
HTTP/1.1 422 Unprocessable Entity
{
  "status": "error",
  "errors": {
    "moe_code": ["required"],
    "intl_enrollment_status": ["must be 0-3"]
  }
}
```

### 服务端错误

```json
HTTP/1.1 500 Internal Server Error
{
  "status": "error",
  "error": "internal_server_error",
  "request_id": "<uuid>"
}
```

请将 `request_id` 发给 Alifa 维护者用于排查。

---

## 限流

- 每个 token 每分钟 **600 次请求**
- 每批量最多 100 条 → 理论最大吞吐 60,000 条/分钟

限流达标时响应 429：

```json
HTTP/1.1 429 Too Many Requests
Retry-After: 30
{
  "error": "rate_limit_exceeded",
  "retry_after_seconds": 30
}
```

---

## 健康检查

```
GET /api/internal/health
```

响应：

```json
{
  "status": "ok",
  "ingest_auth_mode": "token",
  "contract_version": 1,
  "timestamp": "2026-04-21T12:00:00Z"
}
```

用于数据团队在集成开始前确认服务可达、auth 模式、契约版本。

---

## 失败重试建议

- 429 / 5xx：指数退避（initial=1s, factor=2, cap=60s），最多 5 次
- 422：**不要重试**（参数错误），修复后再提交
- 401/403：检查 token 与 IP；不要盲目重试

由于幂等性保证，重复提交相同 `moe_code` 载荷是安全的。

---

## 变更通知渠道

- 本文档变更由 Alifa 项目维护者在 Git commit 中说明，数据团队可以订阅 Repo 的 commit webhook
- 破坏性变更至少提前 **2 周** 通知，期间新旧版本并行

---

## 已决议题

- [x] **`slug` 字段归属** — **由 Alifa 项目自动生成，数据团队不传**（2026-04-22 确认，2026-04-24 完成实装）。
  - 落地：Laravel Observer 在 creating/updating 时调用 `SlugService` 执行 6 步 ASCII 清洗（见 `.claude/skills/seo-infrastructure/SKILL.md` 零章节），基于 `name_en + province_en` 生成。
  - `name_en` 变更触发 `slug_redirects` 表写入旧→新映射，Next.js middleware 返回 HTTP 301 跳转；Laravel `Cache::remember` 承担热路径缓存。
  - 契约 v1 的请求体**不含 `slug`**；数据团队无需任何适配。
  - 设计依据：兄弟项目 K-12（alifaedtech.com）因数据端控制 slug 导致 Google 索引丢失的 4 起真实事故，见 seo-infrastructure/SKILL.md 零章节。
  - **决策正文（SSOT）**：[`docs/arch/13_Slug演进_与_永久重定向决策.md`](../arch/13_Slug演进_与_永久重定向决策.md)；实装细节：[`docs/requirements/30-backend/11-slug-generation-and-redirects.md`](../requirements/30-backend/11-slug-generation-and-redirects.md)。

## 未决议题（2026-04-22）

- [ ] 媒体文件（图片、视频）是放 CDN 还是 Alifa 侧存储？
- [ ] `metadata.extracted_at` 是否参与冲突判断（新的 extracted_at 胜，避免旧数据覆盖新数据）？
- [ ] 是否支持增量字段更新（PATCH 语义）？当前版本 POST 是全量 UPSERT

以上议题与数据团队对齐后会补入 v2。
