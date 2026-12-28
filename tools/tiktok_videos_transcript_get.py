# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class TiktokVideosTranscriptGetTool(base.FeedMCPTool):
    endpoint_id = 'tiktok.videos.transcript.get'
    param_keys = ('url', 'language')
