# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class YoutubeVideosTranscriptGetTool(base.FeedMCPTool):
    endpoint_id = 'youtube.videos.transcript.get'
    param_keys = ('id', 'url', 'language')
