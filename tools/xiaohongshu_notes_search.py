# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class XiaohongshuNotesSearchTool(base.FeedMCPTool):
    endpoint_id = 'xiaohongshu.notes.search'
    param_keys = ('keyword', 'sort', 'type', 'time', 'cursor')
