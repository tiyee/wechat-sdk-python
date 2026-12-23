# Generated from src/store/api/shop/supplier/relation.py by tools/generate_aio_api.py.
"""微信小店供货商合作关系接口."""

from typing import Optional

from .....core.request import renamed_keywords, validate_request
from .....core.responses import response_parser
from ....models.shop.supplier.relation import (
    GetSupplierListRequest,
    GetSupplierListResponse,
    InviteSupplierRequest,
    StatusResponse,
)
from ..._api import StoreAPI


class RelationAPI(StoreAPI):
    """微信小店供货商合作关系接口."""

    @validate_request
    async def get_supplier_list(
        self, *, offset: Optional[int] = None, limit: Optional[int] = None
    ) -> GetSupplierListResponse:
        """接口英文名：get_supplier_list.

        该接口用于获取供货商列表。

        Args:
            offset (Optional[int]): 偏移量。
            limit (Optional[int]): 单页数量。

        Returns:
            GetSupplierListResponse: 包含 list、total_count。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/supplier/relation/api_get_supplier_list.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/supplier/relation/get_supplier_list",
            json=GetSupplierListRequest(offset=offset, limit=limit).to_payload(),
            result_processor=response_parser(GetSupplierListResponse),
        )

    @renamed_keywords(supplier_appid="supplier_app_id")
    @validate_request
    async def invite_supplier(
        self,
        *,
        supplier_app_id: str,
        service_id: Optional[int] = None,
        remark: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：invite_supplier.

        该接口用于申请关联供货商。

        Args:
            supplier_app_id (str): 申请关联的供货商的appid。
            service_id (Optional[int]): 第三方服务商ServiceID。
            remark (Optional[str]): 第三方服务商备注信息，应清晰说明具体的调用场景。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/supplier/relation/api_invite_supplier.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/supplier/relation/invite_supplier",
            json=InviteSupplierRequest(
                supplier_appid=supplier_app_id, service_id=service_id, remark=remark
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
