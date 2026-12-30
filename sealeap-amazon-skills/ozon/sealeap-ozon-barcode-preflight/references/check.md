# Ozon FBO 实物与 FBS 整卡条码预检 · 离线核验

在当前 Skill 目录用 Python 3.10 或更高版本运行示例。工具仅从本地读取，不接入外部系统。

```sh
python3 scripts/check.py references/check.example.json
```

一份输入对应相同合同、账户和交接时点。handover 用当地日，mpstats_ref 仅放已核清单的匿名引用，示例不代表真实授权。platform_checked 列平台确实核过的码，platform_duplicates 列平台提示有冲突的码。card 是交接时卡片的条码集合，scanned 是实物去重码集，均用字符串。item 要能区别实物品种。scope_complete 指 FBO 的扫描或 FBS 的卡片范围已齐。marked_exception 为 true 或未知时单独交给人工复核。

## 合成案例预期

同一商品两种路径。FBO 扫描码无命中，另列卡片旧提示。FBS 卡内 008 命中，整体 HOLD。示例只用于检查规则，真实数据仍须遵守 MPstats 与授权要求。

用自己的脱敏副本核查时保留字段类型和单位。未知金额不能填零。HOLD 表示待补资料或需复核，其他状态也不代替外部操作审批。
