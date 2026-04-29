# C8 Programs for International Students / 留学生可选专业


## Field ID
C8

## Section
C-Programs

## EN Label
Programs for International Students

## ZH Label
留学生可选专业

## Tier
1

## Source
LLM

## Expected Format
Text

## Prompt (Chinese)

```
"{college_name}"的哪些专业对外国留学生开放？请列出留学生可以报读的专业名称，每行一个。如全部专业均可请回答"全部"。如没有留学生专业请回答"无"。如不确定请回答"未知"。
```

## Fallback Prompt

```
"{college_name}"哪些专业招留学生？
```

## Validation Rule
"全部" or list or "无" or "未知"

## Example Response
未知

## Hallucination Risk
M

## Cross-Validation
Must be subset of C2; If E1=3→"无"

## Batch Group
3

## Notes
[NEW] NEW FIELD. Critical gap: B6/E1 tells us if the INSTITUTION accepts intl students, but most colleges only open 3-8 of their 20+ programs to foreigners. Without this, we show 28 programs but the student can only choose 5.

> src: 02R026
