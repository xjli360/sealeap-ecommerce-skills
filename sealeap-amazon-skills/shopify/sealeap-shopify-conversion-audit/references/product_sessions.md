# Shopify 商品会话与超过 100% 的加购率 · 离线核验

在当前 Skill 目录用 Python 3.10 或更高版本运行示例。工具仅从本地读取，不接入外部系统。

```sh
python3 scripts/product_sessions.py references/product_sessions.example.json
```

只处理已授权或合成的商品事件。scope 固定店铺、日期、时区、浏览器检测与人机筛选。product、session 用匿名标识，step 为 view、cart、checkout 或 purchase。每种步骤对每款商品分别按会话去重。只有汇总报表时不得臆造明细。cart_over_view 为比值，分母为零返回 null。unique_observed_sessions 只表示本输入中出现的不同会话数。

## 合成案例预期

blue 只有 1 个详情浏览会话和 2 个加购会话。尽管同一会话重复加购，结果仍为 2，另列 1 个未见浏览的加购。跨商品共有 3 个不同会话。

用自己的脱敏副本核查时保留字段类型和单位。未知金额不能填零。HOLD 表示待补资料或需复核，其他状态也不代替外部操作审批。
