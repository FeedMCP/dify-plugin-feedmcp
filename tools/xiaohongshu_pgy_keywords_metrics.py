# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class XiaohongshuPgyKeywordsMetricsTool(base.FeedMCPTool):
    endpoint_id = 'xiaohongshu.pgy.keywords.metrics'
    param_keys = ('keyword',)
