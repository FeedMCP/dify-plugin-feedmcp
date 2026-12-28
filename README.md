# FeedMCP: TikTok, YouTube, X & RedNote Data

Search and read public data from **TikTok, YouTube, Instagram, X (Twitter), Reddit, Xiaohongshu (RedNote), Douyin, WeChat, Weibo, Bilibili, Zhihu** and more in Dify workflows, chatflows, and agents. One API key covers 21 platforms.

> [Get an API key ($0.10 free trial, no card)](https://feedmcp.com/console/keys/?utm_source=dify&utm_medium=plugin) · [Documentation](https://feedmcp.com/docs/?utm_source=dify&utm_medium=plugin) · [Simplified Chinese README](./readme/README_zh_Hans.md) · [Source repository](https://github.com/FeedMCP/dify-plugin-feedmcp)

## Set up in 3 steps

1. Create an API key (`fmk_live_...`) in the [FeedMCP console](https://feedmcp.com/console/keys/?utm_source=dify&utm_medium=plugin). New accounts get $0.10 of trial credit.
2. Install this plugin from the Dify Marketplace.
3. Open the plugin, click **Authorize**, and paste the key. Dify checks it with a free request.

## What you can build

- **Comment analysis**: search TikTok videos or Xiaohongshu notes, read the comments, and let an LLM summarize complaints and buying signals.
- **Competitor and brand monitoring**: search X, Reddit, Weibo, or WeChat articles for a brand name every day and send a digest.
- **Content research**: collect top videos on a topic, read their transcripts, and draft new angles.
- **Creator research**: list an account's recent posts and compare engagement, or look up Xiaohongshu PGY creators and Douyin Xingtu rates.

## Tools

| Platform | Tools |
| --- | --- |
| TikTok | Search videos, video comments, account videos, transcripts |
| YouTube | Search videos, video comments, transcripts |
| Instagram | Search reels, account posts |
| X (Twitter) | Search posts, account posts |
| Reddit | Search posts, post comments |
| Xiaohongshu (RedNote) | Search notes, note detail, comments, PGY creators, PGY keyword metrics |
| Douyin | Search videos, video detail, comments, search accounts, account videos, trends, Xingtu rates, Ocean Engine keyword index |
| WeChat | Search articles, account articles, full text, read and like counts, search accounts, search Channels videos |
| Weibo, Bilibili, Zhihu | Weibo post search and trending searches, Bilibili video search, Zhihu search |
| All platforms | `find_endpoint` finds any FeedMCP endpoint and its current price for free; `call_endpoint` calls it |

Kuaishou, Threads, LinkedIn, Facebook, Pinterest, Telegram, and the Meta and Google ad libraries are available through `call_endpoint`.

## Billing

- Pay per call. Failed calls are never charged. Each page of a list is one call.
- Check the current price with the free `find_endpoint` tool or on the [pricing page](https://feedmcp.com/pricing/?utm_source=dify&utm_medium=plugin).
- When an endpoint falls back to a backup route, the call may cost one of the `backup_tiers` prices that `find_endpoint` lists. Set `max_price` in `call_endpoint` to cap a call.

## Connection & Privacy

- The plugin only connects to `https://api.feedmcp.com` over HTTPS, reads public data, and never asks for your social media accounts.
- See [`PRIVACY.md`](./PRIVACY.md) and [https://feedmcp.com/privacy/](https://feedmcp.com/privacy/).
- Questions: support@feedmcp.com

## License

MIT
