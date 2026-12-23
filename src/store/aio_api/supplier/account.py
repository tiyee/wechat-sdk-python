# Generated from src/store/api/supplier/account.py by tools/generate_aio_api.py.
"""微信小店供货商账号接口."""

from ....core.request import validate_request
from ....core.responses import response_parser
from ...models.supplier.account import GetSupplierBaseInfoResponse
from .._api import StoreAPI


class AccountAPI(StoreAPI):
    """微信小店供货商账号接口."""

    @validate_request
    async def get_supplier_base_info(self) -> GetSupplierBaseInfoResponse:
        """接口英文名：get_supplier_base_info.

        该接口用于获取供货商基础信息。

        Returns:
            GetSupplierBaseInfoResponse: 包含 name、head_img、subject_type、business_mode。

        Notes:
            https://developers.weixin.qq.com/doc/store/supplier/api/account/api_get_supplier_base_info.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/supplier/base/get_supplier_base_info",
            result_processor=response_parser(GetSupplierBaseInfoResponse),
        )
