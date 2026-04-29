## Programs table design

- **Stakeholders**: Arch | Dev
- **Severity**: High
- **Location**: `program-taxonomy.md` / `colleges` schema / `programs` + `college_programs` tables
- **Question**: Separate `programs` table + join table, or denormalize into `colleges`? How to store aliases? Full-text index needed?

**Details**

- Separate `programs` table + `college_programs` join table, or flatten into colleges?
- Aliases (program name variants): array, JSON, or join table?
- Full-text index?

**Suggested direction**

- **Separate table + join table**: `programs` (`id PK, code UNIQUE, name_zh, name_en, parent_id, aliases TEXT[]`) + `college_programs` (`college_id, program_id, student_count, duration_months`).
- **Rationale**: 1,554 schools × ~30 programs avg ≈ 46K join rows; separate table is query-friendly; aliases use PG array type to avoid extra table.

---

## Glossary

> **denormalize**: 反规范化（合并表以减少连接查询，提升读性能但增加数据冗余）
> **flatten**: 展平/扁平化（将层级结构压平为单层，如将 programs 信息直接存入 colleges 表）
> **variants**: 变体（同一事物的不同写法或表达，如专业名称的各地差异）
> **rationale**: 理由/依据（决策背后的逻辑解释）
> **query-friendly**: 查询友好的（数据结构设计有利于常用查询模式，减少连接和过滤成本）