# F1 Intake Semesters / 招生批次


## Field ID
F1

## Section
F-Admissions

## EN Label
Intake Semesters

## ZH Label
招生批次

## Tier
1

## Source
LLM

## Expected Format
Enum

## Prompt (Chinese)

```
"{college_name}"留学生入学批次？请只返回选项编号。
1. 仅秋季（9月）
2. 春季+秋季
3. 滚动招生
4. 需联系确认
5. 不确定
```

## Fallback Prompt

```
"{college_name}"留学生什么时候入学？1-5。
```

## Validation Rule
Integer 1-5

## Example Response
5

## Hallucination Risk
M

## Cross-Validation
—

## Batch Group
6

## Notes
—

> src: 02R056
