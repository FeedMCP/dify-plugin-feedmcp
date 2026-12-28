# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class XUsersPostsListTool(base.FeedMCPTool):
    endpoint_id = 'x.users.posts.list'
    param_keys = ('id', 'cursor')
