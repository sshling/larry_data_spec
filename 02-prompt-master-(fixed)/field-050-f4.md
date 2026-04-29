# F4 Required Documents / 申请材料


## Field ID
F4

## Section
F-Admissions

## EN Label
Required Documents

## ZH Label
申请材料

## Tier
1

## Source
TEMPLATE

## Expected Format
Integer list

## Prompt (Chinese)

```
"{college_name}"留学生申请需要哪些材料？返回编号，逗号分隔。
1.护照 2.学历证明 3.成绩单 4.照片 5.体检表 6.无犯罪证明 7.存款证明 8.HSK证书 9.申请表 10.学习计划
如不确定请回答"未知"。
```

## Fallback Prompt

```
"{college_name}"申请需要什么材料？
```

## Validation Rule
Comma-sep integers or "未知"

## Example Response
未知

## Hallucination Risk
M

## Cross-Validation
—

## Batch Group
6

## Notes
—

> src: 02R059
