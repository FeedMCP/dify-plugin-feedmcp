# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class WeiboTrendsListTool(base.FeedMCPTool):
    endpoint_id = 'weibo.trends.list'
    param_keys = ('category',)
