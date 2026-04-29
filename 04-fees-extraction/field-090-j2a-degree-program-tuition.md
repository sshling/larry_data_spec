# J2a Degree Program Tuition / 学历教育学费


## Field ID
J2a

## Section
J-Fees

## EN Label
Degree Program Tuition

## ZH Label
学历教育学费

## Tier
1

## Format
Integer RMB/year

## Route
A: DIRECT

## Prompt (Chinese)

```
"{college_name}"全日制留学生学历教育（大专/本科）学费是多少元/年？

只返回一个数字（留学生统一标准学费）。
如果不同专业有不同收费，请返回最常见/最具代表性的标准学费。
注意：只回答学历教育（大专或本科专业）的学费，不包括语言培训费。
如不确定请回答"未知"。
```

## Fallback

```
"{college_name}"留学生一年学费多少？
```

## Validation Rule
Single integer (e.g. 15000) or "未知". NO ranges.

## Example Response
15000

## Hall.
H

## Batch
F

## Notes

**高幻觉风险**：LLM 容易编造看似合理的学费数字。摄入侧必须使用 2 个以上 LLM 交叉验证。

> src: 04R003
