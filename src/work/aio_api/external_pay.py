# Generated from src/work/api/external_pay.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.external_pay import (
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


class ExternalPayAPI(WorkAPI):
    async def get_bill_list(
        self, **fields: Unpack[GetBillListBody]
    ) -> GetBillListResponse:
        """接口英文名：get_bill_list

        该接口用于获取对外收款记录。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetBillListBody]
        :returns: GetBillListResponse 对象，保留微信返回的业务字段。
        :rtype: GetBillListResponse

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
        """接口英文名：get_fund_flow

        该接口用于获取资金流水。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetFundFlowBody]
        :returns: GetFundFlowResponse 对象，保留微信返回的业务字段。
        :rtype: GetFundFlowResponse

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
        """接口英文名：get_payment_info

        该接口用于获取收款项目的商户单号。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetPaymentInfoBody]
        :returns: GetPaymentInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetPaymentInfoResponse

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
        """接口英文名：getmerchant

        该接口用于查询商户号详情。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetMerchantBody]
        :returns: GetMerchantResponse 对象，保留微信返回的业务字段。
        :rtype: GetMerchantResponse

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
        """接口英文名：set_mch_use_scope

        该接口用于设置商户号使用范围。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetMchUseScopeBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
