# Generated from src/work/api/advanced_api.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.advanced_api import (
    CancelOrderBody,
    CreateOrderBody,
    CreateOrderResponse,
    GetCorpBuyInfoBody,
    GetCorpBuyInfoResponse,
    GetOrderBody,
    GetOrderResponse,
    ListOrderBody,
    ListOrderResponse,
    SubmitPayBody,
)


class AdvancedApiAPI(WorkAPI):
    async def cancel_order(self, **fields: Unpack[CancelOrderBody]) -> StatusResponse:
        """接口英文名：cancel_order

        该接口用于取消订单。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CancelOrderBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/100298
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/advanced_api/cancel_order",
            json=self._checked_body(CancelOrderBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    async def create_order(
        self, **fields: Unpack[CreateOrderBody]
    ) -> CreateOrderResponse:
        """接口英文名：create_order

        该接口用于为企业下单购买高级接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateOrderBody]
        :returns: CreateOrderResponse 对象，保留微信返回的业务字段。
        :rtype: CreateOrderResponse

        https://developer.work.weixin.qq.com/document/path/100297
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/advanced_api/create_order",
            json=self._checked_body(CreateOrderBody, fields),
            credential="provider",
            result_processor=response_parser(CreateOrderResponse),
        )

    async def get_corp_buy_info(
        self, **fields: Unpack[GetCorpBuyInfoBody]
    ) -> GetCorpBuyInfoResponse:
        """接口英文名：get_corp_buy_info

        该接口用于获取企业已购信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetCorpBuyInfoBody]
        :returns: GetCorpBuyInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetCorpBuyInfoResponse

        https://developer.work.weixin.qq.com/document/path/100302
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/advanced_api/get_corp_buy_info",
            json=self._checked_body(GetCorpBuyInfoBody, fields),
            credential="provider",
            result_processor=response_parser(GetCorpBuyInfoResponse),
        )

    async def get_order(self, **fields: Unpack[GetOrderBody]) -> GetOrderResponse:
        """接口英文名：get_order

        该接口用于获取订单详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetOrderBody]
        :returns: GetOrderResponse 对象，保留微信返回的业务字段。
        :rtype: GetOrderResponse

        https://developer.work.weixin.qq.com/document/path/100301
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/advanced_api/get_order",
            json=self._checked_body(GetOrderBody, fields),
            credential="provider",
            result_processor=response_parser(GetOrderResponse),
        )

    async def list_order(self, **fields: Unpack[ListOrderBody]) -> ListOrderResponse:
        """接口英文名：list_order

        该接口用于获取订单列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListOrderBody]
        :returns: ListOrderResponse 对象，保留微信返回的业务字段。
        :rtype: ListOrderResponse

        https://developer.work.weixin.qq.com/document/path/100300
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/advanced_api/list_order",
            json=self._checked_body(ListOrderBody, fields),
            credential="provider",
            result_processor=response_parser(ListOrderResponse),
        )

    async def submit_pay(self, **fields: Unpack[SubmitPayBody]) -> StatusResponse:
        """接口英文名：submit_pay

        该接口用于使用余额支付订单。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SubmitPayBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/100299
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/advanced_api/submit_pay",
            json=self._checked_body(SubmitPayBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )
