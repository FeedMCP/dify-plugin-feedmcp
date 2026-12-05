from tools.base import FeedMCPTool


class WechatMpArticlesGetTool(FeedMCPTool):
    endpoint_id = 'wechat_mp.articles.get'
    param_keys = ('url',)
