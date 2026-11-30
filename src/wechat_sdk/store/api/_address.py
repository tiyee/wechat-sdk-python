from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models._address import (
    AddAddressRequest,
    AddAddressResponse,
    DeleteaddressRequest,
    GetAddressListRequest,
    GetAddressListResponse,
    GetAddressRequest,
    GetAddressResponse,
    StatusResponse,
    UpdateaddressRequest,
)


class DeliveryAddressAPI(StoreAPI):
    @validate_request
    def addaddress(
        self, *, address_detail: JSON
    ) -> AccountResponse[AddAddressResponse]:
        """接口英文名：addaddress

        该接口用于添加地址。

        :param address_detail: 地址信息。

            - address_id（数值，地址id）
            - name（str，联系人姓名）
            - address_info（对象，地区信息）
            - landline（str，座机）
            - send_addr（bool，是否为发货地址）
            - default_send（bool，是否为收货地址）
            - recv_addr（bool，是否为默认发货地址）
            - default_recv（bool，是否为默认收货地址）
            - create_time（数值，创建时间戳（秒））
            - update_time（数值，更新时间戳（秒））
            - address_type（对象，线下配送地址类型）

        :type address_detail: JSON
        :returns: AddAddressResponse 对象中的 address_id 表示新的地址id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AddAddressResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/address/api_addaddress.md
        https://developers.weixin.qq.com/doc/store/supplier/api/delivery/address/api_addaddress.md
        """
        return self._request(
            "POST",
            "/channels/ec/merchant/address/add",
            json=AddAddressRequest(address_detail=address_detail).to_payload(),
            result_processor=account_response_parser(AddAddressResponse),
        )

    @validate_request
    def getaddresslist(
        self, *, offset: int, limit: int
    ) -> AccountResponse[GetAddressListResponse]:
        """接口英文名：getaddresslist

        该接口用于获取地址列表。

        :param offset: 获取的偏移量。
        :type offset: int
        :param limit: 获取的个数。
        :type limit: int
        :returns: GetAddressListResponse 对象中的 address_id_list 表示地址id列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetAddressListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/address/api_getaddresslist.md
        https://developers.weixin.qq.com/doc/store/supplier/api/delivery/address/api_getaddresslist.md
        """
        return self._request(
            "POST",
            "/channels/ec/merchant/address/list",
            json=GetAddressListRequest(offset=offset, limit=limit).to_payload(),
            result_processor=account_response_parser(GetAddressListResponse),
        )

    @validate_request
    def getaddress(self, *, address_id: str) -> AccountResponse[GetAddressResponse]:
        """接口英文名：getaddress

        该接口用于获取地址详情。

        :param address_id: 地址id。
        :type address_id: str
        :returns: GetAddressResponse 对象中的 address_detail 表示地址详情。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetAddressResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/address/api_getaddress.md
        https://developers.weixin.qq.com/doc/store/supplier/api/delivery/address/api_getaddress.md
        """
        return self._request(
            "POST",
            "/channels/ec/merchant/address/get",
            json=GetAddressRequest(address_id=address_id).to_payload(),
            result_processor=account_response_parser(GetAddressResponse),
        )

    @validate_request
    def updateaddress(self, *, address_detail: JSON) -> StatusResponse:
        """接口英文名：updateaddress

        该接口用于更新地址。

        :param address_detail: 地址信息。

            - address_id（数值，地址id）
            - name（str，联系人姓名）
            - address_info（对象，地区信息）
            - landline（str，座机）
            - send_addr（bool，是否为发货地址）
            - default_send（bool，是否为收货地址）
            - recv_addr（bool，是否为默认发货地址）
            - default_recv（bool，是否为默认收货地址）
            - create_time（数值，创建时间戳（秒））
            - update_time（数值，更新时间戳（秒））
            - address_type（对象，线下配送地址类型）

        :type address_detail: JSON
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/address/api_updateaddress.md
        https://developers.weixin.qq.com/doc/store/supplier/api/delivery/address/api_updateaddress.md
        """
        return self._request(
            "POST",
            "/channels/ec/merchant/address/update",
            json=UpdateaddressRequest(address_detail=address_detail).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def deleteaddress(self, *, address_id: str) -> StatusResponse:
        """接口英文名：deleteaddress

        该接口用于删除地址。

        :param address_id: 地址id。
        :type address_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/address/api_deleteaddress.md
        https://developers.weixin.qq.com/doc/store/supplier/api/delivery/address/api_deleteaddress.md
        """
        return self._request(
            "POST",
            "/channels/ec/merchant/address/delete",
            json=DeleteaddressRequest(address_id=address_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
