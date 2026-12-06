# 离线计算输入

一个输入仅覆盖一个活动、账户时区和币种。eligibility 取 confirmed、unknown 或 ineligible，须先回读资格及操作历史。日模式 hours 为完整的有收入小时及其最低目标，包含可验证的零收入小时也可；每行须有带 UTC 偏移的整点，同一账户当地日期。七日模式提供完整 spend、gmv、target、平台报告的 reported_final_roi 和配置的 growth_investment；缺最终 ROI 时标记资格未知。display_decimals 仅用于显示，另保留未取整估计。

[合成输入](input.example.json)可直接交给[计算脚本](../scripts/roi_credit.py)。在包目录运行：

    python3 scripts/roi_credit.py references/input.example.json

输出到标准输出。输入错误返回非零退出码，不更改账户。

[七日模式合成输入](growth.example.json)在资格确认时估算 100.00 个货币单位的广告金，到账另行回读。
