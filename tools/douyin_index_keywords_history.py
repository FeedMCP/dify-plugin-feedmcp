from tools.base import FeedMCPTool


class DouyinIndexKeywordsHistoryTool(FeedMCPTool):
    endpoint_id = 'douyin.index.keywords.history'
    param_keys = ('keywords', 'start_date', 'end_date')
