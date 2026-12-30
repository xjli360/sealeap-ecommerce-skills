# Shopify 商品 CSV 覆盖与变体图片预检 · 离线核验

在当前 Skill 目录用 Python 3.10 或更高版本运行示例。工具仅从本地读取，不接入外部系统。

```sh
python3 scripts/check.py references/check.example.json
```

示例 JSON 的三段 CSV 对应 current 当前、incoming 待导入、approved 核准图表。可改用命令 python3 scripts/check.py --csv overwrite 当前.csv 待导入.csv 已核准.csv，新增模式将 overwrite 改为 new。使用 UTF-8 逗号分隔表，先将实际列映射成 Handle、Variant SKU、Option1 Name、Option1 Value、Variant Image，多属性连续扩展到 Option2 与 Option3。只检查非空、唯一 SKU 的可对照模板。省略列与空列分核，单纯追加图集的行另列。大小写与地址参数默认保留。核准图表必须独立核实。报告提示人工检查新增、缺行和空字段，不声称平台已经删除或写入。全新店没有基线时先人工核实，无需伪造旧行。

## 合成案例预期

示例虽然只有顺序和图片映射变化，仍报两条 wrong_variant_image。通过时仅标 SAMPLE_REVIEW，必须再核导入后真实结果。

用自己的脱敏副本核查时保留字段类型和单位。未知金额不能填零。HOLD 表示待补资料或需复核，其他状态也不代替外部操作审批。
