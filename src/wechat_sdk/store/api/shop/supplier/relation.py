from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.supplier.relation import (
    GetSupplierListRequest,
    GetSupplierListResponse,
    InviteSupplierRequest,
    StatusResponse,
)


class RelationAPI(StoreAPI):
    @validate_request
    def get_supplier_list(
        self, *, offset: Optional[int] = None, limit: Optional[int] = None
    ) -> AccountResponse[GetSupplierListResponse]:
        """接口英文名：get_supplier_list

        该接口用于获取供货商列表。

        :param offset: 偏移量。
        :type offset: Optional[int]
        :param limit: 单页数量。
        :type limit: Optional[int]
        :returns: GetSupplierListResponse 对象，包含 list、total_count。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetSupplierListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/supplier/relation/api_get_supplier_list.md
        """
        return self._request(
            "POST",
            "/channels/ec/supplier/relation/get_supplier_list",
            json=GetSupplierListRequest(offset=offset, limit=limit).to_payload(),
            result_processor=account_response_parser(GetSupplierListResponse),
        )

    @validate_request
    def invite_supplier(
        self,
        *,
        supplier_appid: str,
        service_id: Optional[int] = None,
        remark: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：invite_supplier

        该接口用于申请关联供货商。

        :param supplier_appid: 申请关联的供货商的appid。
        :type supplier_appid: str
        :param service_id: 第三方服务商ServiceID。
        :type service_id: Optional[int]
        :param remark: 第三方服务商备注信息，应清晰说明具体的调用场景。
        :type remark: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/supplier/relation/api_invite_supplier.md
        """
        return self._request(
            "POST",
            "/channels/ec/supplier/relation/invite_supplier",
            json=InviteSupplierRequest(
                supplier_appid=supplier_appid, service_id=service_id, remark=remark
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
