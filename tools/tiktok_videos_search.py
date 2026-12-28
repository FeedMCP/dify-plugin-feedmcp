# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class TiktokVideosSearchTool(base.FeedMCPTool):
    endpoint_id = 'tiktok.videos.search'
    param_keys = ('keyword', 'sort', 'time', 'region', 'cursor')
