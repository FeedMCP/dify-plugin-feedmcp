from tools.base import FeedMCPTool


class XiaohongshuPgyKeywordsMetricsTool(FeedMCPTool):
    endpoint_id = 'xiaohongshu.pgy.keywords.metrics'
    param_keys = ('keyword',)
