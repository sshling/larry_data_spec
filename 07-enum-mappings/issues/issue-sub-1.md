## Enum storage approach

- **Stakeholders**: Arch | Dev
- **Severity**: High
- **Location**: `enum-mappings.md` / `enum_values` table / colleges schema
- **Question**: Store enum fields as English strings, integer + join table, or integer + PG VIEW?

**Details**

Three options:

1. Store English string directly (`accommodation_type='dorm'`)
2. Store integer + dictionary table (`accommodation_type=1` + `enum_values` table)
3. Store integer + PG VIEW for join

**Suggested direction**

Option 2: integer + dictionary table. The `enum_values` table (`field_name, int_value, code_str, label_zh, label_en`) serves as the runtime dictionary; the colleges table stores `SMALLINT` for each enum field.

Rationale: Saves storage + strict ingest validation + frontend can cache dictionary for batch translation; VIEW kept as readable debug aid for DBA.

> 1. dictionary table：字典表（存放键值对映射的参考表）
> 2. runtime dictionary：运行时字典（程序运行期间实时查询的字典）
> 3. ingest validation：摄入校验（数据导入时的校验逻辑）
> 4. batch translation：批量翻译（前端缓存字典后成批翻译）
> 5. DBA (Database Administrator)：数据库管理员
> 6. rationale：理由/依据
>
> 段落总结：推荐方案 2（整数 + 字典表）。字典表 `enum_values` 作为运行时字典，colleges 表以 SMALLINT 存储枚举值。理由：节省存储空间 + 严格的摄入校验 + 前端可缓存字典实现批量翻译；保留 VIEW 作为 DBA 可读的调试辅助工具。

---

## 术语与缩写

| 术语 | 含义 |
|------|------|
| dictionary table | 字典表（存放键值对映射的参考表） |
| runtime dictionary | 运行时字典（程序运行期间实时查询的字典） |
| ingest validation | 摄入校验（数据导入时的校验逻辑） |
| batch translation | 批量翻译（前端缓存字典后成批翻译） |
| DBA (Database Administrator) | 数据库管理员 |
| rationale | 理由/依据 |
