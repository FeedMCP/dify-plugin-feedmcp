# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class YoutubeVideosSearchTool(base.FeedMCPTool):
    endpoint_id = 'youtube.videos.search'
    param_keys = ('keyword', 'time', 'country', 'language', 'cursor')
