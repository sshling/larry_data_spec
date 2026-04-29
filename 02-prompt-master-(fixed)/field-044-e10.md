# E10 Chinese Proficiency Requirement / 汉语水平要求


## Field ID
E10

## Section
E-IntlSvc

## EN Label
Chinese Proficiency Requirement

## ZH Label
汉语水平要求

## Tier
1

## Source
LLM

## Expected Format
Enum

## Prompt (Chinese)

```
"{college_name}"对留学生的汉语要求？请只返回选项编号。
1. HSK4+
2. HSK3
3. HSK1-2
4. 无要求（提供培训）
5. 视专业而定
6. 不确定
```

## Fallback Prompt

```
"{college_name}"要求HSK几级？1-6。
```

## Validation Rule
Integer 1-6

## Example Response
6

## Hallucination Risk
M

## Cross-Validation
—

## Batch Group
5

## Notes
—

> src: 02R050
