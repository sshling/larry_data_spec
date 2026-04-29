# Data consistency (C2 → C4/C8/C9 linkage)

- **Stakeholders**: Dev | Data | Arch
- **Severity**: High
- **Location**: C2 / C4 / C8 / C9 — `02-prompt-master-(fixed)/field-017-c2.md` etc.
- **Question**: When C2 (program directory) changes, how are C4/C8/C9 validated for consistency? DB trigger, cron job, or ingest-time validation?

**Details**

C2 (program directory) is the foundation for C4 (featured programs) / C8 (programs for intl students) / C9 (English-taught programs). If C2 changes, downstream fields may become inconsistent.

**Suggested direction**

- **Ingest-time validation**: Service-layer validator (`ProgramConsistencyValidator`) runs before insert; no PG triggers.
- If data team pushes C2 that conflicts with C4 → 422 reject with specific error fields.

---

## Glossary

> **linkage**: 关联/联动（一个字段值的变化如何连带影响其他字段的有效性）
> **downstream**: 下游的（依赖上游数据而存在的字段或系统）
> **inconsistent**: 不一致的（字段间业务规则冲突，如 C4 引用了 C2 中已删除的专业）
> **ingest-time**: 导入时（数据摄入时，在数据写入数据库之前进行校验的时间节点）
> **validator**: 验证器（校验数据是否符合业务规则的逻辑单元）
> **ingest**: 摄入/导入（外部数据通过 API 进入本系统的过程）