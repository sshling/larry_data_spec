# I1 Total Student Enrollment / 在校生总数


## Field ID
I1

## Section
I-Enrollment

## EN Label
Total Student Enrollment

## ZH Label
在校生总数

## Tier
1

## Source
LLM

## Expected Format
Integer

## Prompt (Chinese)

```
"{college_name}"全日制在校生总数？请只返回数字。如不确定请回答"未知"。
```

## Fallback Prompt

```
"{college_name}"有多少学生？
```

## Validation Rule
Integer >0 or "未知"

## Example Response
6169

## Hallucination Risk
H

## Cross-Validation
Range 500-50000

## Batch Group
9

## Notes
⚠️ Changes yearly. Cross-ref quality report.

> src: 02R086
