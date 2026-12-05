# dify-plugin-feedmcp

**Dify 官方规范工具插件：在 Dify Workflow 与 Agent 中用一把 FeedMCP Key 接入小红书（含蒲公英）、抖音（含星图与巨量算数）、微信公众号/视频号/搜一搜、微博、B站、知乎、快手以及 TikTok、YouTube、X、Instagram、Reddit 等 21 个平台 193 个公开数据接口。**

> [中文完整说明](./readme/README_zh_Hans.md) · [官网文档](https://feedmcp.com/zh/?utm_source=dify) · [获取 API Key（送 $0.10 试用额度）](https://feedmcp.com/console/keys/?utm_source=dify)

## Highlights

- **17 Ready-to-Use Tools**: Includes free `find_endpoint` catalog search, universal `call_endpoint` (all 193 endpoints), plus dedicated tools for Xiaohongshu (+ PGY), Douyin (+ Xingtu & Ocean Engine Index), WeChat Official Accounts, WeChat Channels, and YouTube Transcripts.
- **Zero Platform Logins or Cookies**: Read-only public data returned in one normalized JSON envelope.
- **Transparent Pay-Per-Call**: Starts at `$0.0003/call`; failed upstream calls are never charged. New accounts get `$0.10` free trial credit (no card).

## Package & Install

```bash
# Package as .difypkg using the Dify Plugin CLI
dify plugin package .
```

Then upload `feedmcp.difypkg` in Dify (**Plugins → Install from Local Package**) or install directly from GitHub (`FeedMCP/dify-plugin-feedmcp`), and enter your `fmk_live_...` key from [feedmcp.com/console/keys](https://feedmcp.com/console/keys/?utm_source=dify).

## Test

```bash
python3 scripts/generate_tools.py
uv run --with pyyaml --with httpx python -m unittest discover -s tests -v
```

## License

MIT
