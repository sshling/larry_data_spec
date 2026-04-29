# Three SCRAPE Fields Lack Scraping Specification

## Problem

Three SCRAPE fields in the 02 series — A10 (Logo), G14 (Campus Photos), and M4 (Social Media Accounts) — have no detailed scraping specification. `09-backend-fields` classifies them as SCRAPE type with the rule "accept URLs only, no binary storage," but no document defines: which domains are whitelisted for fetching, how duplicate images are handled, or which social media platforms are permitted. Without these rules, the scraper may fetch from arbitrary or unstable third-party sources.

## Recommended Solutions

| seq | Field ID | EN Label | ZH Label |
|---|---|---|---|
| 8 | A10 | Logo | 校徽URL |
| 66 | G14 | Campus Photos | 校园照片 |
| 102 | M4 | Social Media Accounts | 社交媒体 |

**Option A — Data team authors a dedicated `scrape-rules.md`**
The data team produces a standalone scraping specification document (e.g., `docs/data-spec/scrape-rules.md`) covering: allowed domain whitelist per field, image format and resolution requirements, deduplication logic (hash-based or URL-first), social platform whitelist, and per-domain rate limits. This document lives alongside the existing 14-series structure and is owned by the data team. Pros: isolated, data-team-owned, easy to version separately. Cons: new document adds to the doc surface area.

**Option B — Add scraping spec as a sub-document under 09-backend-fields**
Extend `09-backend-fields/backend-fields.md` with a scraping spec section that covers the three SCRAPE fields. Pros: keeps SCRAPE rules close to the field taxonomy, no new top-level doc. Cons: `09-backend-fields` is already dense; adding spec details may make it harder to navigate.

**Option C — Defer spec, treat SCRAPE fields as Tier 3 (low priority)**
Mark A10, G14, M4 as Tier 3 in field-index and postpone scraping spec work until after Tier 1/2 fields are stable. Pros: reduces upfront specification overhead. Cons: these fields remain unimplementable; A10 and G14 are Tier 2/3 and often appear in card-view and detail pages.

## 问题（中文）

02 系列中有三个 SCRAPE 类型的字段——A10（校徽 Logo）、G14（校园照片 Campus Photos）和 M4（社交媒体 Social Media Accounts）——目前没有详细的采集规范。`09-backend-fields` 将它们归类为 SCRAPE 类型，规则仅注明"只接收 URL，不存储二进制"，但没有文档定义以下内容：允许采集的域名白名单是什么、重复图片如何去重、哪些社交媒体平台在白名单上。没有这些规则，爬虫可能从任意或不稳定的三方来源抓取数据。

## 推荐方案（中文）

**方案 A — 数据团队编写独立的 `scrape-rules.md`**
由数据团队起草一份独立的采集规范文档（如 `docs/data-spec/scrape-rules.md`），覆盖：各字段允许的域名白名单、图片格式与分辨率要求、去重逻辑（基于哈希还是 URL 优先）、社交平台白名单、域名级速率限制。该文档与现有 14 系列文档并列，由数据团队维护。优点：职责清晰、版本独立；缺点：新增顶层文档增加维护面。

**方案 B — 在 `09-backend-fields` 下增加采集规范小节**
在 `09-backend-fields/backend-fields.md` 中增加专门的采集规范章节，覆盖三个 SCRAPE 字段。优点：SCRAPE 规范与字段分类就近存放，无需新增顶层文档；缺点：`09-backend-fields` 本身已经较重，增加规范细节后更难浏览。

**方案 C — 暂缓规范，将 SCRAPE 字段标为 Tier 3**
在 field-index 中将 A10、G14、M4 标为 Tier 3，等 Tier 1/2 字段稳定后再补充采集规范。优点：减少前期规格制定工作量；缺点：这些字段在卡片视图和详情页中经常出现（A10 和 G14 为 Tier 2/3），长期无法落地。

---

## Glossary

> **domain whitelist**: 域名白名单（允许采集的来源域名列表）
> **deduplication**: 去重（避免同一资源多次存储）
> **hash-based deduplication**: 基于哈希的去重（用内容哈希值判断是否重复）
> **rate limits**: 速率限制（单位时间内对同一域名的请求上限）
> **arbitrary URL**: 任意 URL（不在白名单内的不可信来源）
> **region-locked content**: 地区锁定内容（某些平台按用户地区限制访问）

## 术语与缩写

| 原文 | 中文释义 | 英文对照 |
|---|---|---|
| scraping spec | 采集规范 | scraping spec |
| domain whitelist | 域名白名单 | domain whitelist |
| deduplication | 去重 | deduplication |
| hash-based deduplication | 基于哈希的去重 | hash-based deduplication |
| rate limits | 速率限制 | rate limits |
| arbitrary URL | 任意 URL（不受信任的来源） | arbitrary URL |
| region-locked content | 地区锁定内容 | region-locked content |
| SCRAPE | 网页采集字段类型（只接收 URL） | SCRAPE |
| Tier | 字段优先级分层（1=高 2=中 3=低） | Tier |
