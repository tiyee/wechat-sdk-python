# Generated from src/miniapp/api/weixin_express/freight.py by tools/generate_aio_api.py.
"""小程序微信物流运费接口."""

from typing import List, Optional

from ....core.request import JSON, renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.weixin_express.freight import (
    InsuranceFreightApplyPayRequest,
    InsuranceFreightApplyPayResponse,
    InsuranceFreightClaimRequest,
    InsuranceFreightClaimResponse,
    InsuranceFreightCreateChargeIdRequest,
    InsuranceFreightCreateChargeIdResponse,
    InsuranceFreightCreateOrderRequest,
    InsuranceFreightCreateOrderResponse,
    InsuranceFreightGetOrderListRequest,
    InsuranceFreightGetOrderListResponse,
    InsuranceFreightGetPayOrderListRequest,
    InsuranceFreightGetPayOrderListResponse,
    InsuranceFreightGetSummaryRequest,
    InsuranceFreightGetSummaryResponse,
    InsuranceFreightQueryOpenResponse,
    InsuranceFreightUpdateNotifyFundsRequest,
    StatusResponse,
)
from .._base import MiniAppAPI


class FreightAPI(MiniAppAPI):
    """小程序微信物流运费接口."""

    @validate_request
    async def insurance_freight_apply_pay(
        self, order_id: int
    ) -> InsuranceFreightApplyPayResponse:
        """接口英文名：insurance_freight_applypay.

        该接口用于申请支付。

        Args:
            order_id (int): 充值订单id，与申请充值订单号保持一致，js等语言防止精度错误传string。

        Returns:
            InsuranceFreightApplyPayResponse: pay_url 表示充值链接。

        Notes:
            适用账号：小程序。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_applypay.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_applypay.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/insurance_freight/applypay",
            json=InsuranceFreightApplyPayRequest(order_id=order_id).to_payload(),
            result_processor=response_parser(InsuranceFreightApplyPayResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def insurance_freight_claim(
        self, open_id: str, order_no: str, refund_delivery_no: str, refund_company: str
    ) -> InsuranceFreightClaimResponse:
        """接口英文名：insurance_freight_claim.

        该接口用于无忧退理赔。

        Args:
            open_id (str): 买家openid，与投保保持一致。
            order_no (str): 微信支付单号，与投保保持一致。
            refund_delivery_no (str): 退款运单号，理赔退款运单号唯一。
            refund_company (str): 退款快递公司。

        Returns:
            InsuranceFreightClaimResponse: 包含 report_no、is_home_pick_up。

        Notes:
            适用账号：小程序。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_claim.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_claim.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/insurance_freight/claim",
            json=InsuranceFreightClaimRequest(
                openid=open_id,
                order_no=order_no,
                refund_delivery_no=refund_delivery_no,
                refund_company=refund_company,
            ).to_payload(),
            result_processor=response_parser(InsuranceFreightClaimResponse),
        )

    @validate_request
    async def insurance_freight_create_charge_id(
        self, quota: int
    ) -> InsuranceFreightCreateChargeIdResponse:
        """接口英文名：insurance_freight_createchargeid.

        该接口用于申请充值订单号。

        Args:
            quota (int): 充值金额，单位：分。

        Returns:
            InsuranceFreightCreateChargeIdResponse: order_id 表示充值订单id。

        Notes:
            适用账号：小程序。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_createchargeid.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_createchargeid.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/insurance_freight/createchargeid",
            json=InsuranceFreightCreateChargeIdRequest(quota=quota).to_payload(),
            result_processor=response_parser(InsuranceFreightCreateChargeIdResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def insurance_freight_create_order(
        self,
        open_id: str,
        order_no: str,
        pay_time: int,
        pay_amount: int,
        delivery_no: str,
        delivery_place: JSON,
        receipt_place: JSON,
        product_info: JSON,
    ) -> InsuranceFreightCreateOrderResponse:
        """接口英文名：insurance_freight_createorder.

        该接口用于发货时投保。

        Args:
            open_id (str): 买家openid，必须和理赔openid一致。
            order_no (str): 微信支付单号，一个微信支付单号只能投保一次。
            pay_time (int): 微信支付时间，秒级时间戳，时间误差3天内。
            pay_amount (int): 微信支付金额（单位：分）。
            delivery_no (str): 发货运单号。
            delivery_place (JSON): 发货地址。

                - province（str，省）
                - city（str，市）
                - county（str，区）
                - address（str，详细地址）
            receipt_place (JSON): 收货地址对象，必填 province（省）、city（市）、county（区县）和 address（详细地址），均为字符串。
            product_info (JSON): 投保订单信息，用于微信下发投保和理赔通知给用户，用户点击可查看投保订单，点击订单可跳回商家小程序。

                - order_path（str，投保订单在商家小程序的path）
                - goods_list（对象列表，投保商品list，一个元素为对象的数组）

        Returns:
            InsuranceFreightCreateOrderResponse: 包含 policy_no、insurance_end_date、estimate_amount、premium。

        Notes:
            适用账号：小程序。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_createorder.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_createorder.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/insurance_freight/createorder",
            json=InsuranceFreightCreateOrderRequest(
                openid=open_id,
                order_no=order_no,
                pay_time=pay_time,
                pay_amount=pay_amount,
                delivery_no=delivery_no,
                delivery_place=delivery_place,
                receipt_place=receipt_place,
                product_info=product_info,
            ).to_payload(),
            result_processor=response_parser(InsuranceFreightCreateOrderResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def insurance_freight_get_order_list(
        self,
        *,
        open_id: Optional[str] = None,
        order_no: Optional[str] = None,
        policy_no: Optional[str] = None,
        report_no: Optional[str] = None,
        delivery_no: Optional[str] = None,
        refund_delivery_no: Optional[str] = None,
        begin_time: Optional[int] = None,
        end_time: Optional[int] = None,
        status_list: Optional[List[int]] = None,
        offset: Optional[int] = None,
        limit: Optional[int] = 100,
        sort_direct: Optional[int] = None,
    ) -> InsuranceFreightGetOrderListResponse:
        """接口英文名：insurance_freight_getorderlist.

        该接口用于拉取保单信息。

        Args:
            open_id (Optional[str]): 买家openid，与投保理赔保持一致。
            order_no (Optional[str]): 微信支付单号，与投保理赔保持一致。
            policy_no (Optional[str]): 保单号。
            report_no (Optional[str]): 理赔报案号。
            delivery_no (Optional[str]): 发货运单号。
            refund_delivery_no (Optional[str]): 退款运单号。
            begin_time (Optional[int]): 查询开始时间，秒级时间戳。
            end_time (Optional[int]): 查询结束时间，秒级时间戳。
            status_list (Optional[List[int]]): 保单状态。
            offset (Optional[int]): 分页offset。
            limit (Optional[int]): 分页limit（默认为100，最大为100）。
            sort_direct (Optional[int]): 排序方式。

        Returns:
            InsuranceFreightGetOrderListResponse: 包含 total、list。

        Notes:
            适用账号：小程序。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_getorderlist.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_getorderlist.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/insurance_freight/getorderlist",
            json=InsuranceFreightGetOrderListRequest(
                openid=open_id,
                order_no=order_no,
                policy_no=policy_no,
                report_no=report_no,
                delivery_no=delivery_no,
                refund_delivery_no=refund_delivery_no,
                begin_time=begin_time,
                end_time=end_time,
                status_list=status_list,
                offset=offset,
                limit=limit,
                sort_direct=sort_direct,
            ).to_payload(),
            result_processor=response_parser(InsuranceFreightGetOrderListResponse),
        )

    @validate_request
    async def insurance_freight_get_pay_order_list(
        self,
        status_list: List[int],
        *,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> InsuranceFreightGetPayOrderListResponse:
        """接口英文名：insurance_freight_getpayorderlist.

        该接口用于拉取充值订单信息。

        Args:
            status_list (List[int]): 订单状态。
            offset (Optional[int]): 分页offset。
            limit (Optional[int]): 分页limit。

        Returns:
            InsuranceFreightGetPayOrderListResponse: 包含 total、list。

        Notes:
            适用账号：小程序。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_getpayorderlist.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_getpayorderlist.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/insurance_freight/getpayorderlist",
            json=InsuranceFreightGetPayOrderListRequest(
                status_list=status_list, offset=offset, limit=limit
            ).to_payload(),
            result_processor=response_parser(InsuranceFreightGetPayOrderListResponse),
        )

    @validate_request
    async def insurance_freight_get_summary(
        self, begin_time: int, end_time: int
    ) -> InsuranceFreightGetSummaryResponse:
        """接口英文名：insurance_freight_getsummary.

        该接口用于拉取理赔摘要。

        Args:
            begin_time (int): 查询开始时间。
            end_time (int): 查询结束时间戳，秒级时间戳。

        Returns:
            InsuranceFreightGetSummaryResponse: 包含 total、claim_num、claim_succ_num、premium 等字段。

        Notes:
            适用账号：小程序。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_getsummary.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_getsummary.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/insurance_freight/getsummary",
            json=InsuranceFreightGetSummaryRequest(
                begin_time=begin_time, end_time=end_time
            ).to_payload(),
            result_processor=response_parser(InsuranceFreightGetSummaryResponse),
        )

    @validate_request
    async def insurance_freight_open(self) -> StatusResponse:
        """接口英文名：insurance_freight_open.

        该接口用于开通无忧退货。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：小程序。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_open.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_open.md
        """
        return await self._arequest(
            "GET",
            "/wxa/business/insurance_freight/open",
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def insurance_freight_query_open(
        self,
    ) -> InsuranceFreightQueryOpenResponse:
        """接口英文名：insurance_freight_query_open.

        该接口用于查询开通状态。

        Returns:
            InsuranceFreightQueryOpenResponse: is_open 表示是否开通。

        Notes:
            适用账号：小程序。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_query_open.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_query_open.md
        """
        return await self._arequest(
            "GET",
            "/wxa/business/insurance_freight/query_open",
            result_processor=response_parser(InsuranceFreightQueryOpenResponse),
        )

    @validate_request
    async def insurance_freight_refund(self) -> StatusResponse:
        """接口英文名：insurance_freight_refund.

        该接口用于充值保费退款。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：小程序。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_refund.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_refund.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/insurance_freight/refund",
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def insurance_freight_update_notify_funds(
        self, notify_funds: int
    ) -> StatusResponse:
        """接口英文名：insurance_freight_update_notify_funds.

        该接口用于设置保费告警余额。

        Args:
            notify_funds (int): 通知金额，单位为分。填 0 表示关闭金额通知。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：小程序。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_update_notify_funds.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_update_notify_funds.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/insurance_freight/update_notify_funds",
            json=InsuranceFreightUpdateNotifyFundsRequest(
                notify_funds=notify_funds
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
