# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class XiaohongshuNotesGetTool(base.FeedMCPTool):
    endpoint_id = 'xiaohongshu.notes.get'
    param_keys = ('id', 'url')
