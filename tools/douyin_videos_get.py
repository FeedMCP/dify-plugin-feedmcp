# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class DouyinVideosGetTool(base.FeedMCPTool):
    endpoint_id = 'douyin.videos.get'
    param_keys = ('id',)
