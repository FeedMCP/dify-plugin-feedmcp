# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class WechatMpArticlesStatsTool(base.FeedMCPTool):
    endpoint_id = 'wechat_mp.articles.stats'
    param_keys = ('url',)
