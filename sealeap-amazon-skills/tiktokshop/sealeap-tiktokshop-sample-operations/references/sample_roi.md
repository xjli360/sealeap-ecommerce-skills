# 寄样批次的回本日与下一批现金上限 · 离线核验

在当前 Skill 目录用 Python 3.10 或更高版本运行示例。工具仅从本地读取，不接入外部系统。

```sh
python3 scripts/sample_roi.py references/sample_roi.example.json
```

输入同一批次同一币种，sunk_cost 包含失败样品等本批固定成本。retained_margin 已扣单笔可变佣金。retained 与 pending 使用互斥、去重的已留存和待观察订单数，additional_loss_per_return 为未决订单退回后新增的单笔净损失。cash 扣除预留 reserved 和已承诺未付 promised 后，按 cash_per_sample 估计现金件数上限。还需人工核对发货额度、授权、商品组合及真实到账。不同单品贡献差异大时不套此模型。

## 合成案例预期

示例需 50 个留存订单，贡献区间 −84 至 36。最多可负担 18 件只是现金边界，整体仍是 HOLD。

用自己的脱敏副本核查时保留字段类型和单位。未知金额不能填零。HOLD 表示待补资料或需复核，其他状态也不代替外部操作审批。
