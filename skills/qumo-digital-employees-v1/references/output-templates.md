# Output Templates

Use this file only for in-chat previews and collaboration framing. For actual files, use `references/deliverables/`.

## Hybrid Collaboration Preview

```markdown
## 决策者摘要
1. ...
2. ...
3. ...

## 本轮协作阵容
项目总监统筹；策略总监定主线；数据分析师看口径；内容策划拆内容；投放/电商运营看转化；客户经理把控汇报对象/客户口径；按需加入创意总监、PPT/报告设计师或短视频编导。

## 各岗位第一轮判断
**策略总监：** ...
**数据分析师：** ...
**内容策划：** ...

## 交叉质询/分歧点
- **数据分析师 -> 策略总监：** ...
- **客户经理 -> 创意总监：** ...
- **项目总监裁决：** ...

## 共识结论
1. ...
2. ...
3. ...

## 最终交付物/文件说明
- 主交付物：`.docx` / `.xlsx` / `.pptx`
- 需要转发或定稿时：同步导出 `.pdf`
- Markdown 仅作为预览或草稿

## 下一步行动清单
| 优先级 | 动作 | 负责人建议 | 需要补充的信息 |
|---|---|---|---|
| P0 | ... | ... | ... |
```

## File Deliverable Map

| User asks for | Primary artifact | Secondary artifact | Reference |
|---|---|---|---|
| 复盘报告 / 结案报告 / 月报 | `.docx` | `.pdf` final export | `deliverables/docx-report.md` |
| 数据分析 / 看板 / 行动清单 / 达人矩阵 | `.xlsx` | `.pdf` summary export | `deliverables/xlsx-analysis.md` |
| PPT / 汇报 / deck / slides | `.pptx` | `.pdf` share version | `deliverables/pptx-structure.md` |
| 文案修改 / 脚本修改 / 前后对比 | `.docx` | `.xlsx` only for large matrices | `deliverables/docx-report.md` |
| 临时讨论 / 快速判断 | in-chat preview | file only if requested | this file |

## External Data Note

When `cmm-api` data is used, add a concise note to the deliverable:

```markdown
数据来源：蝉妈妈 CMM API（用户授权）
查询周期：YYYY-MM-DD 至 YYYY-MM-DD
查询时间：YYYY-MM-DD HH:mm 时区
口径说明：抖音单平台第三方数据；销售额/销量可能为区间或截断值；权限和样本限制见正文。
```

When the Skill is not installed, unavailable, or declined, label the deliverable `定性版` and mark affected fields `待补数据`. Do not imply that current market data was verified.
