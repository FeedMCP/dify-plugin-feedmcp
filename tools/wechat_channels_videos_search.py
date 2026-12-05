from tools.base import FeedMCPTool


class WechatChannelsVideosSearchTool(FeedMCPTool):
    endpoint_id = 'wechat_channels.videos.search'
    param_keys = ('keyword', 'cursor')
