# C6 Study & Internship Model / 培养模式


## Field ID
C6

## Section
C-Programs

## EN Label
Study & Internship Model

## ZH Label
培养模式

## Tier
1

## Source
LLM

## Expected Format
Enum

## Prompt (Chinese)

```
"{college_name}"的主要人才培养模式是以下哪一种？请只返回选项编号。
1. "2+1"模式（2年校内学习 + 1年顶岗实习）
2. "2.5+0.5"模式（2.5年校内 + 0.5年实习）
3. "2+0.5+0.5"模式（2年校内 + 半年实训 + 半年实习）
4. 全程校内（3+0，无集中实习期）
5. 因专业而异，多种模式并存
6. 不确定
```

## Fallback Prompt

```
"{college_name}"的培养模式是2+1还是其他？1-6。
```

## Validation Rule
Integer 1-6

## Example Response
1

## Hallucination Risk
M

## Cross-Validation
If 1 or 2→D2 should have 订单班

## Batch Group
3

## Notes
[NEW] NEW FIELD. THE critical missing field. "2+1" means students spend final year in paid enterprise internships — this IS the business model for Thai student placement. Without this field, cannot distinguish campus-only colleges from work-integrated ones.

> src: 02R024
