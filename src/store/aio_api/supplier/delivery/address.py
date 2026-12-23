# Generated from src/store/api/supplier/delivery/address.py by tools/generate_aio_api.py.
"""微信小店配送地址接口."""

from ..._address import DeliveryAddressAPI


class AddressAPI(DeliveryAddressAPI):
    """供货商物流地址接口.

    通过 AddressAPI(client) 绑定当前小店账号。
    商家和供货商共用 _address.DeliveryAddressAPI 提供的地址新增、修改、删除及查询方法。
    """
