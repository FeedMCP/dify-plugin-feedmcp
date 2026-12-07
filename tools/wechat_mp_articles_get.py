# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class WechatMpArticlesGetTool(base.FeedMCPTool):
    endpoint_id = 'wechat_mp.articles.get'
    param_keys = ('url',)
