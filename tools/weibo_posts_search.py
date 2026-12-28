# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class WeiboPostsSearchTool(base.FeedMCPTool):
    endpoint_id = 'weibo.posts.search'
    param_keys = ('keyword', 'cursor')
