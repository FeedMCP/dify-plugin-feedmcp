from tools.base import FeedMCPTool


class XiaohongshuNotesGetTool(FeedMCPTool):
    endpoint_id = 'xiaohongshu.notes.get'
    param_keys = ('id', 'url')
