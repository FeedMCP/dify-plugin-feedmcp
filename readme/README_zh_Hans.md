# FeedMCP Dify 插件

在 Dify 工作流和 Agent 应用中直接查询 21 个中文与海外主流社交平台的公开数据（193 个接口），免 Cookie、免平台账号登录、按次计费（$0.0003 起，失败不扣费）。

## 内置 17 个工具

- **免费发现**：`find_endpoint`（自然语言检索全部 193 个接口与单价）
- **通用调用**：`call_endpoint`（调用任意 193 个 FeedMCP 接口，支持 `max_price` 保护）
- **小红书 + 蒲公英**：笔记搜索、笔记详情、评论列表、蒲公英博主搜索、关键词热度指标
- **抖音 + 星图 + 巨量算数**：视频搜索、视频评论、实时热榜、星图达人报价、巨量算数词频趋势
- **微信公众号 / 视频号**：公众号历史文章列表、正文提取、阅读点赞在看数据、视频号搜索
- **海外内容**：YouTube 字幕提取（其余 TikTok / X / Instagram / Reddit / Meta 广告库均可通过 `call_endpoint` 一键调用）

获取 API Key（邮箱注册即送 $0.10 免费试用额度）：https://feedmcp.com/console/keys/?utm_source=dify
