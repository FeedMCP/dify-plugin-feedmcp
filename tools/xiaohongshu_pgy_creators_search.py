# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class XiaohongshuPgyCreatorsSearchTool(base.FeedMCPTool):
    endpoint_id = 'xiaohongshu.pgy.creators.search'
    param_keys = ('keyword', 'by', 'cursor')
