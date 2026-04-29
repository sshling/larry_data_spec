# D9 Key Internship Industries / 主要实习行业


## Field ID
D9

## Section
D-Industry

## EN Label
Key Internship Industries

## ZH Label
主要实习行业

## Tier
1

## Source
LLM

## Expected Format
Integer list

## Prompt (Chinese)

```
"{college_name}"学生实习主要涉及哪些行业？请只返回编号，用逗号分隔。
1.汽车/新能源车 2.航空 3.IT/软件 4.电子商务 5.医疗健康 6.酒店餐饮 7.建筑工程 8.农业 9.物流 10.金融 11.新能源 12.机器人/AI 13.教育 14.文化艺术 15.制造业
如不确定请回答"未知"。
```

## Fallback Prompt

```
"{college_name}"学生在哪些行业实习？
```

## Validation Rule
Comma-sep integers or "未知"

## Example Response
1,2,6

## Hallucination Risk
M

## Cross-Validation
Should align with D1

## Batch Group
4

## Notes
—

> src: 02R038
