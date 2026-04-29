# F5 Health Check Requirement / 体检要求


## Field ID
F5

## Section
F-Admissions

## EN Label
Health Check Requirement

## ZH Label
体检要求

## Tier
2

## Source
TEMPLATE

## Expected Format
Enum

## Prompt (Chinese)

```
"{college_name}"对留学生体检要求？请只返回选项编号。
1. 出发前须完成
2. 到校后安排
3. 短期不需要
4. 不确定
```

## Fallback Prompt

```
"{college_name}"留学生需要体检吗？1-4。
```

## Validation Rule
Integer 1-4

## Example Response
4

## Hallucination Risk
L

## Cross-Validation
—

## Batch Group
6

## Notes
—

> src: 02R060
