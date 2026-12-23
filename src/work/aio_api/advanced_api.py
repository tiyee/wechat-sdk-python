# Generated from src/work/api/advanced_api.py by tools/generate_aio_api.py.
"""企业微信高级接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ..models.advanced_api import (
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
from . import WorkAPI


class AdvancedApiAPI(WorkAPI):
    """企业微信高级接口."""

    async def cancel_order(self, **fields: Unpack[CancelOrderBody]) -> StatusResponse:
        """接口英文名：cancel_order.

        该接口用于取消订单。

        Args:
            **fields (Unpack[CancelOrderBody]): 必填参数为 order_id。按 CancelOrderBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：create_order.

        该接口用于为企业下单购买高级接口。

        Args:
            **fields (Unpack[CreateOrderBody]): 必填参数为 custom_corp_id、buyer_user_id。按 CreateOrderBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CreateOrderResponse: 包含 order_id。

        Notes:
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
        """接口英文名：get_corp_buy_info.

        该接口用于获取企业已购信息。

        Args:
            **fields (Unpack[GetCorpBuyInfoBody]): 必填参数为 advanced_api_type、custom_corp_id。按 GetCorpBuyInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetCorpBuyInfoResponse: 包含 chat_archive_api_buy_info、doc_acthive_api_buy_info。

        Notes:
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
        """接口英文名：get_order.

        该接口用于获取订单详情。

        Args:
            **fields (Unpack[GetOrderBody]): 必填参数为 order_id。按 GetOrderBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetOrderResponse: 包含 order。

        Notes:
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
        """接口英文名：list_order.

        该接口用于获取订单列表。

        Args:
            **fields (Unpack[ListOrderBody]): 必填参数为 advanced_api_type。按 ListOrderBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListOrderResponse: 包含 next_cursor、has_more、order_list。

        Notes:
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
        """接口英文名：submit_pay.

        该接口用于使用余额支付订单。

        Args:
            **fields (Unpack[SubmitPayBody]): 必填参数为 payer_user_id、order_id。按 SubmitPayBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/100299
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/advanced_api/submit_pay",
            json=self._checked_body(SubmitPayBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )
