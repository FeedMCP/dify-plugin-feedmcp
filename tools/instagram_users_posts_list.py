# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class InstagramUsersPostsListTool(base.FeedMCPTool):
    endpoint_id = 'instagram.users.posts.list'
    param_keys = ('id', 'cursor')
