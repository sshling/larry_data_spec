# E12 Student Services / 生活服务


## Field ID
E12

## Section
E-IntlSvc

## EN Label
Student Services

## ZH Label
生活服务

## Tier
2

## Source
LLM

## Expected Format
Integer list

## Prompt (Chinese)

```
"{college_name}"为留学生提供以下哪些服务？返回编号，逗号分隔。
1.接机 2.银行开户 3.SIM卡 4.文化活动 5.学伴制度 6.职业辅导
如不确定请回答"未知"。
```

## Fallback Prompt

```
"{college_name}"为留学生提供什么服务？
```

## Validation Rule
Comma-sep integers or "未知"

## Example Response
未知

## Hallucination Risk
M

## Cross-Validation
—

## Batch Group
5

## Notes
—

> src: 02R051
