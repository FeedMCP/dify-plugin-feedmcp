# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class YoutubeVideosCommentsListTool(base.FeedMCPTool):
    endpoint_id = 'youtube.videos.comments.list'
    param_keys = ('id', 'sort', 'cursor')
