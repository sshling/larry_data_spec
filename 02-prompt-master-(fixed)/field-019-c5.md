# C5 Program Duration / 标准学制


## Field ID
C5

## Section
C-Programs

## EN Label
Program Duration

## ZH Label
标准学制

## Tier
1

## Source
LLM

## Expected Format
Enum (multi-select)

## Prompt (Chinese)

```
"{college_name}"的专业学制包含以下哪些？请返回所有适用的编号，逗号分隔。
1. 三年制（3年）
2. 二年制（2年）
3. 五年一贯制（初中起点5年）
4. "3+2"专本贯通（3年高职+2年本科）
5. 不确定
```

## Fallback Prompt

```
"{college_name}"有几年制的专业？
```

## Validation Rule
Comma-sep integers

## Example Response
1

## Hallucination Risk
L

## Cross-Validation
If 3→must accept post-middle-school students

## Batch Group
3

## Notes
[NEW] NEW FIELD. Critical missing data. Most colleges are 3-year, but 2-year, 5-year integrated, and 3+2 pathways exist. Determines visa duration, total cost, and student pipeline eligibility.

> src: 02R023
