# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class BilibiliVideosSearchTool(base.FeedMCPTool):
    endpoint_id = 'bilibili.videos.search'
    param_keys = ('keyword', 'sort', 'cursor')
