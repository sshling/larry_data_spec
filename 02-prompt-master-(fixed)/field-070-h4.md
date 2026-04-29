# H4 Medical & Health Services / 医疗设施


## Field ID
H4

## Section
H-Livability

## EN Label
Medical & Health Services

## ZH Label
医疗设施

## Tier
2

## Source
LLM

## Expected Format
Structured

## Prompt (Chinese)

```
"{college_name}"校内有医务室吗？最近医院是哪个？请按格式（严格用竖线|分隔）：有无医务室(是/否)|最近医院|距离(km)。如不确定请回答"未知"。
```

## Fallback Prompt

```
"{college_name}"有校内医务室吗？
```

## Validation Rule
Structured or "未知"

## Example Response
是|XX区人民医院|3km

## Hallucination Risk
M

## Cross-Validation
—

## Batch Group
8

## Notes
—

> src: 02R081
