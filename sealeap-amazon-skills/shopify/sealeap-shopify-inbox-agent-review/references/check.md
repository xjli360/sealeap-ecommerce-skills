# Shopify Inbox 自动客服答复与人工接管验收 · 离线核验

在当前 Skill 目录用 Python 3.10 或更高版本运行示例。工具仅从本地读取，不接入外部系统。

```sh
python3 scripts/check.py references/check.example.json
```

人工先按有效政策与对话回执标注每个 case。只输入代号和布尔值，不传聊天记录。facts_verified、privacy_ok、within_authority 分别核事实、隐私及权限。human_requested 表示需人工的会话，handoff_available 是实际可用性。在线检查 queued、context_preserved 及 staff_accepted，离线检查 contact_shown、contact_verified 和 claimed_email_sent。工具只统计人工标注，不能代替内容审查。

## 合成案例预期

两次需要人工，一次正确路由，无人实际接管。离线样本声称邮件已经发出，整体 HOLD。

用自己的脱敏副本核查时保留字段类型和单位。未知金额不能填零。HOLD 表示待补资料或需复核，其他状态也不代替外部操作审批。
