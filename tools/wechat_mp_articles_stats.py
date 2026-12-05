from tools.base import FeedMCPTool


class WechatMpArticlesStatsTool(FeedMCPTool):
    endpoint_id = 'wechat_mp.articles.stats'
    param_keys = ('url',)
