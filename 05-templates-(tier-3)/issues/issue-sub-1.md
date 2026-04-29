# Long Text Rendering Format

- **Stakeholders**: PM | Dev
- **Severity**: Medium
- **Location**: C15 / K12 / L3 — detail page long-text components
- **Question**: Should long-text fields be stored and rendered as Markdown, HTML, or plain text?

**Details**

C15 (enrollment notes) / K12 (post-graduation outcomes) / L3 (campus culture) — which rendering format?

**Suggested direction**

- **Unified Markdown**: Frontend uses `react-markdown` + `rehype-sanitize` (whitelist-only); no raw HTML allowed.

---

## Glossary

> **rendered**: 已渲染的（原始文本经过转换后显示为格式化输出的状态）
> **post-graduation outcomes**: graduate destination statistics（毕业生去向，留学行业中指毕业后就业/深造统计）
> **sanitize**: 清洁化处理（移除潜在危险内容的安全过滤，本处指 `rehype-sanitize` 对 Markdown 输出的 XSS 防护）
> **whitelist**: 白名单（只允许通过的允许列表，本处指安全策略中仅允许预设的 Markdown 元素通过）