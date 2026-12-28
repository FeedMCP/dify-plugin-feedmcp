# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class WechatMpArticlesSearchTool(base.FeedMCPTool):
    endpoint_id = 'wechat_mp.articles.search'
    param_keys = ('keyword', 'sort', 'time', 'cursor')
