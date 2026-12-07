# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class DouyinTrendsListTool(base.FeedMCPTool):
    endpoint_id = 'douyin.trends.list'
    param_keys = ()
