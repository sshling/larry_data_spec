# C12 Qualification Awarded / 授予学历/证书


## Field ID
C12

## Section
C-Programs

## EN Label
Qualification Awarded

## ZH Label
授予学历/证书

## Tier
1

## Source
LLM

## Expected Format
Enum

## Prompt (Chinese)

```
"{college_name}"毕业生获得什么学历？请只返回选项编号。
1. 大专文凭（高职专科毕业证书）
2. 职业本科学位（学士学位）
3. 两者都有（部分专业本科）
4. 培训证书（非学历教育）
5. 不确定
```

## Fallback Prompt

```
"{college_name}"毕业生拿什么文凭？1-5。
```

## Validation Rule
Integer 1-5

## Example Response
1

## Hallucination Risk
L

## Cross-Validation
Must align with A5

## Batch Group
3

## Notes
[RENUMBERED] Was C9.

> src: 02R030
