# Shopify 批发询盘与报价权限核对 · 离线核验

在当前 Skill 目录用 Python 3.10 或更高版本运行示例。工具仅从本地读取，不接入外部系统。

```sh
python3 scripts/check.py references/check.example.json
```

用代号给出 product、spec、destination、requested_date 及订购单位 units。先人工核联系人、地点、目录、条款与交期。location_ref 和 price_location_ref 对应地点与报价目录的适用地点。所有数量按同一销售单位，moq 为起订量，net_price 为单位可确认净收入，unit_cost 为单件成本。运费和其他成本按整批填写，minimum 是批次最低贡献。仅用于已核报价明细，不能检验身份真伪或授信。 requested_date 为期望日期，格式 YYYY-MM-DD。

## 合成案例预期

批次净贡献为 120 加元，进入草稿复核。地点未核时返回 HOLD，不输出价格和净贡献。

用自己的脱敏副本核查时保留字段类型和单位。未知金额不能填零。HOLD 表示待补资料或需复核，其他状态也不代替外部操作审批。
