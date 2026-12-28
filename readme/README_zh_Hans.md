# FeedMCP 小红书、抖音、公众号、TikTok 数据

在 Dify 工作流、对话流和 Agent 里，直接搜索和读取**小红书、抖音、微信公众号、视频号、微博、B站、知乎**，以及 **TikTok、YouTube、Instagram、X（推特）、Reddit** 等 21 个平台的公开数据。一个 Key 通用，不用登录平台账号，也不用 Cookie。

## 三步开始用

1. 在 [FeedMCP 控制台](https://feedmcp.com/zh/console/keys/?utm_source=dify&utm_medium=plugin)创建 API Key（以 `fmk_live_` 开头），注册送 $0.10 试用额度，不用绑卡。
2. 在 Dify 插件市场安装本插件。
3. 打开插件，点「API Key 授权配置」，粘贴 Key。Dify 会发一次免费请求来检查 Key。

## 可以用来做什么

- **评论分析**：搜小红书笔记或抖音视频，读取评论，让 AI 总结用户抱怨和购买意向。
- **竞品和舆情监控**：每天按品牌名搜微博、公众号文章，自动生成日报。
- **选题**：看热搜榜，搜同类爆款内容，提取视频字幕，再写新角度。
- **找达人**：查账号近期作品和互动，查蒲公英博主、抖音星图报价。

## 内置工具

| 平台 | 工具 |
| --- | --- |
| 小红书 | 搜索笔记、笔记详情、评论、蒲公英博主搜索、蒲公英关键词数据 |
| 抖音 | 搜索视频、视频详情、评论、搜索账号、账号作品、热榜、星图报价、巨量算数指数 |
| 微信 | 搜索公众号文章、历史文章、文章全文、阅读和点赞数、搜索公众号与视频号、搜索视频号视频 |
| 微博、B站、知乎 | 微博搜索、微博热搜榜、B站视频搜索、知乎搜索 |
| TikTok | 搜索视频、评论、账号作品、字幕 |
| YouTube | 搜索视频、评论、字幕 |
| Instagram、X、Reddit | 搜索内容、账号帖子、Reddit 评论 |
| 全部平台 | `find_endpoint` 免费查找接口和当前单价，`call_endpoint` 调用任意接口 |

快手、Threads、LinkedIn、Facebook、Pinterest、Telegram、Meta 和 Google 广告库可以用 `call_endpoint` 调用。

## 计费

- 按次计费，失败不收费。列表每一页算一次调用。
- 当前单价用免费的 `find_endpoint` 工具查，也可以看[价格页](https://feedmcp.com/zh/pricing/?utm_source=dify&utm_medium=plugin)。
- 接口切换到备用线路时，可能按 `find_endpoint` 结果里 `backup_tiers` 列出的价格收费；在 `call_endpoint` 里填 `max_price` 可以限制单次最高费用。

有问题请联系 support@feedmcp.com
