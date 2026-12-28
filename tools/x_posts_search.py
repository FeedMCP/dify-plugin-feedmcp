# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class XPostsSearchTool(base.FeedMCPTool):
    endpoint_id = 'x.posts.search'
    param_keys = ('keyword', 'sort', 'cursor')
