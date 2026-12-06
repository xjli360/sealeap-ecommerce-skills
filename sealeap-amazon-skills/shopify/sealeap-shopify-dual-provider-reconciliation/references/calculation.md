# 离线计算输入

输入为已规范化的 events 和 payouts 数组。event_id 必须是处理商中独立的经济事件键，退款用 parent_capture_event_id 指向原捕获。capture、refund、withheld_fee、chargeback 使用正金额；adjustment 用带符号金额；failed、authorization、void 只作记录。当前批次未归属的事件用 null，银行未到账也用 null。外部 Shopify Billing 费用另列，不能塞入 withheld_fee。跨币种结算须先提供实际清算币种与可核汇兑流水。

[合成输入](input.example.json)可直接交给[计算脚本](../scripts/reconcile.py)。在包目录运行：

    python3 scripts/reconcile.py references/input.example.json

输出到标准输出。输入错误返回非零退出码，不更改账户。
