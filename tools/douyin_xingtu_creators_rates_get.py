from tools.base import FeedMCPTool


class DouyinXingtuCreatorsRatesGetTool(FeedMCPTool):
    endpoint_id = 'douyin.xingtu.creators.rates.get'
    param_keys = ('id',)
