## Multi-select field modeling

- **Stakeholders**: Dev | Arch
- **Severity**: Medium
- **Location**: E12 and similar multi-select fields
- **Question**: `E12=1,3,4` multi-select: comma-separated string, JSON array, PG array, or join table?

**Details**

Multi-select fields like `E12=1,3,4`: comma-separated string vs JSON array vs PG array vs join table?

**Suggested direction**

- **PG array `int[]`**: e.g., `accommodation_types int[]`; Eloquent cast to array; ingest API accepts `[1, 3, 4]`.
- **Rationale**: No join table needed (avoid over-normalization); PG arrays support GIN index for efficient `@>` containment queries.

---

## Glossary

> **multi-select**: 多选（一个字段可接受多个值的场景，如 Accommodation Types 可同时选 1 和 3）
> **comma-separated**: 逗号分隔的（`1,3,4` 格式，存储简单但查询需额外解析）
> **over-normalization**: 过度规范化（为简单数据创建过多关联表，导致查询复杂度上升）
> **containment queries**: 包含查询（PostgreSQL `@>` 操作符，如 `WHERE accommodation_types @> ARRAY[1]`）
> **Eloquent cast**: Eloquent 类型转换（Laravel ORM 层将数据库字段自动转换为 PHP 类型）