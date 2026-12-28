# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class RedditPostsSearchTool(base.FeedMCPTool):
    endpoint_id = 'reddit.posts.search'
    param_keys = ('keyword', 'sort', 'time', 'cursor')
