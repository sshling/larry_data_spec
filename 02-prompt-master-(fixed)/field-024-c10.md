# C10 Chinese Language Preparation / 汉语预科/培训


## Field ID
C10

## Section
C-Programs

## EN Label
Chinese Language Preparation

## ZH Label
汉语预科/培训

## Tier
1

## Source
LLM

## Expected Format
Boolean + Duration text

## Prompt (Chinese)

```
"{college_name}"是否为留学生提供汉语培训或预科课程？

请按格式回答（用竖线|分隔）：是否提供|课程时长

是否提供：是/否/未知
课程时长：如 "1学期"、"1学年"、"6个月" 等

如不提供请回答"否"。如不确定请回答"未知"。
```

## Fallback Prompt

```
"{college_name}"有留学生汉语课程吗？多长时间？
```

## Validation Rule
"是|时长" or "否" or "未知"

## Example Response
是|1学期

## Hallucination Risk
M

## Cross-Validation
—

## Batch Group
3

## Notes
[RENUMBERED] Was C7.

> src: 02R028
