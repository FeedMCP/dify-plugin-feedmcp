# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class DouyinUsersVideosListTool(base.FeedMCPTool):
    endpoint_id = 'douyin.users.videos.list'
    param_keys = ('id', 'limit', 'cursor')
