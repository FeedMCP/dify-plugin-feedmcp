from tools.base import FeedMCPTool


class YoutubeVideosTranscriptGetTool(FeedMCPTool):
    endpoint_id = 'youtube.videos.transcript.get'
    param_keys = ('id',)
