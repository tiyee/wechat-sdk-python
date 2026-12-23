# Generated from src/store/api/_address.py by tools/generate_aio_api.py.
"""微信小店地址接口."""

from ...core.request import JSON, validate_request
from ...core.responses import response_parser
from ..models._address import (
    AddAddressRequest,
    AddAddressResponse,
    DeleteAddressRequest,
    GetAddressListRequest,
    GetAddressListResponse,
    GetAddressRequest,
    GetAddressResponse,
    StatusResponse,
    UpdateAddressRequest,
)
from ._api import StoreAPI


class DeliveryAddressAPI(StoreAPI):
    """微信小店地址接口."""

    @validate_request
    async def add_address(self, *, address_detail: JSON) -> AddAddressResponse:
        """接口英文名：addaddress.

        该接口用于添加地址。

        Args:
            address_detail (JSON): 地址信息。

                - address_id（数值，地址id）
                - name（str，联系人姓名）
                - address_info（对象，地区信息）
                - landline（str，座机）
                - send_addr（bool，是否为发货地址）
                - default_send（bool，官方新增和更新表标为收货地址，查询表标为默认发货地址）
                - recv_addr（bool，官方新增和更新表标为默认发货地址，查询表标为收货地址）
                - default_recv（bool，是否为默认收货地址）
                - create_time（数值，创建时间戳（秒））
                - update_time（数值，更新时间戳（秒））
                - address_type（对象，线下配送地址类型）

                SDK 按原字段名发送两个标志。读写定义有出入，回填查询结果前请核实目标地址的实际用途。

        Returns:
            AddAddressResponse: address_id 表示新的地址id。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/address/api_addaddress.md
            https://developers.weixin.qq.com/doc/store/supplier/api/delivery/address/api_addaddress.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/merchant/address/add",
            json=AddAddressRequest(address_detail=address_detail).to_payload(),
            result_processor=response_parser(AddAddressResponse),
        )

    @validate_request
    async def get_address_list(
        self, *, offset: int, limit: int
    ) -> GetAddressListResponse:
        """接口英文名：getaddresslist.

        该接口用于获取地址列表。

        Args:
            offset (int): 获取的偏移量。
            limit (int): 获取的个数。

        Returns:
            GetAddressListResponse: address_id_list 表示地址id列表。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/address/api_getaddresslist.md
            https://developers.weixin.qq.com/doc/store/supplier/api/delivery/address/api_getaddresslist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/merchant/address/list",
            json=GetAddressListRequest(offset=offset, limit=limit).to_payload(),
            result_processor=response_parser(GetAddressListResponse),
        )

    @validate_request
    async def get_address(self, *, address_id: str) -> GetAddressResponse:
        """接口英文名：getaddress.

        该接口用于获取地址详情。

        Args:
            address_id (str): 地址id。

        Returns:
            GetAddressResponse: address_detail 表示地址详情。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/address/api_getaddress.md
            https://developers.weixin.qq.com/doc/store/supplier/api/delivery/address/api_getaddress.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/merchant/address/get",
            json=GetAddressRequest(address_id=address_id).to_payload(),
            result_processor=response_parser(GetAddressResponse),
        )

    @validate_request
    async def update_address(self, *, address_detail: JSON) -> StatusResponse:
        """接口英文名：updateaddress.

        该接口用于更新地址。

        Args:
            address_detail (JSON): 地址信息。

                - address_id（数值，地址id）
                - name（str，联系人姓名）
                - address_info（对象，地区信息）
                - landline（str，座机）
                - send_addr（bool，是否为发货地址）
                - default_send（bool，官方新增和更新表标为收货地址，查询表标为默认发货地址）
                - recv_addr（bool，官方新增和更新表标为默认发货地址，查询表标为收货地址）
                - default_recv（bool，是否为默认收货地址）
                - create_time（数值，创建时间戳（秒））
                - update_time（数值，更新时间戳（秒））
                - address_type（对象，线下配送地址类型）

                SDK 按原字段名发送两个标志。读写定义有出入，回填查询结果前请核实目标地址的实际用途。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/address/api_updateaddress.md
            https://developers.weixin.qq.com/doc/store/supplier/api/delivery/address/api_updateaddress.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/merchant/address/update",
            json=UpdateAddressRequest(address_detail=address_detail).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def delete_address(self, *, address_id: str) -> StatusResponse:
        """接口英文名：deleteaddress.

        该接口用于删除地址。

        Args:
            address_id (str): 地址id。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/address/api_deleteaddress.md
            https://developers.weixin.qq.com/doc/store/supplier/api/delivery/address/api_deleteaddress.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/merchant/address/delete",
            json=DeleteAddressRequest(address_id=address_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
