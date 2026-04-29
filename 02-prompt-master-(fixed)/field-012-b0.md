# B0 Quality Rating / 综合质量等级


## Field ID
B0

## Section
B-Quality

## EN Label
Quality Rating

## ZH Label
综合质量等级

## Tier
1

## Source
COMPUTED

## Expected Format
Stars ★-★★★★★

## Prompt (Chinese)

```
[COMPUTED FIELD] 根据 B1, B4, B5 自动计算（B2/B3 编号未启用）：
★★★★★=双高A档学校 ★★★★=双高B/C档学校或A档专业群 ★★★=国家示范/骨干或双高B/C专业群 ★★=省级示范/骨干 ★=其他
```

## Fallback Prompt

```
[不需要提示]
```

## Validation Rule
Integer 1-5 stars

## Example Response
★

## Hallucination Risk
N/A

## Cross-Validation
Depends on B1,B4,B5

## Batch Group
0

## Notes
NEW: Was missing from v1 sheet

> src: 02R015
