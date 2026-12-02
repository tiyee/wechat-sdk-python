# Generated from src/store/api/shop/channels_shop_product/stock.py by tools/generate_aio_api.py.
from wechat_sdk.store.aio_api._stock import ProductStockAPI


class StockAPI(ProductStockAPI):
    """商家商品库存接口。

    通过 StockAPI(client) 绑定当前小店账号。
    商家和供货商共用 _stock.ProductStockAPI 提供的库存查询、批量查询、流水查询和更新方法。
    """
