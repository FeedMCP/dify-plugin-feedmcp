# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class WechatChannelsVideosSearchTool(base.FeedMCPTool):
    endpoint_id = 'wechat_channels.videos.search'
    param_keys = ('keyword', 'sort', 'time', 'duration', 'cursor')
