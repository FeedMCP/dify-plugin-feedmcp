# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class RedditPostsCommentsListTool(base.FeedMCPTool):
    endpoint_id = 'reddit.posts.comments.list'
    param_keys = ('url', 'id', 'cursor')
