# C7 Internship Arrangement / 实习安排


## Field ID
C7

## Section
C-Programs

## EN Label
Internship Arrangement

## ZH Label
实习安排

## Tier
1

## Source
LLM

## Expected Format
Structured

## Prompt (Chinese)

```
"{college_name}"的顶岗实习/岗位实习安排是怎样的？请按格式回答（严格用竖线|分隔）：
实习开始时间（如"第5学期"或"第3年"）|实习时长（月）|是否带薪（是/否/视企业）|实习安排方式（学校统一安排/学生自主联系/两者皆可）
如没有集中实习期请回答"无"。如不确定请回答"未知"。
```

## Fallback Prompt

```
"{college_name}"的实习怎么安排？什么时候开始？带薪吗？
```

## Validation Rule
Structured or "无" or "未知"

## Example Response
第5学期|6个月|视企业|学校统一安排

## Hallucination Risk
H

## Cross-Validation
Must align with C6 training model

## Batch Group
3

## Notes
[NEW] NEW FIELD. Answers: When does internship start? How long? Paid? School-arranged or self-found? Critical for Thai student internship planning — determines when Alifa can place students and whether they earn income.

> src: 02R025
