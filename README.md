# FeedMCP Dify Plugin

Official Dify 1.0+ tool plugin for **FeedMCP** — query read-only public social media, creator marketing, ad library, and search trend data across **21 global and Chinese platforms** with a single API key.

> [Simplified Chinese README](./readme/README_zh_Hans.md) · [Documentation](https://feedmcp.com/docs/?utm_source=dify) · [Get an API Key ($0.10 free trial)](https://feedmcp.com/console/keys/?utm_source=dify) · [Source Repository](https://github.com/FeedMCP/dify-plugin-feedmcp)

## Features

- **17 Ready-to-Use Tools**:
  - **Free discovery**: `find_endpoint` searches all FeedMCP endpoints and their current per-call USD prices by natural-language query.
  - **Universal caller**: `call_endpoint` invokes any FeedMCP endpoint by dotted ID with JSON parameters and optional `max_price` guardrails.
  - **Dedicated platform tools**: Xiaohongshu (RedNote) notes/comments/PGY creators & keyword metrics, Douyin videos/comments/trends/Xingtu rates/Ocean Engine Index, WeChat Official Accounts articles/full text/read & like stats, WeChat Channels search, and YouTube transcripts.
- **No Platform Account Logins or Cookies**: Read-only public data returned in a uniform JSON envelope (`data`, `page.next_cursor`, `meta.billing`, `request_id`).
- **Pay Per Call**: Failed calls are never charged. Look up current prices with the free `find_endpoint` tool or on the [pricing page](https://feedmcp.com/pricing/?utm_source=dify). When an endpoint falls back to a backup route, the call may cost one of the `backup_tiers` prices that `find_endpoint` lists; set `max_price` in `call_endpoint` to cap a call. New accounts include `$0.10` free trial credit (no card required).

## Setup & Credentials

1. Create a FeedMCP API key (`fmk_live_...`) at [feedmcp.com/console/keys](https://feedmcp.com/console/keys/?utm_source=dify).
2. Install the plugin in Dify from the Dify Marketplace or by uploading the latest `.difypkg` from [GitHub Releases](https://github.com/FeedMCP/dify-plugin-feedmcp/releases).
3. Enter your FeedMCP API key in the plugin provider configuration. Dify validates credentials against the free `GET https://api.feedmcp.com/v1/me` endpoint.

## Connection & Privacy

- All API calls connect over HTTPS exclusively to `https://api.feedmcp.com`.
- See [`PRIVACY.md`](./PRIVACY.md) and [https://feedmcp.com/privacy/](https://feedmcp.com/privacy/).

## License

MIT
