# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class TiktokUsersVideosListTool(base.FeedMCPTool):
    endpoint_id = 'tiktok.users.videos.list'
    param_keys = ('id', 'limit', 'cursor')
