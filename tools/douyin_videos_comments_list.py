# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class DouyinVideosCommentsListTool(base.FeedMCPTool):
    endpoint_id = 'douyin.videos.comments.list'
    param_keys = ('id', 'limit', 'cursor')
