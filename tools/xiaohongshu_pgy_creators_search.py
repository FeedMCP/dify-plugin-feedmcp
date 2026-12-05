from tools.base import FeedMCPTool


class XiaohongshuPgyCreatorsSearchTool(FeedMCPTool):
    endpoint_id = 'xiaohongshu.pgy.creators.search'
    param_keys = ('keyword', 'by', 'cursor')
