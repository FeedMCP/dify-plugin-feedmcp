from tools.base import FeedMCPTool


class XiaohongshuNotesCommentsListTool(FeedMCPTool):
    endpoint_id = 'xiaohongshu.notes.comments.list'
    param_keys = ('id', 'cursor')
