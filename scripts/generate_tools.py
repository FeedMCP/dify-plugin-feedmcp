#!/usr/bin/env python3
"""Generate declarative Dify tool YAML + Python wrappers and provider/feedmcp.yaml."""

from __future__ import annotations

from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = ROOT / "tools"
PROVIDER_YAML = ROOT / "provider" / "feedmcp.yaml"

# Prices and endpoint counts change on the server, so no tool text states them.
# find_endpoint returns the live price instead.
BILLING_EN = "Billed per call; look up the current price with the free find_endpoint tool."
BILLING_ZH = "按次计费，当前单价可用免费的 find_endpoint 工具查询。"

ENDPOINT_TOOLS = [
    {
        "name": "xiaohongshu_notes_search",
        "endpoint": "xiaohongshu.notes.search",
        "en_label": "Xiaohongshu: Search Notes",
        "zh_label": "小红书：搜索笔记",
        "en_desc": "Search public Xiaohongshu (RedNote) notes by keyword with sort, type, and time filters.",
        "zh_desc": "按关键词搜索小红书公开笔记，支持排序、图文/视频与时间筛选。",
        "params": [
            ("keyword", "Search keyword", "搜索关键词", True),
            ("sort", "Order: general, latest or likes", "排序：general 综合、latest 最新、likes 最多点赞", False),
            ("type", "Note type: any, video or image", "笔记类型：any 不限、video 视频、image 图文", False),
            ("time", "Published within: any, day, week or half_year", "发布时间：any 不限、day 一天内、week 一周内、half_year 半年内", False),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "xiaohongshu_notes_get",
        "endpoint": "xiaohongshu.notes.get",
        "en_label": "Xiaohongshu: Get Note Detail",
        "zh_label": "小红书：笔记详情",
        "en_desc": "Fetch full text, tags, cover, author, likes, saves, comments, and shares for one Xiaohongshu note.",
        "zh_desc": "获取单篇小红书笔记正文、标签、作者与点赞/收藏/评论/分享数。",
        "params": [
            ("id", "Note ID", "笔记 ID", False),
            ("url", "Note link or share link", "笔记链接或分享链接", False),
        ],
    },
    {
        "name": "xiaohongshu_notes_comments_list",
        "endpoint": "xiaohongshu.notes.comments.list",
        "en_label": "Xiaohongshu: List Note Comments",
        "zh_label": "小红书：笔记评论列表",
        "en_desc": "List public top-level comments on a Xiaohongshu note with pagination.",
        "zh_desc": "拉取小红书笔记评论区公开评论，支持游标翻页。",
        "params": [
            ("id", "Note ID", "笔记 ID", False),
            ("url", "Note link or share link", "笔记链接或分享链接", False),
            ("sort", "Order: default, latest or likes", "排序：default 默认、latest 最新、likes 最多点赞", False),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "xiaohongshu_pgy_creators_search",
        "endpoint": "xiaohongshu.pgy.creators.search",
        "en_label": "Xiaohongshu PGY: Search Creators",
        "zh_label": "小红书蒲公英：搜索博主",
        "en_desc": "Find Xiaohongshu bloggers on PGY with followers, picture/video rates, and read/engagement medians.",
        "zh_desc": "在蒲公英按关键词或昵称检索小红书博主报价、粉丝与阅读互动中位数。",
        "params": [
            ("keyword", "Keyword", "关键词", True),
            ("by", "content (match their notes) or name", "content 按笔记内容找、name 按昵称找", False),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "xiaohongshu_pgy_keywords_metrics",
        "endpoint": "xiaohongshu.pgy.keywords.metrics",
        "en_label": "Xiaohongshu PGY: Keyword Metrics",
        "zh_label": "小红书蒲公英：关键词热度指标",
        "en_desc": "Retrieve PGY search volume, competition, and engagement metrics for a Xiaohongshu keyword.",
        "zh_desc": "获取小红书蒲公英关键词搜索量、竞争度与互动指标。",
        "params": [
            ("keyword", "Keyword", "关键词", True),
        ],
    },
    {
        "name": "douyin_videos_search",
        "endpoint": "douyin.videos.search",
        "en_label": "Douyin: Search Videos",
        "zh_label": "抖音：搜索视频",
        "en_desc": "Search public Douyin videos by keyword with sort and time filters.",
        "zh_desc": "按关键词搜索抖音公开视频，支持排序与发布时间筛选。",
        "params": [
            ("keyword", "Search keyword", "搜索关键词", True),
            ("sort", "Order: general, likes or latest", "排序：general 综合、likes 最多点赞、latest 最新", False),
            ("time", "Published within: any, day, week or half_year", "发布时间：any 不限、day 一天内、week 一周内、half_year 半年内", False),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "douyin_videos_comments_list",
        "endpoint": "douyin.videos.comments.list",
        "en_label": "Douyin: List Video Comments",
        "zh_label": "抖音：视频评论列表",
        "en_desc": "Fetch public comments on a Douyin video.",
        "zh_desc": "拉取抖音视频公开评论。",
        "params": [
            ("id", "Video ID", "作品 ID", True),
            ("limit", "Items per page, default 20, at most 50", "每页条数，默认 20，最多 50", False),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "douyin_trends_list",
        "endpoint": "douyin.trends.list",
        "en_label": "Douyin: Trending List",
        "zh_label": "抖音：实时热榜",
        "en_desc": "Fetch current Douyin hot search trending topics.",
        "zh_desc": "获取抖音实时热搜榜单。",
        "params": [
        ],
    },
    {
        "name": "douyin_xingtu_creators_rates_get",
        "endpoint": "douyin.xingtu.creators.rates.get",
        "en_label": "Douyin Xingtu: Creator Rates",
        "zh_label": "抖音星图：达人报价",
        "en_desc": "Fetch Douyin Xingtu creator commercial pricing tiers by creator ID.",
        "zh_desc": "查询抖音星图达人不同视频时长档位的商单报价。",
        "params": [
            ("id", "Xingtu creator ID (from douyin.xingtu.creators.lookup or the creator search)", "星图达人 ID（用 douyin.xingtu.creators.lookup 从抖音账号换，或者从达人搜索里拿）", True),
        ],
    },
    {
        "name": "douyin_index_keywords_history",
        "endpoint": "douyin.index.keywords.history",
        "en_label": "Douyin Ocean Engine: Keyword Trend History",
        "zh_label": "巨量算数：关键词趋势指数",
        "en_desc": "Query daily Ocean Engine (Douyin) keyword search & content index history.",
        "zh_desc": "查询巨量算数关键词历史热度指数趋势。",
        "params": [
            ("keywords", "Up to five keywords, separated by commas", "关键词，最多 5 个，用逗号隔开", True),
            ("start_date", "Start date, YYYYMMDD or YYYY-MM-DD; defaults to the last 30 days", "开始日期，YYYYMMDD 或 YYYY-MM-DD；不传就是最近 30 天", False),
            ("end_date", "End date, default yesterday", "结束日期，默认昨天", False),
            ("region", "Only these provinces, comma separated; nationwide by default", "只看这些省份，逗号隔开，例如 北京,上海；不传是全国", False),
        ],
    },
    {
        "name": "douyin_users_search",
        "endpoint": "douyin.users.search",
        "en_label": "Douyin: Search Accounts",
        "zh_label": "抖音：搜索账号",
        "en_desc": "Find Douyin accounts by keyword, with sec_user_id, followers, likes, and video count.",
        "zh_desc": "按关键词查找抖音账号，返回 sec_user_id、粉丝、获赞和作品数。",
        "params": [
            ("keyword", "Search keyword", "搜索关键词", True),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "douyin_users_videos_list",
        "endpoint": "douyin.users.videos.list",
        "en_label": "Douyin: List Account Videos",
        "zh_label": "抖音：账号作品列表",
        "en_desc": "List the public videos of a Douyin account, newest first.",
        "zh_desc": "获取抖音账号发布的作品，从新到旧。",
        "params": [
            ("id", "The sec_user_id", "账号的 sec_user_id", True),
            ("limit", "Items per page, default 20, at most 30", "每页条数，默认 20，最多 30", False),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "douyin_videos_get",
        "endpoint": "douyin.videos.get",
        "en_label": "Douyin: Get Video Detail",
        "zh_label": "抖音：视频详情",
        "en_desc": "Fetch caption, hashtags, author, and play, like, comment, share, and save counts for one Douyin video.",
        "zh_desc": "获取单条抖音视频的文案、话题、作者，以及播放、点赞、评论、分享、收藏数。",
        "params": [
            ("id", "Video ID (the number after /video/)", "作品 ID（视频链接 /video/ 后面的数字）", True),
        ],
    },
    {
        "name": "wechat_mp_accounts_articles_list",
        "endpoint": "wechat_mp.accounts.articles.list",
        "en_label": "WeChat MP: List Account Articles",
        "zh_label": "微信公众号：历史文章列表",
        "en_desc": "List historical published articles of a WeChat Official Account.",
        "zh_desc": "获取微信公众号历史群发文章列表。",
        "params": [
            ("id", "The gh_… ID or the WeChat ID", "公众号原始 ID（gh_ 开头）或微信号", True),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "wechat_mp_articles_get",
        "endpoint": "wechat_mp.articles.get",
        "en_label": "WeChat MP: Get Article Full Text",
        "zh_label": "微信公众号：文章正文提取",
        "en_desc": "Extract full article text, author, publish time, and images from a mp.weixin.qq.com URL.",
        "zh_desc": "根据 mp.weixin.qq.com 链接提取公众号文章正文、作者与发布时间。",
        "params": [
            ("url", "Article link (mp.weixin.qq.com/s/…)", "文章链接（mp.weixin.qq.com/s/…）", True),
        ],
    },
    {
        "name": "wechat_mp_articles_stats",
        "endpoint": "wechat_mp.articles.stats",
        "en_label": "WeChat MP: Article Read & Like Stats",
        "zh_label": "微信公众号：阅读点赞在看数据",
        "en_desc": "Fetch read count, likes, wows, shares, and comment counts for a WeChat article.",
        "zh_desc": "查询微信公众号文章阅读数、点赞、在看、分享与评论数。",
        "params": [
            ("url", "Article link", "文章链接", True),
        ],
    },
    {
        "name": "wechat_channels_videos_search",
        "endpoint": "wechat_channels.videos.search",
        "en_label": "WeChat Channels: Search Videos",
        "zh_label": "微信视频号：搜索视频",
        "en_desc": "Search public WeChat Channels short videos by keyword.",
        "zh_desc": "按关键词搜索微信视频号公开视频。",
        "params": [
            ("keyword", "Search keyword", "搜索关键词", True),
            ("sort", "relevance, latest or hot", "relevance 相关、latest 最新、hot 最热", False),
            ("time", "Published within: any, day, week or half_year", "发布时间：any 不限、day 一天内、week 一周内、half_year 半年内", False),
            ("duration", "Length: all, short (under 5 min), medium (5–10 min) or long (20 min+)", "时长：all 不限、short 5 分钟内、medium 5–10 分钟、long 20 分钟以上", False),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "wechat_mp_articles_search",
        "endpoint": "wechat_mp.articles.search",
        "en_label": "WeChat MP: Search Articles",
        "zh_label": "微信公众号：搜索文章",
        "en_desc": "Search WeChat Official Account articles by keyword, sorted by relevance, latest, or hottest.",
        "zh_desc": "按关键词搜索公众号文章，可按相关、最新、最热排序，限定发布时间。",
        "params": [
            ("keyword", "Search keyword", "搜索关键词", True),
            ("sort", "relevance, latest or hot", "relevance 相关、latest 最新、hot 最热", False),
            ("time", "Published within: any, day, week or half_year", "发布时间：any 不限、day 一天内、week 一周内、half_year 半年内", False),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "wechat_accounts_search",
        "endpoint": "wechat.accounts.search",
        "en_label": "WeChat: Search Accounts",
        "zh_label": "微信：搜索公众号与视频号",
        "en_desc": "Find WeChat Official Accounts, Channels accounts, and mini programs by keyword.",
        "zh_desc": "按关键词查找公众号、服务号、视频号和小程序。",
        "params": [
            ("keyword", "Search keyword", "搜索关键词", True),
            ("type", "all, official (Official and service accounts), channels or miniprogram", "all 全部、official 公众号和服务号、channels 视频号、miniprogram 小程序", False),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "weibo_posts_search",
        "endpoint": "weibo.posts.search",
        "en_label": "Weibo: Search Posts",
        "zh_label": "微博：搜索微博",
        "en_desc": "Search the latest public Weibo posts by keyword.",
        "zh_desc": "按关键词搜索最新微博。",
        "params": [
            ("keyword", "Search keyword", "搜索关键词", True),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "weibo_trends_list",
        "endpoint": "weibo.trends.list",
        "en_label": "Weibo: Trending Searches",
        "zh_label": "微博：热搜榜",
        "en_desc": "Get the current Weibo trending searches with rank, heat, and label, overall or by category.",
        "zh_desc": "获取微博实时热搜榜，带排名、热度和标签，可按分类查看。",
        "params": [
            ("category", "Category: realtime, social, entertainment, tech, life, sports or games", "分类：realtime 实时热搜、social 社会、entertainment 文娱、tech 科技、life 生活、sports 体育、games 游戏", False),
        ],
    },
    {
        "name": "bilibili_videos_search",
        "endpoint": "bilibili.videos.search",
        "en_label": "Bilibili: Search Videos",
        "zh_label": "B站：搜索视频",
        "en_desc": "Search public Bilibili videos by keyword, by relevance, plays, or newest.",
        "zh_desc": "按关键词搜索 B站视频，可按综合、播放量、最新排序。",
        "params": [
            ("keyword", "Search keyword", "搜索关键词", True),
            ("sort", "Order: general, plays or latest", "排序：general 综合、plays 最多播放、latest 最新", False),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "zhihu_posts_search",
        "endpoint": "zhihu.posts.search",
        "en_label": "Zhihu: Search Answers & Articles",
        "zh_label": "知乎：搜索回答与文章",
        "en_desc": "Search public Zhihu answers and articles by keyword, with upvotes and comment counts.",
        "zh_desc": "按关键词搜索知乎回答和文章，带赞同数和评论数。",
        "params": [
            ("keyword", "Search keyword", "搜索关键词", True),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "tiktok_videos_search",
        "endpoint": "tiktok.videos.search",
        "en_label": "TikTok: Search Videos",
        "zh_label": "TikTok：搜索视频",
        "en_desc": "Search public TikTok videos by keyword, by relevance or most liked, within a time range and region.",
        "zh_desc": "按关键词搜索 TikTok 视频，可按相关度或点赞排序，限定时间和地区。",
        "params": [
            ("keyword", "Search keyword", "搜索关键词", True),
            ("sort", "Order: relevance or likes", "排序：relevance 相关度、likes 最多点赞", False),
            ("time", "Published within: any, day, week, month, quarter or half_year", "发布时间：any 不限、day 一天内、week 一周内、month 一个月内、quarter 三个月内、half_year 半年内", False),
            ("region", "Region as a two-letter country code, such as US, GB or JP", "地区，两位国家代码，例如 US、GB、JP", False),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "tiktok_videos_comments_list",
        "endpoint": "tiktok.videos.comments.list",
        "en_label": "TikTok: List Video Comments",
        "zh_label": "TikTok：视频评论列表",
        "en_desc": "List public comments on a TikTok video: text, time, commenter, likes, and reply count.",
        "zh_desc": "拉取 TikTok 视频评论：内容、时间、评论者、点赞数和回复数。",
        "params": [
            ("id", "Video ID", "视频 ID", True),
            ("limit", "Items per page, default 20, at most 50", "每页条数，默认 20，最多 50", False),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "tiktok_users_videos_list",
        "endpoint": "tiktok.users.videos.list",
        "en_label": "TikTok: List Account Videos",
        "zh_label": "TikTok：账号作品列表",
        "en_desc": "List the public videos of a TikTok account, newest first.",
        "zh_desc": "获取 TikTok 账号发布的视频，从新到旧。",
        "params": [
            ("id", "Username (without the @)", "用户名（不带 @）", True),
            ("limit", "Items per page, default 20, at most 30", "每页条数，默认 20，最多 30", False),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "tiktok_videos_transcript_get",
        "endpoint": "tiktok.videos.transcript.get",
        "en_label": "TikTok: Get Video Transcript",
        "zh_label": "TikTok：提取视频字幕",
        "en_desc": "Get what is said in a TikTok video as full text and timed segments.",
        "zh_desc": "提取 TikTok 视频的口播全文和带时间的分段。",
        "params": [
            ("url", "Video link with the author handle (tiktok.com/@user/video/number; the url in video results)", "视频链接（要带作者用户名，例如 tiktok.com/@用户名/video/数字；视频详情和搜索结果里的 url 就是）", True),
            ("language", "Caption language, a two-letter code such as en, zh or ja; the default track if left out", "要哪种语言的字幕，两位语言代码，例如 en、zh、ja；不传就用视频的默认字幕", False),
        ],
    },
    {
        "name": "youtube_videos_transcript_get",
        "endpoint": "youtube.videos.transcript.get",
        "en_label": "YouTube: Get Video Transcript",
        "zh_label": "YouTube：提取视频字幕",
        "en_desc": "Extract timestamped transcript text from a public YouTube video.",
        "zh_desc": "提取公开 YouTube 视频带时间戳字幕文本。",
        "params": [
            ("id", "Video ID (the 11 characters after v=)", "视频 ID（链接 v= 后面的 11 位）", False),
            ("url", "Video or post link", "视频或帖子链接", False),
            ("language", "Caption language, a two-letter code such as en, zh or ja; the default track if left out", "要哪种语言的字幕，两位语言代码，例如 en、zh、ja；不传就用视频的默认字幕", False),
        ],
    },
    {
        "name": "youtube_videos_search",
        "endpoint": "youtube.videos.search",
        "en_label": "YouTube: Search Videos",
        "zh_label": "YouTube：搜索视频",
        "en_desc": "Search public YouTube videos by keyword, upload time, language, and country.",
        "zh_desc": "按关键词搜索 YouTube 视频，可限定上传时间、语言和国家。",
        "params": [
            ("keyword", "Search keyword", "搜索关键词", True),
            ("time", "Uploaded within: hour, today, week, month or year", "上传时间：hour 一小时内、today 今天、week 本周、month 本月、year 今年", False),
            ("country", "Country as a two-letter code, such as US or GB", "国家，两位代码，例如 US、GB", False),
            ("language", "Language code, such as en or ja", "语言代码，例如 en、ja", False),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "youtube_videos_comments_list",
        "endpoint": "youtube.videos.comments.list",
        "en_label": "YouTube: List Video Comments",
        "zh_label": "YouTube：视频评论列表",
        "en_desc": "List public comments on a YouTube video, top or newest first.",
        "zh_desc": "拉取 YouTube 视频评论，可按热门或最新排序。",
        "params": [
            ("id", "Video ID", "视频 ID", True),
            ("sort", "Order: top or newest", "排序：top 热门、newest 最新", False),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "instagram_reels_search",
        "endpoint": "instagram.reels.search",
        "en_label": "Instagram: Search Reels",
        "zh_label": "Instagram：搜索 Reels",
        "en_desc": "Search public Instagram reels by keyword, with plays, likes, comments, and shares.",
        "zh_desc": "按关键词搜索 Instagram Reels，带播放、点赞、评论和分享数。",
        "params": [
            ("keyword", "Search keyword", "搜索关键词", True),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "instagram_users_posts_list",
        "endpoint": "instagram.users.posts.list",
        "en_label": "Instagram: List Account Posts",
        "zh_label": "Instagram：账号帖子列表",
        "en_desc": "List the public posts and reels of an Instagram account, newest first.",
        "zh_desc": "获取 Instagram 账号发布的帖子和 Reels，从新到旧。",
        "params": [
            ("id", "Username (without the @), or the numeric user ID", "用户名（不带 @），也可以传数字用户 ID", True),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "x_posts_search",
        "endpoint": "x.posts.search",
        "en_label": "X (Twitter): Search Posts",
        "zh_label": "X（推特）：搜索帖子",
        "en_desc": "Search public X (Twitter) posts by keyword, top or latest, with engagement counts.",
        "zh_desc": "按关键词搜索 X（推特）帖子，可看热门或最新，带互动数。",
        "params": [
            ("keyword", "Search query; X advanced search works, such as from:NASA or \"exact phrase\"", "搜索词，支持 X 的高级搜索写法，例如 from:NASA、\"exact phrase\"", True),
            ("sort", "Order: top or latest", "排序：top 热门、latest 最新", False),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "x_users_posts_list",
        "endpoint": "x.users.posts.list",
        "en_label": "X (Twitter): List Account Posts",
        "zh_label": "X（推特）：账号帖子列表",
        "en_desc": "List the public posts of an X (Twitter) account, newest first.",
        "zh_desc": "获取 X（推特）账号发布的帖子，从新到旧。",
        "params": [
            ("id", "Username (without the @)", "用户名（不带 @）", True),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "reddit_posts_search",
        "endpoint": "reddit.posts.search",
        "en_label": "Reddit: Search Posts",
        "zh_label": "Reddit：搜索帖子",
        "en_desc": "Search public posts across Reddit by keyword, with score, comment count, and subreddit.",
        "zh_desc": "全站搜索 Reddit 帖子，带得分、评论数和所在版块。",
        "params": [
            ("keyword", "Search keyword", "搜索关键词", True),
            ("sort", "Sort: relevance, hot, top, new or comments", "排序：relevance 相关、hot 热门、top 得分最高、new 最新、comments 评论最多", False),
            ("time", "Posted within: all, year, month, week, day or hour", "发布时间范围：all 不限、year、month、week、day、hour", False),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "reddit_posts_comments_list",
        "endpoint": "reddit.posts.comments.list",
        "en_label": "Reddit: List Post Comments",
        "zh_label": "Reddit：帖子评论列表",
        "en_desc": "List top-level comments under a Reddit post: text, time, author, and score.",
        "zh_desc": "拉取 Reddit 帖子的一级评论：内容、时间、作者和得分。",
        "params": [
            ("url", "Post link", "帖子链接", False),
            ("id", "Post ID", "帖子 ID", False),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
]


def class_name(snake: str) -> str:
    return "".join(part.capitalize() for part in snake.split("_")) + "Tool"


def render_yaml(spec: dict) -> str:
    lines = [
        "identity:",
        f"  name: {spec['name']}",
        "  author: feedmcp",
        "  label:",
        f"    en_US: {json.dumps(spec['en_label'], ensure_ascii=False)}",
        f"    zh_Hans: {json.dumps(spec['zh_label'], ensure_ascii=False)}",
        "description:",
        "  human:",
        f"    en_US: {json.dumps(spec['en_desc'] + ' ' + BILLING_EN, ensure_ascii=False)}",
        f"    zh_Hans: {json.dumps(spec['zh_desc'] + BILLING_ZH, ensure_ascii=False)}",
        f"  llm: {json.dumps(spec['en_desc'] + ' ' + BILLING_EN, ensure_ascii=False)}",
        "parameters:",
    ]
    if not spec["params"]:
        lines.append("  []")
    else:
        for pname, en_l, zh_l, req in spec["params"]:
            lines += [
                f"  - name: {pname}",
                "    type: string",
                f"    required: {'true' if req else 'false'}",
                "    form: llm",
                "    label:",
                f"      en_US: {json.dumps(en_l, ensure_ascii=False)}",
                f"      zh_Hans: {json.dumps(zh_l, ensure_ascii=False)}",
                "    human_description:",
                f"      en_US: {json.dumps(en_l, ensure_ascii=False)}",
                f"      zh_Hans: {json.dumps(zh_l, ensure_ascii=False)}",
                f"    llm_description: {json.dumps(en_l, ensure_ascii=False)}",
            ]
    lines += [
        "extra:",
        "  python:",
        f"    source: tools/{spec['name']}.py",
        "",
    ]
    return "\n".join(lines)


def render_py(spec: dict) -> str:
    keys = ", ".join(repr(p[0]) for p in spec["params"])
    if len(spec["params"]) == 1:
        keys += ","
    return (
        "# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.\n"
        "from tools import base\n\n\n"
        f"class {class_name(spec['name'])}(base.FeedMCPTool):\n"
        f"    endpoint_id = {spec['endpoint']!r}\n"
        f"    param_keys = ({keys})\n"
    )


def main() -> None:
    tool_yaml_paths = ["tools/find_endpoint.yaml", "tools/call_endpoint.yaml"]

    # Special tool 1: find_endpoint (free catalog search)
    (TOOLS_DIR / "find_endpoint.yaml").write_text(
        """identity:
  name: find_endpoint
  author: feedmcp
  label:
    en_US: Find FeedMCP Endpoints (Free)
    zh_Hans: 搜索 FeedMCP 接口与单价（免费）
description:
  human:
    en_US: Search all FeedMCP endpoints across 21 platforms and check current per-call USD prices. Always free.
    zh_Hans: 按关键词搜索 FeedMCP 21 个平台的全部接口与当前单价，完全免费。
  llm: "Search all FeedMCP endpoints across 21 platforms (Xiaohongshu, Douyin, WeChat, Weibo, Bilibili, Zhihu, Kuaishou, TikTok, YouTube, X, Instagram, Reddit, LinkedIn, Meta/Google Ads) and get parameter names and current USD prices. Free."
parameters:
  - name: query
    type: string
    required: true
    form: llm
    label:
      en_US: Search query
      zh_Hans: 搜索词
    human_description:
      en_US: Platform or data type to look up (e.g. xiaohongshu comments, wechat articles).
      zh_Hans: 要查找的平台或数据类型（例如：小红书评论、公众号文章、抖音星图）。
    llm_description: Natural-language query to match FeedMCP endpoints.
extra:
  python:
    source: tools/find_endpoint.py
""",
        encoding="utf-8",
    )
    (TOOLS_DIR / "find_endpoint.py").write_text(
        """import json
from collections.abc import Generator
from typing import Any

from dify_plugin.entities.tool import ToolInvokeMessage

from tools import base
from tools.client import FeedMCPError


class FindEndpointTool(base.FeedMCPTool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        query = str(tool_parameters.get("query", "")).strip()
        if not query:
            yield self.create_text_message("query is required.")
            return
        try:
            res = self.client().find(query)
        except FeedMCPError as exc:
            yield self.create_text_message(f"FeedMCP error: {exc}")
            return
        yield self.create_json_message(res)
        yield self.create_text_message(json.dumps(res, ensure_ascii=False))
""",
        encoding="utf-8",
    )

    # Special tool 2: call_endpoint (universal endpoint caller)
    (TOOLS_DIR / "call_endpoint.yaml").write_text(
        """identity:
  name: call_endpoint
  author: feedmcp
  label:
    en_US: Call Any FeedMCP Endpoint
    zh_Hans: 调用任意 FeedMCP 接口
description:
  human:
    en_US: Call any FeedMCP endpoint by ID with JSON parameters. Pay per call; failed calls are free. Look up current prices with the free find_endpoint tool.
    zh_Hans: 通过接口编号与 JSON 参数调用任意 FeedMCP 接口。按次计费，失败不收费，当前单价可用免费的 find_endpoint 工具查询。
  llm: "Call any FeedMCP endpoint by its dotted ID (e.g. bilibili.videos.search, weibo.trends.list, meta.ads.search) with a JSON object of query parameters. Discover endpoint IDs and prices first using find_endpoint."
parameters:
  - name: endpoint
    type: string
    required: true
    form: llm
    label:
      en_US: Endpoint ID
      zh_Hans: 接口编号
    human_description:
      en_US: Dotted FeedMCP endpoint ID (e.g. xiaohongshu.notes.search).
      zh_Hans: FeedMCP 接口编号（例如 xiaohongshu.notes.search）。
    llm_description: Dotted FeedMCP endpoint ID.
  - name: params_json
    type: string
    required: false
    form: llm
    label:
      en_US: Parameters (JSON)
      zh_Hans: 参数（JSON 字符串）
    human_description:
      en_US: JSON object of query parameters (e.g. {"keyword":"camping"}).
      zh_Hans: 查询参数 JSON 对象（例如 {"keyword":"露营"}）。
    llm_description: JSON object of query parameters for the endpoint.
  - name: max_price
    type: string
    required: false
    form: llm
    label:
      en_US: Max Price (USD)
      zh_Hans: 最高单价限制（USD）
    human_description:
      en_US: Optional X-Max-Price safety cap (USD).
      zh_Hans: 可选单次最高费用保护（美元）。
    llm_description: Optional USD price cap sent as X-Max-Price.
extra:
  python:
    source: tools/call_endpoint.py
""",
        encoding="utf-8",
    )
    (TOOLS_DIR / "call_endpoint.py").write_text(
        """import json
from collections.abc import Generator
from typing import Any

from dify_plugin.entities.tool import ToolInvokeMessage

from tools import base
from tools.client import FeedMCPError


class CallEndpointTool(base.FeedMCPTool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        endpoint = str(tool_parameters.get("endpoint", "")).strip()
        raw_params = tool_parameters.get("params_json") or "{}"
        max_price = tool_parameters.get("max_price")
        if not endpoint:
            yield self.create_text_message("endpoint is required.")
            return
        try:
            params = json.loads(raw_params) if isinstance(raw_params, str) else dict(raw_params)
            if not isinstance(params, dict):
                raise ValueError("params_json must decode to a JSON object")
        except Exception as exc:
            yield self.create_text_message(f"Invalid params_json: {exc}. Nothing was charged.")
            return
        try:
            res = self.client().call(
                endpoint,
                params,
                max_price=str(max_price) if max_price not in (None, "") else None,
            )
        except FeedMCPError as exc:
            yield self.create_text_message(f"FeedMCP error ({exc.code or exc.status_code}): {exc}")
            return
        yield self.create_json_message(res)
        yield self.create_text_message(json.dumps(res, ensure_ascii=False))
""",
        encoding="utf-8",
    )

    for spec in ENDPOINT_TOOLS:
        (TOOLS_DIR / f"{spec['name']}.yaml").write_text(render_yaml(spec), encoding="utf-8")
        (TOOLS_DIR / f"{spec['name']}.py").write_text(render_py(spec), encoding="utf-8")
        tool_yaml_paths.append(f"tools/{spec['name']}.yaml")

    # List a platform tool first, then find_endpoint and call_endpoint.
    tool_yaml_paths.insert(0, tool_yaml_paths.pop(2))
    tools_block = "\n".join(f"  - {p}" for p in tool_yaml_paths)
    PROVIDER_YAML.write_text(
        f"""identity:
  author: feedmcp
  name: feedmcp
  label:
    en_US: "FeedMCP: RedNote, Douyin, WeChat & TikTok"
    zh_Hans: "FeedMCP 小红书、抖音、公众号、TikTok 数据"
  description:
    en_US: TikTok, YouTube, Instagram, X, Reddit, Douyin, Xiaohongshu, WeChat, Weibo, Bilibili, Zhihu, and more. Search posts and videos, then read comments, transcripts, and trends. Pay per call; failed calls are free.
    zh_Hans: 抖音、小红书、公众号、视频号、微博、B站、知乎、快手，以及 TikTok、YouTube、Instagram、X、Reddit 等 21 个平台的公开数据。按次计费，失败不收费。
  icon: icon.png
  tags:
    - social
    - search
    - business
credentials_for_provider:
  api_key:
    type: secret-input
    required: true
    label:
      en_US: FeedMCP API Key
      zh_Hans: FeedMCP API Key
    placeholder:
      en_US: Paste your key starting with fmk_live_
      zh_Hans: 粘贴以 fmk_live_ 开头的 API Key
    help:
      en_US: Create an API key in the FeedMCP console ($0.10 free trial, no card required).
      zh_Hans: 在 FeedMCP 控制台创建 Key（邮箱注册即送 $0.10 试用金，无需绑卡）。
    url: https://feedmcp.com/console/keys/?utm_source=dify&utm_medium=plugin
tools:
{tools_block}
extra:
  python:
    source: provider/feedmcp.py
""",
        encoding="utf-8",
    )
    print(f"Generated {len(tool_yaml_paths)} Dify tools and provider/feedmcp.yaml")


if __name__ == "__main__":
    main()
