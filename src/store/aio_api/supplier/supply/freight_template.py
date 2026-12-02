# Generated from src/store/api/supplier/supply/freight_template.py by tools/generate_aio_api.py.
from wechat_sdk.store.aio_api._freight import FreightAPI


class FreightTemplateAPI(FreightAPI):
    """供货商运费模板接口。

    通过 FreightTemplateAPI(client) 绑定当前小店账号。
    商家和供货商使用相同的请求路径和参数，新增、更新、查询详情和查询列表均由 _freight.FreightAPI 实现。
    """
