from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.supplier.account import GetSupplierBaseInfoResponse


class AccountAPI(StoreAPI):
    @validate_request
    def get_supplier_base_info(self) -> AccountResponse[GetSupplierBaseInfoResponse]:
        """接口英文名：get_supplier_base_info

        该接口用于获取供货商基础信息。

        :returns: GetSupplierBaseInfoResponse 对象，包含 name、head_img、subject_type、business_mode。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetSupplierBaseInfoResponse]

        https://developers.weixin.qq.com/doc/store/supplier/api/account/api_get_supplier_base_info.md
        """
        return self._request(
            "POST",
            "/channels/ec/supplier/base/get_supplier_base_info",
            result_processor=account_response_parser(GetSupplierBaseInfoResponse),
        )
