from typing import List, Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.weixin_express.freight import (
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


class FreightAPI(MiniAppAPI):
    @validate_request
    def insurance_freight_applypay(
        self, order_id: int
    ) -> AccountResponse[InsuranceFreightApplyPayResponse]:
        """接口英文名：insurance_freight_applypay

        该接口用于申请支付。

        :param order_id: 充值订单id，与申请充值订单号保持一致，js等语言防止精度错误传string。
        :type order_id: int
        :returns: InsuranceFreightApplyPayResponse 对象中的 pay_url 表示充值链接。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[InsuranceFreightApplyPayResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_applypay.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_applypay.md
        """
        return self._request(
            "POST",
            "/wxa/business/insurance_freight/applypay",
            json=InsuranceFreightApplyPayRequest(order_id=order_id).to_payload(),
            result_processor=account_response_parser(InsuranceFreightApplyPayResponse),
        )

    @validate_request
    def insurance_freight_claim(
        self, openid: str, order_no: str, refund_delivery_no: str, refund_company: str
    ) -> AccountResponse[InsuranceFreightClaimResponse]:
        """接口英文名：insurance_freight_claim

        该接口用于无忧退理赔。

        :param openid: 买家openid，与投保保持一致。
        :type openid: str
        :param order_no: 微信支付单号，与投保保持一致。
        :type order_no: str
        :param refund_delivery_no: 退款运单号，理赔退款运单号唯一。
        :type refund_delivery_no: str
        :param refund_company: 退款快递公司。
        :type refund_company: str
        :returns: InsuranceFreightClaimResponse 对象，包含 report_no、is_home_pick_up。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[InsuranceFreightClaimResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_claim.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_claim.md
        """
        return self._request(
            "POST",
            "/wxa/business/insurance_freight/claim",
            json=InsuranceFreightClaimRequest(
                openid=openid,
                order_no=order_no,
                refund_delivery_no=refund_delivery_no,
                refund_company=refund_company,
            ).to_payload(),
            result_processor=account_response_parser(InsuranceFreightClaimResponse),
        )

    @validate_request
    def insurance_freight_createchargeid(
        self, quota: int
    ) -> AccountResponse[InsuranceFreightCreateChargeIdResponse]:
        """接口英文名：insurance_freight_createchargeid

        该接口用于申请充值订单号。

        :param quota: 充值金额，单位：分。
        :type quota: int
        :returns: InsuranceFreightCreateChargeIdResponse 对象中的 order_id 表示充值订单id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[InsuranceFreightCreateChargeIdResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_createchargeid.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_createchargeid.md
        """
        return self._request(
            "POST",
            "/wxa/business/insurance_freight/createchargeid",
            json=InsuranceFreightCreateChargeIdRequest(quota=quota).to_payload(),
            result_processor=account_response_parser(
                InsuranceFreightCreateChargeIdResponse
            ),
        )

    @validate_request
    def insurance_freight_createorder(
        self,
        openid: str,
        order_no: str,
        pay_time: int,
        pay_amount: int,
        delivery_no: str,
        delivery_place: JSON,
        receipt_place: JSON,
        product_info: JSON,
    ) -> AccountResponse[InsuranceFreightCreateOrderResponse]:
        """接口英文名：insurance_freight_createorder

        该接口用于发货时投保。

        :param openid: 买家openid，必须和理赔openid一致。
        :type openid: str
        :param order_no: 微信支付单号，一个微信支付单号只能投保一次。
        :type order_no: str
        :param pay_time: 微信支付时间，秒级时间戳，时间误差3天内。
        :type pay_time: int
        :param pay_amount: 微信支付金额（单位：分）。
        :type pay_amount: int
        :param delivery_no: 发货运单号。
        :type delivery_no: str
        :param delivery_place: 发货地址。

            - province（str，省）
            - city（str，市）
            - county（str，区）
            - address（str，详细地址）

        :type delivery_place: JSON
        :param receipt_place: 收货地址对象，必填 province（省）、city（市）、county（区县）和 address（详细地址），均为字符串。
        :type receipt_place: JSON
        :param product_info: 投保订单信息，用于微信下发投保和理赔通知给用户，用户点击可查看投保订单，点击订单可跳回商家小程序。

            - order_path（str，投保订单在商家小程序的path）
            - goods_list（对象列表，投保商品list，一个元素为对象的数组）

        :type product_info: JSON
        :returns: InsuranceFreightCreateOrderResponse 对象，包含 policy_no、insurance_end_date、estimate_amount、premium。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[InsuranceFreightCreateOrderResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_createorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_createorder.md
        """
        return self._request(
            "POST",
            "/wxa/business/insurance_freight/createorder",
            json=InsuranceFreightCreateOrderRequest(
                openid=openid,
                order_no=order_no,
                pay_time=pay_time,
                pay_amount=pay_amount,
                delivery_no=delivery_no,
                delivery_place=delivery_place,
                receipt_place=receipt_place,
                product_info=product_info,
            ).to_payload(),
            result_processor=account_response_parser(
                InsuranceFreightCreateOrderResponse
            ),
        )

    @validate_request
    def insurance_freight_getorderlist(
        self,
        *,
        openid: Optional[str] = None,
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
    ) -> AccountResponse[InsuranceFreightGetOrderListResponse]:
        """接口英文名：insurance_freight_getorderlist

        该接口用于拉取保单信息。

        :param openid: 买家openid，与投保理赔保持一致。
        :type openid: Optional[str]
        :param order_no: 微信支付单号，与投保理赔保持一致。
        :type order_no: Optional[str]
        :param policy_no: 保单号。
        :type policy_no: Optional[str]
        :param report_no: 理赔报案号。
        :type report_no: Optional[str]
        :param delivery_no: 发货运单号。
        :type delivery_no: Optional[str]
        :param refund_delivery_no: 退款运单号。
        :type refund_delivery_no: Optional[str]
        :param begin_time: 查询开始时间，秒级时间戳。
        :type begin_time: Optional[int]
        :param end_time: 查询结束时间，秒级时间戳。
        :type end_time: Optional[int]
        :param status_list: 保单状态。
        :type status_list: Optional[List[int]]
        :param offset: 分页offset。
        :type offset: Optional[int]
        :param limit: 分页limit（默认为100，最大为100）。
        :type limit: Optional[int]
        :param sort_direct: 排序方式。
        :type sort_direct: Optional[int]
        :returns: InsuranceFreightGetOrderListResponse 对象，包含 total、list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[InsuranceFreightGetOrderListResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_getorderlist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_getorderlist.md
        """
        return self._request(
            "POST",
            "/wxa/business/insurance_freight/getorderlist",
            json=InsuranceFreightGetOrderListRequest(
                openid=openid,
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
            result_processor=account_response_parser(
                InsuranceFreightGetOrderListResponse
            ),
        )

    @validate_request
    def insurance_freight_getpayorderlist(
        self,
        status_list: List[int],
        *,
        offset: Optional[int] = None,
        limit: Optional[int] = None,
    ) -> AccountResponse[InsuranceFreightGetPayOrderListResponse]:
        """接口英文名：insurance_freight_getpayorderlist

        该接口用于拉取充值订单信息。

        :param status_list: 订单状态。
        :type status_list: List[int]
        :param offset: 分页offset。
        :type offset: Optional[int]
        :param limit: 分页limit。
        :type limit: Optional[int]
        :returns: InsuranceFreightGetPayOrderListResponse 对象，包含 total、list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[InsuranceFreightGetPayOrderListResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_getpayorderlist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_getpayorderlist.md
        """
        return self._request(
            "POST",
            "/wxa/business/insurance_freight/getpayorderlist",
            json=InsuranceFreightGetPayOrderListRequest(
                status_list=status_list, offset=offset, limit=limit
            ).to_payload(),
            result_processor=account_response_parser(
                InsuranceFreightGetPayOrderListResponse
            ),
        )

    @validate_request
    def insurance_freight_getsummary(
        self, begin_time: int, end_time: int
    ) -> AccountResponse[InsuranceFreightGetSummaryResponse]:
        """接口英文名：insurance_freight_getsummary

        该接口用于拉取理赔摘要。

        :param begin_time: 查询开始时间。
        :type begin_time: int
        :param end_time: 查询结束时间戳，秒级时间戳。
        :type end_time: int
        :returns: InsuranceFreightGetSummaryResponse 对象，包含 total、claim_num、claim_succ_num、premium 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[InsuranceFreightGetSummaryResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_getsummary.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_getsummary.md
        """
        return self._request(
            "POST",
            "/wxa/business/insurance_freight/getsummary",
            json=InsuranceFreightGetSummaryRequest(
                begin_time=begin_time, end_time=end_time
            ).to_payload(),
            result_processor=account_response_parser(
                InsuranceFreightGetSummaryResponse
            ),
        )

    @validate_request
    def insurance_freight_open(self) -> StatusResponse:
        """接口英文名：insurance_freight_open

        该接口用于开通无忧退货。

        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_open.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_open.md
        """
        return self._request(
            "GET",
            "/wxa/business/insurance_freight/open",
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def insurance_freight_query_open(
        self,
    ) -> AccountResponse[InsuranceFreightQueryOpenResponse]:
        """接口英文名：insurance_freight_query_open

        该接口用于查询开通状态。

        :returns: InsuranceFreightQueryOpenResponse 对象中的 is_open 表示是否开通。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[InsuranceFreightQueryOpenResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_query_open.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_query_open.md
        """
        return self._request(
            "GET",
            "/wxa/business/insurance_freight/query_open",
            result_processor=account_response_parser(InsuranceFreightQueryOpenResponse),
        )

    @validate_request
    def insurance_freight_refund(self) -> StatusResponse:
        """接口英文名：insurance_freight_refund

        该接口用于充值保费退款。

        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_refund.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_refund.md
        """
        return self._request(
            "POST",
            "/wxa/business/insurance_freight/refund",
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def insurance_freight_update_notify_funds(
        self, notify_funds: int
    ) -> StatusResponse:
        """接口英文名：insurance_freight_update_notify_funds

        该接口用于设置保费告警余额。

        :param notify_funds: 通知金额，单位为分。填 0 表示关闭金额通知。
        :type notify_funds: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_update_notify_funds.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/freight/api_insurance_freight_update_notify_funds.md
        """
        return self._request(
            "POST",
            "/wxa/business/insurance_freight/update_notify_funds",
            json=InsuranceFreightUpdateNotifyFundsRequest(
                notify_funds=notify_funds
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
