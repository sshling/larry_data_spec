# Multi-Language Extension

- **Stakeholders**: PM | Arch
- **Severity**: Low
- **Location**: `config/college_templates.php` / i18n
- **Question**: How to add Thai/Indonesian templates in the future?

**Details**

V1 is zh + en only. V2 may add more languages. Template storage structure needs an extension point.

**Suggested direction**

- **Multi-language**: `config/college_templates.php` grouped by `locale` at top level (`['zh' => [...], 'en' => [...]]`); adding a new language = adding a new key.

---

## Glossary

> **extension point**: 扩展点（架构中预留的接口或位置，便于未来新增功能而不破坏现有结构）
> **locale**: 语言区域标识符（如 `zh`、`en`、`th`，区分不同语言及其地区变体）