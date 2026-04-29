# G9 Nearest International Airport / 最近国际机场


## Field ID
G9

## Section
G-Location

## EN Label
Nearest International Airport

## ZH Label
最近国际机场

## Tier
2

## Source
LLM

## Expected Format
Text

## Prompt (Chinese)

```
距离"{college_name}"最近的国际机场？请按格式（严格用竖线|分隔）：机场名|距离(km)|车程。如不确定请回答"未知"。
```

## Fallback Prompt

```
"{college_name}"最近的国际机场？
```

## Validation Rule
Name|distance|time or "未知"

## Example Response
重庆江北国际机场|25km|40分钟

## Hallucination Risk
M

## Cross-Validation
—

## Batch Group
7

## Notes
—

> src: 02R071
