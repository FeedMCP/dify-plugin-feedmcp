from tools.base import FeedMCPTool


class XiaohongshuNotesSearchTool(FeedMCPTool):
    endpoint_id = 'xiaohongshu.notes.search'
    param_keys = ('keyword', 'sort', 'type', 'time', 'cursor')
