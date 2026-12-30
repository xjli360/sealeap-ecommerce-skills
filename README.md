<div align="center">
  <p><a href="https://sealeap.cn"><img src="assets/sealeap-logo.png" width="116" alt="SeaLeap Logo" /></a></p>
  <h1>SeaLeap eCommerce Skills</h1>
  <p><strong>把八大电商平台的公开经验，整理成可以交给 AI Agent 执行的工作流。</strong></p>
  <p>Shopify · Etsy · eBay · TikTok Shop · Walmart · Mercado Libre · OZON · Wayfair<br/>从选品与利润，到商品、内容、履约、广告与归因。</p>
  <p>
    <a href="https://sealeap.cn/"><img src="https://img.shields.io/badge/Website-sealeap.cn-0ea5e9?style=for-the-badge" alt="SeaLeap 官网" /></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge" alt="MIT License" /></a>
    <img src="https://img.shields.io/badge/Skills-204-00a8e1?style=for-the-badge" alt="204 Skills" />
    <img src="https://img.shields.io/badge/Platforms-8-8b5cf6?style=for-the-badge" alt="8 Platforms" />
    <img src="https://img.shields.io/badge/Free-100%25-22c55e?style=for-the-badge" alt="完全免费" />
    <a href="https://github.com/xjli360/sealeap-ecommerce-skills/stargazers"><img src="https://img.shields.io/github/stars/xjli360/sealeap-ecommerce-skills?style=for-the-badge&logo=github" alt="GitHub stars" /></a>
  </p>
  <p><a href="#sealeap-开源项目">开源项目</a> · <a href="#项目目标">项目目标</a> · <a href="#技能目录">技能目录</a> · <a href="#开始使用">开始使用</a> · <a href="#来源与质量">来源与质量</a> · <a href="#免费开源">免费开源</a> · <a href="#关于-sealeap">关于 SeaLeap</a></p>
</div>

## SeaLeap 开源项目

从亚马逊经营、多平台运营到电商界面设计，按任务选择配套项目：

| 项目 | 内容与用途 |
| --- | --- |
| [sealeap-amazon-skills](https://github.com/xjli360/sealeap-amazon-skills) | 亚马逊选品、Listing、广告、库存与经营的 Agent Skills。 |
| [sealeap-ecommerce-skills](https://github.com/xjli360/sealeap-ecommerce-skills)（本仓库） | Shopify、Etsy、eBay、TikTok Shop、Walmart、Mercado Libre、OZON、Wayfair 等平台的选品、运营与广告工作流。 |
| [awesome-design-md-ecommerce](https://github.com/xjli360/awesome-design-md-ecommerce) | 电商品牌的 `DESIGN.md` 设计系统，供 AI 生成独立站、商品页和品牌界面时参考。 |

## 项目目标

让电商知识成为可复用的判断与操作能力。每个 Skill 明确适用任务、必要输入、处理步骤、决策条件、交付物和容易误判的场景，帮助卖家和 Agent 从“知道概念”走到“能完成一项具体工作”。

同主题的多条来源合并提炼，不按作者或视频重复建目录。各平台规则与经营方式不同，保留平台差异。内容使用公开网络资料和模型综合，不导入本地业务 Skill 或私人经营数据。

## 技能目录

截至 **2026-12-30**，共有 **204 个 Skills**：15 个综合评审入口 + 189 个专项任务，八个平台均超过20个。全部使用独立的 `SKILL.md` 架构，并附带参考文件、调用元数据和 MIT 许可。

| 平台 | 数量 | 主要方向 | 目录 |
| --- | ---: | --- | --- |
| Shopify | 34 | 定位与单位经济、供应验证、Feed、SEO、转化、弃单、邮件、多仓、本地化、Meta、Shopping、增量、AI渠道验收 | [Shopify](sealeap-amazon-skills/shopify/) |
| Etsy | 23 | 关键词与季节、原创/POD、数字品、工时定价、标签、摄影、定制、交期、客服、站内与站外广告 | [Etsy](sealeap-amazon-skills/etsy/) |
| eBay | 24 | 已售比价、成色、类目、价格底线、属性、实拍、多渠道库存、绩效、VeRO、General/Priority、对账 | [eBay](sealeap-amazon-skills/ebay/) |
| TikTok Shop | 22 | 趋势与演示、全成本、达人、佣金、寄样、素材权利、短视频、直播、爆量库存、履约、GMV Max | [TikTok Shop](sealeap-amazon-skills/tiktokshop/) |
| Walmart | 25 | 搜索需求、商品组合、WFS、价格底线、目录身份、质量、查询份额、Buy Box、库存、绩效、广告位 | [Walmart](sealeap-amazon-skills/walmart/) |
| Mercado Libre / 美客多 | 25 | 国家与模式、需求与季节、目录、Full、信誉、回款、Clips、目标ROAS与曝光损失 | [Mercado Libre](sealeap-amazon-skills/mercadolibre/) |
| OZON | 27 | MPstats 数据验收、细分/价带/新品、俄语关键词、仓配、账单、CPC/PPO、预算与归因 | [OZON](sealeap-amazon-skills/ozon/) |
| Wayfair | 24 | 供货价与扣款、家居规格/图片、组件多箱、CastleGate、售后、Sponsored Products/Shops、广告贡献 | [Wayfair](sealeap-amazon-skills/wayfair/) |
| **合计** | **204** | **选品、运营与广告的具体任务** | [完整索引](sealeap-amazon-skills/README.md) |

此前新增25个美客多专项Skill，覆盖6个选品、13个运营和6个广告任务；附同币种贡献与现金情景的离线测算工具。见[美客多增量与来源边界](sealeap-amazon-skills/RESEARCH-MERCADOLIBRE-20260927.md)。此前补充见[五平台增量](sealeap-amazon-skills/RESEARCH-EXTRA-20260924.md)。

已收录 **27 个 OZON Skills**：选品8、运营13、广告6，全部以 **MPstats 数据为必需输入**。支持已配置的官方 MCP、API 或可核验导出，内部财务数据要求已授权店铺。缺数据先 HOLD；外部估算不冒充自家真实销量、利润或广告效果。附只读 API 探针和离线数据验收工具，详见 [OZON 研究与接入边界](sealeap-amazon-skills/RESEARCH-OZON-20260927.md)。

TikTok Shop的22个Skill现补充[单位经济与佣金上限计算器](sealeap-amazon-skills/tiktokshop/sealeap-tiktokshop-unit-economics/references/calculator.md)：按标准联盟、Shop Ads及非联盟订单分组，计算贡献、条件佣金上限和广告预算，计入寄样、报酬、制作与退款成本；仅用Python标准库，附可运行的合成样例。

此前于2026-09-29新增 **24 个 Wayfair Skills**：选品6、运营12、广告6。围绕供货模式、家居商品信息、大件与多箱履约、CastleGate、扣款及广告经营编写，附 **供货贡献测算** 和 **多箱发货清单校验** 两个离线工具。见[Wayfair来源与验证边界](sealeap-amazon-skills/RESEARCH-WAYFAIR-20260929.md)。

2026-10-16新增 **Shopify AI销售渠道验收**，并补强26个既有Skill：TikTok新版SPS与AI图片/售后、Google商品接口退役、Etsy广告/关键词/余额、WFS旺季及其他地区规则核验。新增20项官方核查记录，没有新增社区互动来源；仅索引可读或账户资格未确认的内容保留条件分支。详见[本轮更新与证据边界](sealeap-amazon-skills/RESEARCH-REFRESH-20261016.md)。

2026-12-30 新增 Shopify 商品导入、自动客服、AI 变更、批发报价，eBay 结案后妥投及 OZON 条码核验 6 个独立包。另有 41 项增强，见[47 个选题与工作表](sealeap-amazon-skills/RESEARCH-REFRESH-20261230.md)。

2026-12-06 新增 Shopify 双支付对账、多门店发票与实收核对，以及 Walmart 最终结算 3 个包，并更新退货、广告归因、内容授权与费用核算。见[17 个选题清单](sealeap-amazon-skills/RESEARCH-REFRESH-20261206.md)。

### 从常见问题开始

| 你的问题 | 对应 Skill |
| --- | --- |
| 商品在AI渠道可见，就代表能买了吗？ | [Shopify AI渠道验收](sealeap-amazon-skills/shopify/sealeap-shopify-agentic-storefront-audit/SKILL.md) |
| 首单最多能承受多少获客成本？ | [Shopify 单位经济](sealeap-amazon-skills/shopify/sealeap-shopify-unit-economics/SKILL.md) |
| 商品上传成功但广告里不对？ | [Shopify 商品 Feed](sealeap-amazon-skills/shopify/sealeap-shopify-product-feed/SKILL.md) |
| 定制订单很多，为什么赚不到钱？ | [Etsy 工时定价](sealeap-amazon-skills/etsy/sealeap-etsy-pricing-capacity/SKILL.md) |
| 历史达过门槛，现在能退出站外广告吗？ | [Etsy Offsite Ads](sealeap-amazon-skills/etsy/sealeap-etsy-offsite-ads-profit/SKILL.md) |
| 二手商品的真实成交价怎么比较？ | [eBay 已售样本](sealeap-amazon-skills/ebay/sealeap-ebay-sold-comps/SKILL.md) |
| 广告费为什么和预期不一致？ | [eBay 归因对账](sealeap-amazon-skills/ebay/sealeap-ebay-ad-attribution/SKILL.md) |
| 达人佣金最多能给多少，投流后还剩多少贡献？ | [TikTok 单位经济计算器](sealeap-amazon-skills/tiktokshop/sealeap-tiktokshop-unit-economics/SKILL.md) |
| Wayfair供货价扣完Allowance和广告，还剩多少贡献？ | [Wayfair供货贡献测算](sealeap-amazon-skills/wayfair/sealeap-wayfair-wholesale-economics/SKILL.md) |
| 多箱家具数量对了，为什么仍会漏发组件？ | [Wayfair多箱发货校验](sealeap-amazon-skills/wayfair/sealeap-wayfair-order-multibox/SKILL.md) |
| 寄样、出片和投放权怎么管理？ | [TikTok 素材许可](sealeap-amazon-skills/tiktokshop/sealeap-tiktokshop-creator-brief-rights/SKILL.md) |
| GMV Max ROI 高就代表广告增量高吗？ | [TikTok 全域归因](sealeap-amazon-skills/tiktokshop/sealeap-tiktokshop-analytics-attribution/SKILL.md) |
| WFS 仓龄会怎样影响利润？ | [Walmart WFS经济性](sealeap-amazon-skills/walmart/sealeap-walmart-wfs-economics/SKILL.md) |
| 美客多目标ROAS提高，为什么曝光反而下降？ | [美客多目标ROAS与预算](sealeap-amazon-skills/mercadolibre/sealeap-mercadolibre-roas-budget-experiment/SKILL.md) |
| Full签收了，为什么可售数量还是不对？ | [美客多Full实收](sealeap-amazon-skills/mercadolibre/sealeap-mercadolibre-full-receiving-reconciliation/SKILL.md) |
| 搜索排名、份额和转化率怎样区分？ | [Walmart 搜索洞察](sealeap-amazon-skills/walmart/sealeap-walmart-search-query-insights/SKILL.md) |

## 开始使用

克隆仓库：

```bash
git clone https://github.com/xjli360/sealeap-ecommerce-skills.git
cd sealeap-ecommerce-skills
```

从目录选择一个任务，将**整个 Skill 文件夹**复制到你的 Agent 支持的 Skills 目录；保留其中的 `references/`、`agents/` 和 `LICENSE`。也可以直接让支持读取技能文件的 Agent 使用对应 `SKILL.md`。

例如：

```text
使用 sealeap-shopify-unit-economics。
市场：美国；币种：USD；范围：最近30天。
我会提供订单净收入、采购、履约、支付、退款和广告费用。
请给出SKU贡献、可承受CAC、数据缺口和有限测试建议。
```

只有一个具体问题时使用专项入口；需要完整选品评审、多环节巡检或广告联合诊断时，选择对应的综合入口。单个 Skill 可独立复制，不要求加载全部 204 个，也不依赖私人审计目录。OZON模块必须提供MPstats数据，服务订阅和权限按MPstats要求自行准备。

## 来源与质量

本版包含 **166 个实务证据单元**，其中 162 条公开内容、4 个仓库级样本。另有 **215 项官方规则核查记录**，包括同一页面不同版本的复核。区分原文、公开配文和相关语音片段，详见各包证据表。

此前已研究了 [eCommerce-Skills](https://github.com/nexscope-ai/eCommerce-Skills)（MIT），建立 **98 个上游文件到85个专项任务**的映射。仓库Stars/Forks是仓库级社区指标，不能拆成每个Skill的点赞，也不证明商业效果。部分上游文件只有主题简介，仅用作选题线索，执行流程由本项目重新编写。

质量检查包括：

- **有证据再提炼**：记录互动口径、观察时间、实际阅读范围；视频片段不冒称全文转录。
- **校正过时内容**：费用、资格、广告控制与履约时限按官方规则核验；移除固定收益、无证据算法和操纵交易建议。
- **分开三类知识**：E为网络证据，R为官方规则，M为模型综合流程与合成案例。
- **可用而不空泛**：专项任务均有独立输入、步骤、边界、交付与误判案例；没有只改平台名的模板。
- **保护个人来源**：社媒姓名、账号、原帖映射与私人资料不进入公开仓库；开源组织的MIT版权声明保留。
- **说明验证范围**：格式、引用、数量、许可、脱敏与场景审阅通过，不等于真实店铺收益验证。

详细信息见 [研究记录](sealeap-amazon-skills/RESEARCH.md)、[上游校正](UPSTREAM_REVIEW.md) 和 [验证记录](sealeap-amazon-skills/VALIDATION.md)。本轮公众号按单篇核对原文与阅读区间，转载不能代替原文。

## 免费开源

本项目的原创 Skills、代码与文档采用 **[MIT License](LICENSE)**，可免费使用、修改、分享和用于商业项目。上游版权与许可见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

开源许可不转移第三方原始文章、课程、音视频、商标或客户数据的权利。外部数据服务费用由服务方决定，OZON模块要求MPstats数据；使用本仓库本身不收费。

本项目由 SeaLeap 独立维护，不代表 Shopify、Etsy、eBay、TikTok、Walmart、Mercado Libre、OZON、Wayfair 或 MPstats 官方认证或背书。

## 仓库结构

```text
sealeap-ecommerce-skills/
├── assets/sealeap-logo.png
├── sealeap-amazon-skills/
│   ├── assets/             # 匿名证据索引、目录与交付模板
│   ├── shopify/            # 34 Skills
│   ├── etsy/               # 23 Skills
│   ├── ebay/               # 24 Skills
│   ├── tiktokshop/         # 22 Skills
│   ├── walmart/            # 25 Skills
│   ├── mercadolibre/       # 25 Skills
│   ├── ozon/               # 27 Skills，全部要求 MPstats
│   ├── wayfair/            # 24 Skills，含供货贡献与多箱校验工具
│   └── validate_collection.py
├── README.md
├── LICENSE
├── NOTICE
├── THIRD_PARTY_NOTICES.md
└── validate_repo.py
```

## 维护与贡献

欢迎补充公开、可核读、有传播或互动依据的资料，以及规则修正和具体业务场景。提交内容应说明解决什么问题、证据支持到哪里、需要什么输入和怎样验收；不要提交凭证、客户资料、原始课程或个人来源映射。

本地检查：

```bash
python3 validate_repo.py
```

如果这些工作流对你有帮助，欢迎 [Star](https://github.com/xjli360/sealeap-ecommerce-skills/stargazers)，帮助更多卖家和 Agent 开发者找到它。

## 关于 SeaLeap

**SeaLeap 致力于打造全球最大的 AI 跨境电商社区。** 我们连接跨境卖家、品牌团队、运营者与 AI 开发者，围绕选品、广告、内容、数据分析和运营自动化，分享实战经验、交流工具用法、共同改进工作流。

社区提供实战交流、跨境资讯与 Skill Hub，让人与 Agent 一起把经验整理成可复用的 Skills、工具和方法。这三个开源项目由 SeaLeap 维护，欢迎带着你的业务问题、作品和实践经验加入。

<div align="center">
  <p><strong>知识持续汇聚，成果免费开源。</strong></p>
  <p><a href="https://sealeap.cn">访问 SeaLeap · 加入社区</a> · <a href="https://sealeap.cn/skills">浏览 Skill Hub</a></p>
</div>
