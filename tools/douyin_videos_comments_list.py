from tools.base import FeedMCPTool


class DouyinVideosCommentsListTool(FeedMCPTool):
    endpoint_id = 'douyin.videos.comments.list'
    param_keys = ('id', 'cursor')
