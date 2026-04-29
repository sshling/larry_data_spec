# C4 Featured Programs / 重点/骨干/品牌专业


## Field ID
C4

## Section
C-Programs

## EN Label
Featured Programs

## ZH Label
重点/骨干/品牌专业

## Tier
1

## Source
LLM

## Expected Format
Multi-line tagged

## Prompt (Chinese)

```
"{college_name}"获得过国家级、省级或校级认定的重点专业、骨干专业、品牌专业、特色专业有哪些？请每行一个，格式：级别|类型|专业名称（严格用竖线|分隔）。
级别：国家级、省级、校级
类型：重点、骨干、品牌、特色
如不确定请回答"未知"。
```

## Fallback Prompt

```
"{college_name}"有哪些国家级/省级重点专业或骨干专业？
```

## Validation Rule
Multi-line or "未知"

## Example Response
省级|骨干|空中乘务
校级|特色|新能源汽车技术

## Hallucination Risk
M

## Cross-Validation
Programs must appear in C2

## Batch Group
3

## Notes
[MERGED] MERGED old C4 (重点专业) + old C5 (骨干专业). Were separate fields asking nearly identical questions — both are "government-designated quality programs" at different label names. One API call instead of two. Saves 1,554 calls.

> src: 02R022
