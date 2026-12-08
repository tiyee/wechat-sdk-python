from ....core.request import validate_request
from ....core.responses import response_parser
from ...models.supplier.account import GetSupplierBaseInfoResponse
from .._api import StoreAPI


class AccountAPI(StoreAPI):
    @validate_request
    def get_supplier_base_info(self) -> GetSupplierBaseInfoResponse:
        """接口英文名：get_supplier_base_info

        该接口用于获取供货商基础信息。

        :returns: GetSupplierBaseInfoResponse 对象，包含 name、head_img、subject_type、business_mode。
        :rtype: GetSupplierBaseInfoResponse

        https://developers.weixin.qq.com/doc/store/supplier/api/account/api_get_supplier_base_info.md
        """
        return self._request(
            "POST",
            "/channels/ec/supplier/base/get_supplier_base_info",
            result_processor=response_parser(GetSupplierBaseInfoResponse),
        )
