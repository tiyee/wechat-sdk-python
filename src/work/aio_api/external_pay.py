# Generated from src/work/api/external_pay.py by tools/generate_aio_api.py.
"""企业微信对外收款接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ..models.external_pay import (
    GetBillListBody,
    GetBillListResponse,
    GetFundFlowBody,
    GetFundFlowResponse,
    GetMerchantBody,
    GetMerchantResponse,
    GetPaymentInfoBody,
    GetPaymentInfoResponse,
    SetMchUseScopeBody,
)
from . import WorkAPI


class ExternalPayAPI(WorkAPI):
    """企业微信对外收款接口."""

    async def get_bill_list(
        self, **fields: Unpack[GetBillListBody]
    ) -> GetBillListResponse:
        """接口英文名：get_bill_list.

        该接口用于获取对外收款记录。

        Args:
            **fields (Unpack[GetBillListBody]): 必填参数为 begin_time、end_time。按 GetBillListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetBillListResponse: 包含 next_cursor、bill_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93667
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalpay/get_bill_list",
            json=self._checked_body(GetBillListBody, fields),
            result_processor=response_parser(GetBillListResponse),
        )

    async def get_fund_flow(
        self, **fields: Unpack[GetFundFlowBody]
    ) -> GetFundFlowResponse:
        """接口英文名：get_fund_flow.

        该接口用于获取资金流水。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[GetFundFlowBody]): 必填参数为 begin_time、end_time。按 GetFundFlowBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetFundFlowResponse: 包含 next_cursor、fund_flow_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98100
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalpay/get_fund_flow",
            json=self._checked_body(GetFundFlowBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetFundFlowResponse),
        )

    async def get_payment_info(
        self, **fields: Unpack[GetPaymentInfoBody]
    ) -> GetPaymentInfoResponse:
        """接口英文名：get_payment_info.

        该接口用于获取收款项目的商户单号。

        Args:
            **fields (Unpack[GetPaymentInfoBody]): 必填参数为 payment_id。按 GetPaymentInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetPaymentInfoResponse: 包含 bill_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95944
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalpay/get_payment_info",
            json=self._checked_body(GetPaymentInfoBody, fields),
            result_processor=response_parser(GetPaymentInfoResponse),
        )

    async def get_merchant(
        self, **fields: Unpack[GetMerchantBody]
    ) -> GetMerchantResponse:
        """接口英文名：getmerchant.

        该接口用于查询商户号详情。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[GetMerchantBody]): 必填参数为 mch_id。按 GetMerchantBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetMerchantResponse: 包含 bind_status、mch_id、merchant_name、allow_use_scope。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93666
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalpay/getmerchant",
            json=self._checked_body(GetMerchantBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetMerchantResponse),
        )

    async def set_mch_use_scope(
        self, **fields: Unpack[SetMchUseScopeBody]
    ) -> StatusResponse:
        """接口英文名：set_mch_use_scope.

        该接口用于设置商户号使用范围。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[SetMchUseScopeBody]): 必填参数为 mch_id、allow_use_scope。按 SetMchUseScopeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93666
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalpay/set_mch_use_scope",
            json=self._checked_body(SetMchUseScopeBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    getmerchant = get_merchant


ExternalpayAPI = ExternalPayAPI
