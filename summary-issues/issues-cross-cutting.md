# Cross-Cutting Issues (not tied to any single xlsx)

Issues that emerged during implementation but are not covered by any specific VCPS xlsx series. Each issue is one H1 section.

> 1. cross-cutting：横切的/跨领域的
> 2. emerged：浮现的
>
> 实施过程中出现但不归属任何单一 xlsx 系列的横切问题。

---

# Multi-dimension sorting tie-break

- **Stakeholders**: PM | Dev | Arch
- **Severity**: Medium
- **Location**: List query ORDER BY / `CollegeService::list()`
- **Question**: When multiple schools share the same score, how is secondary sorting determined?

**Details**

List page defaults to `quality_rating` sort. Many schools share the same rating — what's the tie-break order?

> 1. tie-break：并列决胜/打破平局
> 2. multi-dimension：多维的
> 3. secondary sorting：次级排序
>
> 列表页默认按 quality_rating 排序，大量学校评分相同时如何确定次级排序（决胜规则）。

**Suggested direction**

- **Tie-break**: Default `ORDER BY quality_rating DESC, B5_employment DESC, name_en ASC`; implement in `CollegeService::list()` default sort.

> 默认三级排序：quality_rating 降序 → B5_employment 降序 → name_en 升序，实现在 CollegeService::list() 中。

---

# hreflang implementation location

- **Stakeholders**: PM | Dev
- **Severity**: Medium
- **Location**: Next.js layout / `generateMetadata` / `docs/seo/`
- **Question**: Should hreflang tags go in Next.js root layout (global) or in each page's `generateMetadata` (per-page)?

**Details**

Global layout: tightly couples all pages to bilingual structure. Per-page `generateMetadata`: scattered but precise. Which approach?

> 1. hreflang：hreflang 标签（HTML 多语言页面声明）
> 2. tightly couples：紧耦合
> 3. scattered：分散的
> 4. bilingual：双语的
> 5. counterpart：对应物/对等页面
>
> hreflang 标签放在根布局（全局）还是每个页面的 generateMetadata（逐页）？全局方式使所有页面与双语结构紧耦合；逐页方式分散但精确。

**Suggested direction**

- **Per-page `generateMetadata`**: Each detail page outputs its own hreflang links (pointing to zh/en slug variants). Do not place in root layout.
- **Rationale**: Root layout would apply hreflang to all pages including admin-only pages that have no bilingual counterpart, producing incorrect hreflang signals.

> 1. rationale：理由/依据
> 2. slug variants：URL 别名变体
>
> 推荐逐页 generateMetadata：每个详情页输出自己的 hreflang 链接。不放根布局——否则管理后台等无双语对应的页面也会产生错误的 hreflang 信号。

---

## Glossary

| Term | Type | Chinese |
|---|---|---|
| bilingual | vocab | 双语的 |
| counterpart | vocab | 对应物/对等页面 |
| cross-cutting | phrase | 横切的/跨领域的 |
| emerged | vocab | 浮现的 |
| hreflang | abbr | HTML 多语言页面声明标签 |
| multi-dimension | phrase | 多维的 |
| rationale | vocab | 理由/依据 |
| scattered | vocab | 分散的 |
| secondary sorting | phrase | 次级排序 |
| slug variants | phrase | URL 别名变体 |
| tie-break | phrase | 并列决胜 |
| tightly couples | phrase | 紧耦合 |
