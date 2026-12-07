# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class DouyinVideosSearchTool(base.FeedMCPTool):
    endpoint_id = 'douyin.videos.search'
    param_keys = ('keyword', 'sort', 'time', 'cursor')
