# J6 Regional Cost Level / 区域费用水平


## Field ID
J6

## Section
J-Fees

## EN Label
Regional Cost Level

## ZH Label
区域费用水平

## Tier
1

## Source
LLM

## Expected Format
Enum (1-5)

## Prompt (Chinese)

```
与同城市/同省份的类似高职院校相比，"{college_name}"对留学生的整体费用水平（学费+住宿+生活费综合考虑）属于哪个档次？

请选择最接近的选项（只回答数字）：
1. 明显低于平均 — 在本地区同类院校中非常实惠
2. 略低于平均 — 比本地区多数院校便宜
3. 中等水平 — 在本城市/省份属于典型收费
4. 略高于平均 — 比本地区多数院校贵
5. 明显高于平均 — 在本地区属于高收费

如不确定请回答"未知"。
```

## Fallback Prompt

```
"{college_name}"费用在当地算贵还是便宜？
```

## Validation Rule
Integer 1-5 or "未知"

## Example Response
3

## Hallucination Risk
MEDIUM

## Cross-Validation
—

## Batch Group
—

## Notes
—

> src: 02R122
