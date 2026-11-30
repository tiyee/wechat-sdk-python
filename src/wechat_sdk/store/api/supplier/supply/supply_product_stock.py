from wechat_sdk.store.api._stock import ProductStockAPI


class SupplyProductStockAPI(ProductStockAPI):
    """供货商商品库存接口。

    按微信官方角色目录，从 client.supplier.supply.supply_product_stock 访问。
    商家和供货商共用 _stock.ProductStockAPI 提供的库存查询、批量查询、流水查询和更新方法。
    """
