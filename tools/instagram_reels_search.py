# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class InstagramReelsSearchTool(base.FeedMCPTool):
    endpoint_id = 'instagram.reels.search'
    param_keys = ('keyword', 'cursor')
