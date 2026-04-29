# E6 Student Accommodation / 留学生宿舍


## Field ID
E6

## Section
E-IntlSvc

## EN Label
Student Accommodation

## ZH Label
留学生宿舍

## Tier
1

## Source
LLM

## Expected Format
Boolean + Room config

## Prompt (Chinese)

```
"{college_name}"是否为留学生提供校内宿舍？

请按格式回答（用竖线|分隔）：是否提供|房型配置

是否提供：是/否/未知
房型配置：如 "2人间、4人间"、"4人间、6人间"、"单人间、双人间、4人间" 等
常见配置：2人间、4人间、6人间、8人间

如没有请回答"无"。如不确定请回答"未知"。
```

## Fallback Prompt

```
"{college_name}"有留学生宿舍吗？几人间？
```

## Validation Rule
"是|房型" or "无" or "未知"

## Example Response
是|2人间、4人间

## Hallucination Risk
M

## Cross-Validation
If E1=3→"无"

## Batch Group
5

## Notes
—

> src: 02R046
