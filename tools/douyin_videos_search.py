from tools.base import FeedMCPTool


class DouyinVideosSearchTool(FeedMCPTool):
    endpoint_id = 'douyin.videos.search'
    param_keys = ('keyword', 'sort', 'time', 'cursor')
