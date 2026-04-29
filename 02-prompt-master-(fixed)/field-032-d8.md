# D8 International TVET Cooperation Programs / 国际职教合作项目

Technical and Vocational Education and Training  技术与职业教育及培训。

日常简称：职业技术教育 / 职教 / 技工教育

- TVET institution  ：职业院校
- TVET cooperation ：职教国际合作
- TVET curriculum   ：职业技能课程


## Field ID
D8

## Section
D-Industry

## EN Label
International TVET Cooperation Programs

## ZH Label
国际职教合作项目

## Tier
1

## Source
LLM

## Expected Format
Multi-line text

## Prompt (Chinese)

```
请查询"{college_name}"是否设有以下国际职业教育合作项目（不包括鲁班工坊，已单独统计）：

• 丝路学院（丝绸之路学院）
• 郑和学院/郑和研究中心
• 中文工坊
• 班·墨学院
• 大禹学院
• 詹天佑学院
• 毕昇工坊
• 其他国际职教合作品牌项目

请用中文回答，格式：项目名称|合作国家/地区（每行一个）。
如果没有以上任何项目，回答"无"。如果不确定，回答"未知"。
```

## Fallback Prompt

```
"{college_name}"有丝路学院或其他国际合作项目吗？
```

## Validation Rule
项目|国家 (one per line) or "无" or "未知"

## Example Response
丝路学院|泰国、老挝
中文工坊|印度尼西亚

## Hallucination Risk
MEDIUM

## Cross-Validation
—

## Batch Group
—

## Notes
—

> src: 02R037
