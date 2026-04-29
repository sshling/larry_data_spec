# Template Storage Strategy

- **Stakeholders**: Arch | Dev
- **Severity**: High
- **Location**: `templates-(tier-3).md` / `colleges` table design
- **Question**: Which storage approach is best for template + override pattern?

**Details**

Three options:

1. Template as constant, override in separate column
2. Full record per school, template as default value (populated at write time)
3. Template table + override join table

**Suggested direction**

- **Option 1: template constant + override column**: Store templates in `config/college_templates.php` (PHP const array); add `*_override TEXT NULL` column per overridable field (e.g., `about_zh_override`). Read logic: `coalesce(about_zh_override, template[A4_tier])`.
- **Rationale**: No joins, no runtime template table queries, override data easily traceable.

---

## Glossary

> **populated**: 已填充的（字段在写入时被预设默认值所填写）
> **join table**: 连接表（建立多对多关系的中间表，本处指 Template + Override 的分离设计）
> **constant**: 常量（运行时不可更改的固定值）
> **coalesce**: SQL 函数（返回参数列表中第一个非 NULL 值，本处用于覆盖逻辑：`coalesce(override, template)`）
> **traceable**: 可追溯的（override 数据可追踪其来源和修改历史）
> **rationale**: 理由/依据（决策背后的逻辑）
> **runtime**: 运行时（程序执行期间，本处指模板查询在请求时发生而非预计算）