# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class DouyinIndexKeywordsHistoryTool(base.FeedMCPTool):
    endpoint_id = 'douyin.index.keywords.history'
    param_keys = ('keywords', 'start_date', 'end_date', 'region')
