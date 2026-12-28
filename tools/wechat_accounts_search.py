# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class WechatAccountsSearchTool(base.FeedMCPTool):
    endpoint_id = 'wechat.accounts.search'
    param_keys = ('keyword', 'type', 'cursor')
