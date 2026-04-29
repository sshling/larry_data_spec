# A13 About / 院校简介


## Field ID
A13

## Section
A-Identity

## EN Label
About

## ZH Label
院校简介

## Tier
1

## Source
LLM

## Expected Format
Chinese text 300-500字

## Prompt (Chinese)

```
请用中文撰写"{college_name}"的院校简介（300-500字），包含：1.建校历史 2.地理位置 3.主要院系和优势专业 4.办学规模 5.企业合作情况 6.主要荣誉。如信息不足，请基于已知信息撰写，并标注"[待核实]"。
```

## Fallback Prompt

```
请简要介绍一下"{college_name}"，300-500字。
```

## Validation Rule
Chinese text 300-500 chars

## Example Response
[长文本]

## Hallucination Risk
M

## Cross-Validation
—

## Batch Group
1

## Notes
Format fixed: was "200-300 EN words"

> src: 02R013
