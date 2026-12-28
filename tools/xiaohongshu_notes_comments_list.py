# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class XiaohongshuNotesCommentsListTool(base.FeedMCPTool):
    endpoint_id = 'xiaohongshu.notes.comments.list'
    param_keys = ('id', 'url', 'sort', 'cursor')
