# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class WechatMpAccountsArticlesListTool(base.FeedMCPTool):
    endpoint_id = 'wechat_mp.accounts.articles.list'
    param_keys = ('id', 'cursor')
