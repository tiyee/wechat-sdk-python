# Generated from src/store/api/shop/channels_shop_delivery/merchant.py by tools/generate_aio_api.py.
from wechat_sdk.store.aio_api._freight import FreightAPI


class MerchantAPI(FreightAPI):
    """商家运费模板接口。

    通过 MerchantAPI(client) 绑定当前小店账号。
    商家和供货商使用相同的请求路径和参数，新增、更新、查询详情和查询列表均由 _freight.FreightAPI 实现。
    """
