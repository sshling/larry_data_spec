# A4 National Institution Code / 院校代码


## Field ID
A4

## Section
A-Identity

## EN Label
National Institution Code

## ZH Label
院校代码

## Tier
1

## Source
DATABASE

## Expected Format
5-digit integer

## Prompt (Chinese)

```
[DATABASE FIELD] 从教育部公开数据库直接获取。请勿使用LLM。
```

## Fallback Prompt

```
[不需要提示]
```

## Validation Rule
Exactly 5 digits

## Example Response
12608

## Hallucination Risk
N/A

## Cross-Validation
Must match MOE master list

## Batch Group
1

## Notes
PRIMARY KEY. Tier changed 2→1. Source: MOE DB.

> src: 02R005
