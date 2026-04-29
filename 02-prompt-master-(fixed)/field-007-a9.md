# A9 Subject Specialization / 院校类别


## Field ID
A9

## Section
A-Identity

## EN Label
Subject Specialization

## ZH Label
院校类别

## Tier
2

## Source
LLM

## Expected Format
Enum

## Prompt (Chinese)

```
"{college_name}"属于以下哪种院校类别？请只返回选项编号。
1.理工 2.综合 3.财经 4.农林 5.医药 6.师范 7.艺术 8.政法 9.民族 10.体育 11.不确定
```

## Fallback Prompt

```
"{college_name}"是什么类别？请回答1-11。
```

## Validation Rule
Integer 1-11

## Example Response
2

## Hallucination Risk
L

## Cross-Validation
Should align with  categories

## Batch Group
1

## Notes
Tier changed 3→2

> src: 02R009
