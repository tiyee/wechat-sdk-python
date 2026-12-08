# Generated from src/miniapp/api/order_shipping.py by tools/generate_aio_api.py.
from typing import List, Optional

from ...core.request import JSON, renamed_keywords, validate_request
from ...core.responses import response_parser
from ..models.order_shipping import (
    FamousBrandApplyRequest,
    GetFamousBrandApplyStatusResponse,
    GetOrderListRequest,
    GetOrderListResponse,
    GetOrderRequest,
    GetOrderResponse,
    IsTradeManagedRequest,
    IsTradeManagedResponse,
    IsTradeManagementConfirmationCompletedRequest,
    IsTradeManagementConfirmationCompletedResponse,
    NotifyConfirmReceiveRequest,
    OpSpecialOrderRequest,
    SetMsgJumpPathRequest,
    SetWxaTradeTypeCgiRequest,
    StatusResponse,
    UploadCombinedShippingInfoRequest,
    UploadShippingInfoRequest,
)
from ._base import MiniAppAPI


class OrderShippingAPI(MiniAppAPI):
    @renamed_keywords(Application="application")
    @validate_request
    async def famous_brand_apply(self, application: JSON) -> StatusResponse:
        """接口英文名：famousBrandApply

        该接口用于品牌申请。

        :param application: 申请品牌信息。

            - apply_for（数值，品牌申请类型枚举值）
            - audit_info（对象，申请品牌信息，当申请类型为知名品牌时必填）

        :type application: JSON
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_famousbrandapply.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_famousbrandapply.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/famousbrand/apply",
            json=FamousBrandApplyRequest(Application=application).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_famous_brand_apply_status(
        self,
    ) -> GetFamousBrandApplyStatusResponse:
        """接口英文名：getFamousBrandApplyStatus

        该接口用于小程序品牌申请状态查询。

        :returns: GetFamousBrandApplyStatusResponse 对象，包含 progress、application。
        :rtype: GetFamousBrandApplyStatusResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_getfamousbrandapplystatus.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_getfamousbrandapplystatus.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/famousbrand/get_status",
            result_processor=response_parser(GetFamousBrandApplyStatusResponse),
        )

    @validate_request
    async def get_order(
        self,
        *,
        transaction_id: Optional[str] = None,
        merchant_id: Optional[str] = None,
        sub_merchant_id: Optional[str] = None,
        merchant_trade_no: Optional[str] = None,
    ) -> GetOrderResponse:
        """接口英文名：getOrder

        该接口用于查询订单发货状态。

        :param transaction_id: 原支付交易对应的微信订单号。
        :type transaction_id: Optional[str]
        :param merchant_id: 支付下单商户的商户号，由微信支付生成并下发。
        :type merchant_id: Optional[str]
        :param sub_merchant_id: 二级商户号。
        :type sub_merchant_id: Optional[str]
        :param merchant_trade_no: 商户系统内部订单号，只能是数字、大小写字母INLINECODE_2且在同一个商户号下唯一。
        :type merchant_trade_no: Optional[str]
        :returns: GetOrderResponse 对象中的 order 表示支付单信息。
        :rtype: GetOrderResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_getorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_getorder.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/order/get_order",
            json=GetOrderRequest(
                transaction_id=transaction_id,
                merchant_id=merchant_id,
                sub_merchant_id=sub_merchant_id,
                merchant_trade_no=merchant_trade_no,
            ).to_payload(),
            result_processor=response_parser(GetOrderResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def get_order_list(
        self,
        *,
        pay_time_range: Optional[JSON] = None,
        order_state: Optional[int] = None,
        open_id: Optional[str] = None,
        last_index: Optional[str] = None,
        page_size: Optional[int] = 100,
    ) -> GetOrderListResponse:
        """接口英文名：getOrderList

        该接口用于查询订单列表。

        :param pay_time_range: 支付时间所属范围。

            - begin_time（数值，起始时间，时间戳形式，不填则视为从0开始）

        :type pay_time_range: Optional[JSON]
        :param order_state: 订单状态枚举：(1) 待发货。
        :type order_state: Optional[int]
        :param open_id: 支付者openid。
        :type open_id: Optional[str]
        :param last_index: 翻页时使用，获取第一页时不用传入，如果查询结果中 has_more 字段为 true，则传入该次查询结果中返回的 last_index 字段可获取下一页。
        :type last_index: Optional[str]
        :param page_size: 翻页时使用，返回列表的长度，默认为100。
        :type page_size: Optional[int]
        :returns: GetOrderListResponse 对象，包含 last_index、has_more、order_list。
        :rtype: GetOrderListResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_getorderlist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_getorderlist.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/order/get_order_list",
            json=GetOrderListRequest(
                pay_time_range=pay_time_range,
                order_state=order_state,
                openid=open_id,
                last_index=last_index,
                page_size=page_size,
            ).to_payload(),
            result_processor=response_parser(GetOrderListResponse),
        )

    @renamed_keywords(appid="app_id")
    @validate_request
    async def is_trade_managed(
        self, app_id: Optional[str] = None
    ) -> IsTradeManagedResponse:
        """接口英文名：isTradeManaged

        该接口用于查询小程序是否已开通发货信息管理服务。

        :param app_id: 待查询小程序的 appid，非服务商调用时仅能查询本账号。
        :type app_id: Optional[str]
        :returns: IsTradeManagedResponse 对象中的 is_trade_managed 表示是否已开通小程序发货信息管理服务。
        :rtype: IsTradeManagedResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_istrademanaged.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_istrademanaged.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/order/is_trade_managed",
            json=IsTradeManagedRequest(
                appid=app_id
                if app_id is not None
                else self.client._require_credential("app_id")
            ).to_payload(),
            result_processor=response_parser(IsTradeManagedResponse),
        )

    @renamed_keywords(appid="app_id")
    @validate_request
    async def is_trade_management_confirmation_completed(
        self, app_id: Optional[str] = None
    ) -> IsTradeManagementConfirmationCompletedResponse:
        """接口英文名：isTradeManagementConfirmationCompleted

        该接口用于查询小程序是否已完成交易结算管理确认。

        :param app_id: 待查询小程序的 appid，非服务商调用时仅能查询本账号。
        :type app_id: Optional[str]
        :returns: IsTradeManagementConfirmationCompletedResponse 对象中的 completed 表示是否已完成交易结算管理确认。
        :rtype: IsTradeManagementConfirmationCompletedResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_istrademanagementconfirmationcompleted.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_istrademanagementconfirmationcompleted.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/order/is_trade_management_confirmation_completed",
            json=IsTradeManagementConfirmationCompletedRequest(
                appid=app_id
                if app_id is not None
                else self.client._require_credential("app_id")
            ).to_payload(),
            result_processor=response_parser(
                IsTradeManagementConfirmationCompletedResponse
            ),
        )

    @validate_request
    async def notify_confirm_receive(
        self,
        received_time: int,
        *,
        transaction_id: Optional[str] = None,
        merchant_id: Optional[str] = None,
        sub_merchant_id: Optional[str] = None,
        merchant_trade_no: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：notifyConfirmReceive

        该接口用于确认收货提醒。

        :param received_time: 快递签收时间，时间戳形式。
        :type received_time: int
        :param transaction_id: 原支付交易对应的微信订单号。
        :type transaction_id: Optional[str]
        :param merchant_id: 支付下单商户的商户号，由微信支付生成并下发。
        :type merchant_id: Optional[str]
        :param sub_merchant_id: 二级商户号。
        :type sub_merchant_id: Optional[str]
        :param merchant_trade_no: 商户系统内部订单号，只能是数字、大小写字母INLINECODE_2且在同一个商户号下唯一。
        :type merchant_trade_no: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_notifyconfirmreceive.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_notifyconfirmreceive.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/order/notify_confirm_receive",
            json=NotifyConfirmReceiveRequest(
                transaction_id=transaction_id,
                merchant_id=merchant_id,
                sub_merchant_id=sub_merchant_id,
                merchant_trade_no=merchant_trade_no,
                received_time=received_time,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(type="order_type")
    @validate_request
    async def op_special_order(
        self,
        order_id: str,
        order_type: int,
        *,
        delay_to: Optional[int] = None,
    ) -> StatusResponse:
        """接口英文名：opspecialorder

        该接口用于特殊发货报备。

        :param order_id: 需要特殊发货报备的订单号，可传入微信支付单号或商户单号。
        :type order_id: str
        :param order_type: 特殊发货报备类型，1为预售商品订单，2为测试订单。
        :type order_type: int
        :param delay_to: 预计发货时间的unix时间戳，type为1时必填，type为2可省略。
        :type delay_to: Optional[int]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_opspecialorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_opspecialorder.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/order/opspecialorder",
            json=OpSpecialOrderRequest(
                order_id=order_id, type=order_type, delay_to=delay_to
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def set_msg_jump_path(self, path: str) -> StatusResponse:
        """接口英文名：setMsgJumPpath

        该接口用于消息跳转路径设置。

        :param path: 商户自定义跳转路径。
        :type path: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_setmsgjumppath.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_setmsgjumppath.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/order/set_msg_jump_path",
            json=SetMsgJumpPathRequest(path=path).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def set_wxa_trade_type_cgi(
        self, trade_type: int, material_list: List[JSON], reason: str
    ) -> StatusResponse:
        """接口英文名：setwxatradetypecgi

        该接口用于小程序交易类型变更申请。

        :param trade_type: 申请变更后的目标交易类型。
        :type trade_type: int
        :param material_list: 申请材料列表，最多10个，其中视频最多3个。
            每个元素使用以下字段。

            - type（数值）
            - media_id（str）

        :type material_list: List[JSON]
        :param reason: 申请理由。
        :type reason: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_setwxatradetypecgi.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_setwxatradetypecgi.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/order/setwxatradetypecgi",
            json=SetWxaTradeTypeCgiRequest(
                trade_type=trade_type, material_list=material_list, reason=reason
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def upload_combined_shipping_info(
        self,
        order_key: JSON,
        upload_time: str,
        payer: JSON,
        *,
        sub_orders: Optional[List[JSON]] = None,
    ) -> StatusResponse:
        """接口英文名：uploadCombinedShippingInfo

        该接口用于发货信息合单录入。

        :param order_key: 合单订单，需要上传物流详情的合单订单，根据订单类型二选一。

            - order_number_type（数值，订单单号类型，用于确认需要上传详情的订单）
            - transaction_id（str，原支付交易对应的微信订单号）
            - mchid（str，支付下单商户的商户号，由微信支付生成并下发）
            - out_trade_no（str）

        :type order_key: JSON
        :param upload_time: 上传时间，用于标识请求的先后顺序 示例值: INLINECODE_2。
        :type upload_time: str
        :param payer: 支付者，支付者信息。

            - openid（str，用户标识，用户在小程序appid下的唯一标识）

        :type payer: JSON
        :param sub_orders: 子单物流详情。
            每个元素使用以下字段。

            - order_key（对象，需要上传物流详情的子单订单，订单类型与合单订单保持一致）
            - logistics_type（数值）
            - delivery_mode（数值）
            - is_all_delivered（bool）
            - shipping_list（对象列表）

        :type sub_orders: Optional[List[JSON]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_uploadcombinedshippinginfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_uploadcombinedshippinginfo.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/order/upload_combined_shipping_info",
            json=UploadCombinedShippingInfoRequest(
                order_key=order_key,
                sub_orders=sub_orders,
                upload_time=upload_time,
                payer=payer,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def upload_shipping_info(
        self,
        order_key: JSON,
        logistics_type: int,
        delivery_mode: int,
        shipping_list: List[JSON],
        upload_time: str,
        payer: JSON,
        *,
        is_all_delivered: Optional[bool] = None,
    ) -> StatusResponse:
        """接口英文名：uploadShippingInfo

        该接口用于发货信息录入。

        :param order_key: 订单，需要上传物流信息的订单。

            - order_number_type（数值，订单单号类型，用于确认需要上传详情的订单）
            - transaction_id（str，原支付交易对应的微信订单号）
            - mchid（str，支付下单商户的商户号，由微信支付生成并下发）
            - out_trade_no（str）

        :type order_key: JSON
        :param logistics_type: 物流模式，发货方式枚举值：1、实体物流配送采用快递公司进行实体物流配送形式 2、同城配送 3、虚拟商品，虚拟商品，例如话费充值，点卡等，无实体配送形式 4、用户自提。
        :type logistics_type: int
        :param delivery_mode: 发货模式，发货模式枚举值：1、UNIFIED_DELIVERY（统一发货）2、SPLIT_DELIVERY（分拆发货）。
        :type delivery_mode: int
        :param shipping_list: 物流信息列表，发货物流单列表，支持统一发货（单个物流单）和分拆发货（多个物流单）两种模式，多重性: [1, 15]。
            每个元素使用以下字段。

            - tracking_no（str）
            - express_company（str）
            - item_desc（str）
            - contact（对象，联系方式，当发货的物流公司为顺丰时，联系方式为必填，收件人或寄件人联系方式二选一）

        :type shipping_list: List[JSON]
        :param upload_time: 上传时间，用于标识请求的先后顺序 示例值: INLINECODE_2。
        :type upload_time: str
        :param payer: 支付者，支付者信息。

            - openid（str，用户标识，用户在小程序appid下的唯一标识）

        :type payer: JSON
        :param is_all_delivered: 分拆发货模式时必填，用于标识分拆发货模式下是否已全部发货完成，只有全部发货完成的情况下才会向用户推送发货完成通知。
        :type is_all_delivered: Optional[bool]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_uploadshippinginfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/order_shipping/api_uploadshippinginfo.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/order/upload_shipping_info",
            json=UploadShippingInfoRequest(
                order_key=order_key,
                logistics_type=logistics_type,
                delivery_mode=delivery_mode,
                is_all_delivered=is_all_delivered,
                shipping_list=shipping_list,
                upload_time=upload_time,
                payer=payer,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
