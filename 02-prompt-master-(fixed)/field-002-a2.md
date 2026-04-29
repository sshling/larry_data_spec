# A2 College Name (Chinese) / 中文校名


## Field ID
A2

## Section
A-Identity

## EN Label
College Name (Chinese)

## ZH Label
中文校名

## Tier
1

## Source
DATABASE

## Expected Format
Text

## Prompt (Chinese)

```
[DATABASE FIELD] 直接从教育部院校名单获取。{college_name}即为此字段值。
```

## Fallback Prompt

```
[不需要提示]
```

## Validation Rule
Non-empty Chinese

## Example Response
重庆海联职业技术学院

## Hallucination Risk
N/A

## Cross-Validation
—

## Batch Group
1

## Notes
Source: MOE master list. Do NOT send to LLM.

> src: 02R004
