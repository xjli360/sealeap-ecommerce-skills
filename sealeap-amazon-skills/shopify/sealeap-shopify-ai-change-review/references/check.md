# Shopify 商家侧 AI 草稿、应用及线上变更验收 · 离线核验

在当前 Skill 目录用 Python 3.10 或更高版本运行示例。工具仅从本地读取，不接入外部系统。

```sh
python3 scripts/check.py references/check.example.json
```

一次只核一个店铺及草稿版本。approved 是已明确同意的对象和字段，preview 为草稿，snapshot 为本次读取的字段版本。object 和 field 组成唯一键。value_ref 是能唯一指代内容的稳定版本引用，不能使用可变标题。from_version 和 version 应为不可变文本。布尔项依次确认权限、联动和恢复。没有获批项就用空列表。只检查列出的更新，不用于新增或删除对象。

## 合成案例预期

例中一个目标版本变更，另一个超出审批范围。返回 HOLD 且写入数恒为 0。匹配也只进入人工复核。

用自己的脱敏副本核查时保留字段类型和单位。未知金额不能填零。HOLD 表示待补资料或需复核，其他状态也不代替外部操作审批。
