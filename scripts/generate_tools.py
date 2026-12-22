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
            ("keyword", "Keyword", "关键词", True),
            ("sort", "Sort (general/latest/likes)", "排序（general/latest/likes）", False),
            ("type", "Type (any/video/image)", "类型（any/video/image）", False),
            ("time", "Time (any/day/week/half_year)", "时间范围", False),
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
            ("url", "Note URL", "笔记链接", False),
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
            ("id", "Note ID", "笔记 ID", True),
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
            ("by", "Match by (content/name)", "匹配方式（content/name）", False),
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
        "params": [("keyword", "Keyword", "关键词", True)],
    },
    {
        "name": "douyin_videos_search",
        "endpoint": "douyin.videos.search",
        "en_label": "Douyin: Search Videos",
        "zh_label": "抖音：搜索视频",
        "en_desc": "Search public Douyin videos by keyword with sort and time filters.",
        "zh_desc": "按关键词搜索抖音公开视频，支持排序与发布时间筛选。",
        "params": [
            ("keyword", "Keyword", "关键词", True),
            ("sort", "Sort order", "排序方式", False),
            ("time", "Time window", "时间范围", False),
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
            ("id", "Video ID", "视频 ID", True),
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
        "params": [],
    },
    {
        "name": "douyin_xingtu_creators_rates_get",
        "endpoint": "douyin.xingtu.creators.rates.get",
        "en_label": "Douyin Xingtu: Creator Rates",
        "zh_label": "抖音星图：达人报价",
        "en_desc": "Fetch Douyin Xingtu creator commercial pricing tiers by creator ID.",
        "zh_desc": "查询抖音星图达人不同视频时长档位的商单报价。",
        "params": [("id", "Xingtu creator ID", "星图达人 ID", True)],
    },
    {
        "name": "douyin_index_keywords_history",
        "endpoint": "douyin.index.keywords.history",
        "en_label": "Douyin Ocean Engine: Keyword Trend History",
        "zh_label": "巨量算数：关键词趋势指数",
        "en_desc": "Query daily Ocean Engine (Douyin) keyword search & content index history.",
        "zh_desc": "查询巨量算数关键词历史热度指数趋势。",
        "params": [
            ("keywords", "Keywords (comma-separated)", "关键词（逗号分隔）", True),
            ("start_date", "Start date (YYYY-MM-DD)", "开始日期", False),
            ("end_date", "End date (YYYY-MM-DD)", "结束日期", False),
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
            ("id", "Official Account ID / biz / name", "公众号 ID / biz / 名称", True),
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
        "params": [("url", "WeChat article URL", "公众号文章链接", True)],
    },
    {
        "name": "wechat_mp_articles_stats",
        "endpoint": "wechat_mp.articles.stats",
        "en_label": "WeChat MP: Article Read & Like Stats",
        "zh_label": "微信公众号：阅读点赞在看数据",
        "en_desc": "Fetch read count, likes, wows, shares, and comment counts for a WeChat article.",
        "zh_desc": "查询微信公众号文章阅读数、点赞、在看、分享与评论数。",
        "params": [("url", "WeChat article URL", "公众号文章链接", True)],
    },
    {
        "name": "wechat_channels_videos_search",
        "endpoint": "wechat_channels.videos.search",
        "en_label": "WeChat Channels: Search Videos",
        "zh_label": "微信视频号：搜索视频",
        "en_desc": "Search public WeChat Channels short videos by keyword.",
        "zh_desc": "按关键词搜索微信视频号公开视频。",
        "params": [
            ("keyword", "Keyword", "关键词", True),
            ("cursor", "Pagination cursor", "翻页游标", False),
        ],
    },
    {
        "name": "youtube_videos_transcript_get",
        "endpoint": "youtube.videos.transcript.get",
        "en_label": "YouTube: Get Video Transcript",
        "zh_label": "YouTube：提取视频字幕",
        "en_desc": "Extract timestamped transcript text from a public YouTube video.",
        "zh_desc": "提取公开 YouTube 视频带时间戳字幕文本。",
        "params": [("id", "YouTube video ID or URL", "YouTube 视频 ID 或链接", True)],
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

    tools_block = "\n".join(f"  - {p}" for p in tool_yaml_paths)
    PROVIDER_YAML.write_text(
        f"""identity:
  author: feedmcp
  name: feedmcp
  label:
    en_US: FeedMCP Social & Market Data
    zh_Hans: FeedMCP 社媒与内容数据
  description:
    en_US: Public posts, comments, creators, ad libraries, and trends across 21 global and Chinese platforms. Pay per call; failed calls are free.
    zh_Hans: 小红书、抖音、微信公众号/视频号、微博、B站、知乎、快手及 TikTok、YouTube、X 等 21 个平台的公开数据接口。按次计费，失败不收费。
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
    url: https://feedmcp.com/console/keys/?utm_source=dify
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
