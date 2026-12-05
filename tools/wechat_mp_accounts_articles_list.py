from tools.base import FeedMCPTool


class WechatMpAccountsArticlesListTool(FeedMCPTool):
    endpoint_id = 'wechat_mp.accounts.articles.list'
    param_keys = ('id', 'cursor')
