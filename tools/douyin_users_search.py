# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class DouyinUsersSearchTool(base.FeedMCPTool):
    endpoint_id = 'douyin.users.search'
    param_keys = ('keyword', 'cursor')
