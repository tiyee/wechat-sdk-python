# Generated from src/store/api/supplier/account.py by tools/generate_aio_api.py.
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._api import StoreAPI
from wechat_sdk.store.models.supplier.account import GetSupplierBaseInfoResponse


class AccountAPI(StoreAPI):
    @validate_request
    async def get_supplier_base_info(self) -> GetSupplierBaseInfoResponse:
        """接口英文名：get_supplier_base_info

        该接口用于获取供货商基础信息。

        :returns: GetSupplierBaseInfoResponse 对象，包含 name、head_img、subject_type、business_mode。
        :rtype: GetSupplierBaseInfoResponse

        https://developers.weixin.qq.com/doc/store/supplier/api/account/api_get_supplier_base_info.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/supplier/base/get_supplier_base_info",
            result_processor=response_parser(GetSupplierBaseInfoResponse),
        )
