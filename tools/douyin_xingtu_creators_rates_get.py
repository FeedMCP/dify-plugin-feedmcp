# Import the module, not the base class, so Dify's loader finds exactly one Tool subclass.
from tools import base


class DouyinXingtuCreatorsRatesGetTool(base.FeedMCPTool):
    endpoint_id = 'douyin.xingtu.creators.rates.get'
    param_keys = ('id',)
