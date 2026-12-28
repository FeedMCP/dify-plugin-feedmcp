# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class TiktokVideosCommentsListTool(base.FeedMCPTool):
    endpoint_id = 'tiktok.videos.comments.list'
    param_keys = ('id', 'limit', 'cursor')
