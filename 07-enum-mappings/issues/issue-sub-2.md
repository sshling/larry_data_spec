## Search performance

- **Stakeholders**: Dev | Arch
- **Severity**: Medium
- **Location**: List page "filter by program" / keyword search
- **Question**: Bilingual alias search: sequential `LIKE '%xxx%'` scan, or `pg_trgm` GIN index?

**Details**

Aliases need bilingual (zh + en) search. Options: `LIKE '%xxx%'` sequential scan vs `pg_trgm` GIN index.

**Suggested direction**

GIN index: `CREATE INDEX programs_search_gin ON programs USING gin (to_tsvector('simple', name_zh || ' ' || name_en || ' ' || array_to_string(aliases, ' ')))` — both zh and en searches use full-text index.

> 1. sequential scan：顺序扫描（数据库逐行扫描）
> 2. GIN index：GIN 索引（Generalized Inverted Index，通用倒排索引，用于全文搜索）
> 3. pg_trgm：PostgreSQL 三元组扩展（用于模糊匹配）
> 4. tsvector：文本搜索向量（PostgreSQL 全文检索数据类型）
>
> 段落总结：别名需要中英双语搜索。方案 A 是 `LIKE '%xxx%'` 顺序扫描，方案 B 是 `pg_trgm` GIN 索引。推荐方案 B（GIN 索引），使用 `to_tsvector` 将 `name_zh || name_en || aliases` 合并为文本搜索向量，中英文搜索均可走全文索引。

---

## 术语与缩写

| 术语 | 含义 |
|------|------|
| sequential scan | 顺序扫描（数据库逐行扫描） |
| GIN index | GIN 索引（Generalized Inverted Index，通用倒排索引，用于全文搜索） |
| pg_trgm | PostgreSQL 三元组扩展（用于模糊匹配） |
| tsvector | 文本搜索向量（PostgreSQL 全文检索数据类型） |
