# FeedMCP Dify 插件

在 Dify 工作流和 Agent 应用中直接查询 21 个中文与海外主流社交平台的公开数据，免 Cookie、免平台账号登录、按次计费，失败不扣费。当前单价可用免费的 `find_endpoint` 工具查询，也可以看[价格页](https://feedmcp.com/zh/pricing/?utm_source=dify)。

接口切换到备用线路时，可能按 `find_endpoint` 结果里 `backup_tiers` 列出的价格收费；在 `call_endpoint` 里填 `max_price` 可以限制单次最高费用。

## 内置 17 个工具

- **免费发现**：`find_endpoint`（自然语言检索全部接口与当前单价）
- **通用调用**：`call_endpoint`（调用任意 FeedMCP 接口，支持 `max_price` 保护）
- **小红书 + 蒲公英**：笔记搜索、笔记详情、评论列表、蒲公英博主搜索、关键词热度指标
- **抖音 + 星图 + 巨量算数**：视频搜索、视频评论、实时热榜、星图达人报价、巨量算数词频趋势
- **微信公众号 / 视频号**：公众号历史文章列表、正文提取、阅读点赞在看数据、视频号搜索
- **海外内容**：YouTube 字幕提取（其余 TikTok / X / Instagram / Reddit / Meta 广告库均可通过 `call_endpoint` 一键调用）

获取 API Key（邮箱注册即送 $0.10 免费试用额度）：https://feedmcp.com/console/keys/?utm_source=dify
