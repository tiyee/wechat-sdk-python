from wechat_sdk.store.api._address import DeliveryAddressAPI


class AddressAPI(DeliveryAddressAPI):
    """商家物流地址接口。

    按微信官方角色目录，从 client.shop.channels_shop_delivery.address 访问。
    商家和供货商共用 _address.DeliveryAddressAPI 提供的地址新增、修改、删除及查询方法。
    """
