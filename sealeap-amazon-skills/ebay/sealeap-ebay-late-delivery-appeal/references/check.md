# eBay 退款结案后妥投与费用追回核对 · 离线核验

在当前 Skill 目录用 Python 3.10 或更高版本运行示例。工具仅从本地读取，不接入外部系统。

```sh
python3 scripts/check.py references/check.example.json
```

resolution 为 platform 平台裁决、seller 自行退款、payment 支付争议或 unknown。closed 和 as_of 是按同一案件时区对齐的日期。只有平台裁决才计算相隔天数。第 30 天必须核具体时间，不在本表推定仍有效。case_eligible 和 new_evidence 由实际案件及证据确认。credits 仅放本案费用贷记及明确冲回，每个引用唯一，区分 pending 和 posted，不把原货款计入。

## 合成案例预期

结案后第 10 天且有新增证据，列为 REVIEW_APPEAL，待返 5 美元，已实收费用贷记为 0。

用自己的脱敏副本核查时保留字段类型和单位。未知金额不能填零。HOLD 表示待补资料或需复核，其他状态也不代替外部操作审批。
