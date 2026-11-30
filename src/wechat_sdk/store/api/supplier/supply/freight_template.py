from wechat_sdk.store.api._freight import FreightAPI


class FreightTemplateAPI(FreightAPI):
    """供货商运费模板接口。

    按微信官方角色目录，从 client.supplier.supply.freight_template 访问。
    商家和供货商使用相同的请求路径和参数，新增、更新、查询详情和查询列表均由 _freight.FreightAPI 实现。
    """
