# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class ZhihuPostsSearchTool(base.FeedMCPTool):
    endpoint_id = 'zhihu.posts.search'
    param_keys = ('keyword', 'cursor')
