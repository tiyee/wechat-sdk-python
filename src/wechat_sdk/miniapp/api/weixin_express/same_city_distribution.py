from typing import Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.weixin_express.same_city_distribution import (
    IntracityAddOrderRequest,
    IntracityAddOrderResponse,
    IntracityBalanceQueryRequest,
    IntracityBalanceQueryResponse,
    IntracityCancelOrderRequest,
    IntracityCancelOrderResponse,
    IntracityCreateStoreRequest,
    IntracityCreateStoreResponse,
    IntracityGetCityRequest,
    IntracityGetCityResponse,
    IntracityGetPayModeRequest,
    IntracityGetPayModeResponse,
    IntracityMocknotifyRequest,
    IntracityPreaddorderRequest,
    IntracityQueryFlowRequest,
    IntracityQueryFlowResponse,
    IntracityQueryOrderRequest,
    IntracityQueryOrderResponse,
    IntracityQueryStoreRequest,
    IntracityQueryStoreResponse,
    IntracitySetpaymodeRequest,
    IntracityStoreChargeRequest,
    IntracityStoreChargeResponse,
    IntracityStoreRefundRequest,
    IntracityStoreRefundResponse,
    IntracityUpdatestoreRequest,
    StatusResponse,
)


class SameCityDistributionAPI(MiniAppAPI):
    @validate_request
    def intracity_addorder(
        self,
        wx_store_id: str,
        store_order_id: str,
        user_openid: str,
        user_lng: int,
        user_lat: int,
        user_address: str,
        user_name: str,
        user_phone: str,
        order_detail_path: str,
        *,
        order_seq: Optional[str] = None,
        verify_code_type: Optional[str] = None,
        callback_url: Optional[str] = None,
        use_sandbox: Optional[int] = None,
        cargo: Optional[JSON] = None,
    ) -> AccountResponse[IntracityAddOrderResponse]:
        """接口英文名：intracity_addorder

        该接口用于创建配送单。

        :param wx_store_id: 微信门店编号。
        :type wx_store_id: str
        :param store_order_id: 门店订单编号。
        :type store_order_id: str
        :param user_openid: 收货用户openid。
        :type user_openid: str
        :param user_lng: 收货用户地址经度。
        :type user_lng: int
        :param user_lat: 收货用户地址维度。
        :type user_lat: int
        :param user_address: 收货用户详细地址。
        :type user_address: str
        :param user_name: 收货用户姓名。
        :type user_name: str
        :param user_phone: 收货用户电话。
        :type user_phone: str
        :param order_detail_path: 跳转商家订单页面路径。
        :type order_detail_path: str
        :param order_seq: 订单序号。
        :type order_seq: Optional[str]
        :param verify_code_type: 验证码类型。
        :type verify_code_type: Optional[str]
        :param callback_url: 订单状态回调地址。
        :type callback_url: Optional[str]
        :param use_sandbox: 1:使用沙箱环境; 使用测试沙箱环境，不需要充值运费就可以生成测试订单。
        :type use_sandbox: Optional[int]
        :param cargo: 商品信息。

            - cargo_name（str，商品名称）
            - cargo_weight（数值）
            - cargo_price（数值）
            - cargo_type（数值，商品类型，详情见其他说明物品类型列表）
            - cargo_num（数值，商品数量）
            - item_list（对象，物品列表，物品的图片和名称等）

        :type cargo: Optional[JSON]
        :returns: IntracityAddOrderResponse 对象，包含 wx_store_id、wx_order_id、store_order_id、service_trans_id 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[IntracityAddOrderResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_addorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_addorder.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/intracity/addorder",
            json=IntracityAddOrderRequest(
                wx_store_id=wx_store_id,
                store_order_id=store_order_id,
                user_openid=user_openid,
                user_lng=user_lng,
                user_lat=user_lat,
                user_address=user_address,
                user_name=user_name,
                user_phone=user_phone,
                order_seq=order_seq,
                verify_code_type=verify_code_type,
                order_detail_path=order_detail_path,
                callback_url=callback_url,
                use_sandbox=use_sandbox,
                cargo=cargo,
            ).to_payload(),
            result_processor=account_response_parser(IntracityAddOrderResponse),
        )

    @validate_request
    def intracity_apply(self) -> StatusResponse:
        """接口英文名：intracity_apply

        该接口用于开通门店权限。

        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_apply.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_apply.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/intracity/apply",
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def intracity_balancequery(
        self,
        *,
        wx_store_id: Optional[str] = None,
        service_trans_id: Optional[str] = None,
        pay_mode: Optional[str] = None,
    ) -> AccountResponse[IntracityBalanceQueryResponse]:
        """接口英文名：intracity_balancequery

        该接口用于门店余额查询。

        :param wx_store_id: 微信门店编号。
        :type wx_store_id: Optional[str]
        :param service_trans_id: 运力ID。
        :type service_trans_id: Optional[str]
        :param pay_mode: 充值/扣费主体。
        :type pay_mode: Optional[str]
        :returns: IntracityBalanceQueryResponse 对象，包含 wx_store_id、all_balance、balance_detail。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[IntracityBalanceQueryResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_balancequery.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_balancequery.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/intracity/balancequery",
            json=IntracityBalanceQueryRequest(
                wx_store_id=wx_store_id,
                service_trans_id=service_trans_id,
                pay_mode=pay_mode,
            ).to_payload(),
            result_processor=account_response_parser(IntracityBalanceQueryResponse),
        )

    @validate_request
    def intracity_cancelorder(
        self,
        cancel_reason_id: int,
        *,
        wx_store_id: Optional[str] = None,
        store_order_id: Optional[str] = None,
        wx_order_id: Optional[str] = None,
        cancel_reason: Optional[str] = None,
    ) -> AccountResponse[IntracityCancelOrderResponse]:
        """接口英文名：intracity_cancelorder

        该接口用于取消配送单。

        :param cancel_reason_id: 取消原因。
        :type cancel_reason_id: int
        :param wx_store_id: 微信门店编号.wx_store_id和store_order_id需要成对出现。
        :type wx_store_id: Optional[str]
        :param store_order_id: wx_store_id和store_order_id需要成对出现。
        :type store_order_id: Optional[str]
        :param wx_order_id: 可以单独使用wx_order_id取消订单。
        :type wx_order_id: Optional[str]
        :param cancel_reason: 取消原因描述。
        :type cancel_reason: Optional[str]
        :returns: IntracityCancelOrderResponse 对象，包含 wx_store_id、wx_order_id、store_order_id、order_status 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[IntracityCancelOrderResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_cancelorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_cancelorder.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/intracity/cancelorder",
            json=IntracityCancelOrderRequest(
                wx_store_id=wx_store_id,
                store_order_id=store_order_id,
                wx_order_id=wx_order_id,
                cancel_reason_id=cancel_reason_id,
                cancel_reason=cancel_reason,
            ).to_payload(),
            result_processor=account_response_parser(IntracityCancelOrderResponse),
        )

    @validate_request
    def intracity_createstore(
        self,
        *,
        out_store_id: Optional[str] = None,
        store_name: Optional[str] = None,
        order_pattern: Optional[int] = 1,
        service_trans_prefer: Optional[str] = None,
        address_info: Optional[JSON] = None,
    ) -> AccountResponse[IntracityCreateStoreResponse]:
        """接口英文名：intracity_createstore

        该接口用于创建门店。

        :param out_store_id: 自定义门店编号。
        :type out_store_id: Optional[str]
        :param store_name: 门店名称。
        :type store_name: Optional[str]
        :param order_pattern: 运力偏好。1：价格优先，2：运力优先, 默认价格优先。
        :type order_pattern: Optional[int]
        :param service_trans_prefer: 优先使用的运力ID。
        :type service_trans_prefer: Optional[str]
        :param address_info: 门店地址信息。

            - province（str，省/自治区/直辖市）
            - city（str，地级市）
            - area（str，县/县级市/区）
            - street（str，街道）
            - house（str，具体门牌号或详细地址）
            - lat（float，门店所在地纬度）
            - lng（float，门店所在地经度）
            - phone（str，门店联系电话）

        :type address_info: Optional[JSON]
        :returns: IntracityCreateStoreResponse 对象，包含 wx_store_id、out_store_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[IntracityCreateStoreResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_createstore.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_createstore.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/intracity/createstore",
            json=IntracityCreateStoreRequest(
                out_store_id=out_store_id,
                store_name=store_name,
                order_pattern=order_pattern,
                service_trans_prefer=service_trans_prefer,
                address_info=address_info,
            ).to_payload(),
            result_processor=account_response_parser(IntracityCreateStoreResponse),
        )

    @validate_request
    def intracity_getcity(
        self,
        *,
        service_trans_id: Optional[str] = None,
    ) -> AccountResponse[IntracityGetCityResponse]:
        """接口英文名：intracity_getcity

        该接口用于查询支持同城配送的城市。

        :param service_trans_id: 返回指定运力的支持城市信息。
        :type service_trans_id: Optional[str]
        :returns: IntracityGetCityResponse 对象中的 support_list 表示运力支持的城市信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[IntracityGetCityResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_getcity.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_getcity.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/intracity/getcity",
            json=IntracityGetCityRequest(
                service_trans_id=service_trans_id
            ).to_payload(),
            result_processor=account_response_parser(IntracityGetCityResponse),
        )

    @validate_request
    def intracity_getpaymode(self) -> AccountResponse[IntracityGetPayModeResponse]:
        """接口英文名：intracity_getpaymode

        该接口用于查询扣费主体。

        :returns: IntracityGetPayModeResponse 对象，包含 pay_mode、pay_appid、pay_component_appid。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[IntracityGetPayModeResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_getpaymode.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_getpaymode.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/intracity/getpaymode",
            json=IntracityGetPayModeRequest(
                appid=self.client._require_credential("app_id")
            ).to_payload(),
            result_processor=account_response_parser(IntracityGetPayModeResponse),
        )

    @validate_request
    def intracity_mocknotify(
        self,
        order_status: int,
        *,
        wx_order_id: Optional[str] = None,
        wx_store_id: Optional[str] = None,
        store_order_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：intracity_mocknotify

        该接口用于模拟回调接口。

        :param order_status: 订单状态，详见其他说明订单状态列表。
        :type order_status: int
        :param wx_order_id: 微信订单号，可以单独使用wx_order_id。
        :type wx_order_id: Optional[str]
        :param wx_store_id: 门店ID wx_store_id和store_order_id需要成对出现。
        :type wx_store_id: Optional[str]
        :param store_order_id: 门店订单号 wx_store_id和store_order_id需要成对出现。
        :type store_order_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_mocknotify.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_mocknotify.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/intracity/mocknotify",
            json=IntracityMocknotifyRequest(
                wx_order_id=wx_order_id,
                wx_store_id=wx_store_id,
                store_order_id=store_order_id,
                order_status=order_status,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def intracity_preaddorder(
        self,
        wx_store_id: str,
        user_name: str,
        user_phone: str,
        user_lng: int,
        user_lat: int,
        user_address: str,
        cargo_name: str,
        cargo: JSON,
        use_sandbox: int,
    ) -> StatusResponse:
        """接口英文名：intracity_preaddorder

        该接口用于查询运费。

        :param wx_store_id: 微信门店编号。
        :type wx_store_id: str
        :param user_name: 收件人姓名。
        :type user_name: str
        :param user_phone: 收件人手机号。
        :type user_phone: str
        :param user_lng: 收件用户位置经度。
        :type user_lng: int
        :param user_lat: 收件用户位置维度。
        :type user_lat: int
        :param user_address: 收件用户详细地市。
        :type user_address: str
        :param cargo_name: 商品名称。
        :type cargo_name: str
        :param cargo: 商品重量。

            - cargo_name（str，商品名称）
            - cargo_weight（数值）
            - cargo_price（数值）
            - cargo_type（数值，商品类型，详情见其他说明物品类型列表）
            - cargo_num（数值，商品数量）

        :type cargo: JSON
        :param use_sandbox: 是否使用沙箱。
        :type use_sandbox: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_preaddorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_preaddorder.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/intracity/preaddorder",
            json=IntracityPreaddorderRequest(
                wx_store_id=wx_store_id,
                user_name=user_name,
                user_phone=user_phone,
                user_lng=user_lng,
                user_lat=user_lat,
                user_address=user_address,
                cargo_name=cargo_name,
                cargo=cargo,
                use_sandbox=use_sandbox,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def intracity_queryflow(
        self,
        wx_store_id: str,
        flow_type: int,
        pay_mode: str,
        *,
        service_trans_id: Optional[str] = None,
        begin_time: Optional[int] = None,
        end_time: Optional[int] = None,
    ) -> AccountResponse[IntracityQueryFlowResponse]:
        """接口英文名：intracity_queryflow

        该接口用于门店运费流水查询。

        :param wx_store_id: 微信门店编号。
        :type wx_store_id: str
        :param flow_type: 流水类型 1:充值流水， 2:消费流水，3:退款流水。
        :type flow_type: int
        :param pay_mode: 扣费主体。
        :type pay_mode: str
        :param service_trans_id: 运力ID。
        :type service_trans_id: Optional[str]
        :param begin_time: 开始时间戳，不传默认返回最近90天的数据。
        :type begin_time: Optional[int]
        :param end_time: 结束时间戳，不传默认返回最近90天的数据。
        :type end_time: Optional[int]
        :returns: IntracityQueryFlowResponse 对象，包含 flow_list、total_pay_amt、total_refund_amt、total_deduct_amt。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[IntracityQueryFlowResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_queryflow.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_queryflow.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/intracity/queryflow",
            json=IntracityQueryFlowRequest(
                wx_store_id=wx_store_id,
                flow_type=flow_type,
                service_trans_id=service_trans_id,
                begin_time=begin_time,
                end_time=end_time,
                pay_mode=pay_mode,
            ).to_payload(),
            result_processor=account_response_parser(IntracityQueryFlowResponse),
        )

    @validate_request
    def intracity_queryorder(
        self,
        *,
        wx_store_id: Optional[str] = None,
        store_order_id: Optional[str] = None,
        wx_order_id: Optional[str] = None,
    ) -> AccountResponse[IntracityQueryOrderResponse]:
        """接口英文名：intracity_queryorder

        该接口用于查询配送单。

        :param wx_store_id: 微信门店编号.wx_store_id和store_order_id需要成对出现。
        :type wx_store_id: Optional[str]
        :param store_order_id: wx_store_id和store_order_id需要成对出现。
        :type store_order_id: Optional[str]
        :param wx_order_id: 可以单独使用wx_order_id查询。
        :type wx_order_id: Optional[str]
        :returns: IntracityQueryOrderResponse 对象，包含 wx_order_id、store_order_id、wx_store_id、order_status 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[IntracityQueryOrderResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_queryorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_queryorder.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/intracity/queryorder",
            json=IntracityQueryOrderRequest(
                wx_store_id=wx_store_id,
                store_order_id=store_order_id,
                wx_order_id=wx_order_id,
            ).to_payload(),
            result_processor=account_response_parser(IntracityQueryOrderResponse),
        )

    @validate_request
    def intracity_querystore(
        self,
        *,
        wx_store_id: Optional[str] = None,
        out_store_id: Optional[str] = None,
    ) -> AccountResponse[IntracityQueryStoreResponse]:
        """接口英文名：intracity_querystore

        该接口用于查询门店。

        :param wx_store_id: 微信门店编号。
        :type wx_store_id: Optional[str]
        :param out_store_id: 自定义门店编号。
        :type out_store_id: Optional[str]
        :returns: IntracityQueryStoreResponse 对象，包含 store_list、total。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[IntracityQueryStoreResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_querystore.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_querystore.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/intracity/querystore",
            json=IntracityQueryStoreRequest(
                wx_store_id=wx_store_id, out_store_id=out_store_id
            ).to_payload(),
            result_processor=account_response_parser(IntracityQueryStoreResponse),
        )

    @validate_request
    def intracity_setpaymode(self, pay_mode: str) -> StatusResponse:
        """接口英文名：intracity_setpaymode

        该接口用于设置扣费主体。

        :param pay_mode: 扣费主体。
        :type pay_mode: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_setpaymode.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_setpaymode.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/intracity/setpaymode",
            json=IntracitySetpaymodeRequest(
                appid=self.client._require_credential("app_id"), pay_mode=pay_mode
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def intracity_store_refund(
        self,
        service_trans_id: str,
        *,
        wx_store_id: Optional[str] = None,
        pay_mode: Optional[str] = "PAY_MODE_STORE",
    ) -> AccountResponse[IntracityStoreRefundResponse]:
        """接口英文名：intracity_store_refund

        该接口用于门店运费退款。

        :param service_trans_id: 运力ID。
        :type service_trans_id: str
        :param wx_store_id: 微信门店编号（pay_mode = PAY_MODE_STORE时必传，不传pay_mode时必传wx_store_id）。
        :type wx_store_id: Optional[str]
        :param pay_mode: 充值/扣费主体，不传pay_mode默认pay_mode=PAY_MODE_STORE。
        :type pay_mode: Optional[str]
        :returns: IntracityStoreRefundResponse 对象，包含 wx_store_id、refund_amount。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[IntracityStoreRefundResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_store_refund.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_store_refund.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/intracity/storerefund",
            json=IntracityStoreRefundRequest(
                wx_store_id=wx_store_id,
                pay_mode=pay_mode,
                service_trans_id=service_trans_id,
            ).to_payload(),
            result_processor=account_response_parser(IntracityStoreRefundResponse),
        )

    @validate_request
    def intracity_storecharge(
        self,
        service_trans_id: str,
        amount: int,
        *,
        wx_store_id: Optional[str] = None,
        pay_mode: Optional[str] = "PAY_MODE_STORE",
    ) -> AccountResponse[IntracityStoreChargeResponse]:
        """接口英文名：intracity_storecharge

        该接口用于门店运费充值。

        :param service_trans_id: 运力ID。
        :type service_trans_id: str
        :param amount: 充值金额 单位：分, 50元起充。
        :type amount: int
        :param wx_store_id: 微信门店编号 pay_mode = PAY_MODE_STORE时必传，不传pay_mode时必传wx_store_id。
        :type wx_store_id: Optional[str]
        :param pay_mode: 充值主体 门店：PAY_MODE_STORE。
        :type pay_mode: Optional[str]
        :returns: IntracityStoreChargeResponse 对象，包含 payurl、wx_store_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[IntracityStoreChargeResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_storecharge.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_storecharge.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/intracity/storecharge",
            json=IntracityStoreChargeRequest(
                wx_store_id=wx_store_id,
                service_trans_id=service_trans_id,
                amount=amount,
                pay_mode=pay_mode,
            ).to_payload(),
            result_processor=account_response_parser(IntracityStoreChargeResponse),
        )

    @validate_request
    def intracity_updatestore(self, keys: JSON, content: JSON) -> StatusResponse:
        """接口英文名：intracity_updatestore

        该接口用于更新门店。

        :param keys: 门店编号。

            - wx_store_id（str，微信门店编号 wx_store_id和out_store_id二选一）
            - out_store_id（str，自定义门店编号 wx_store_id和out_store_id二选一）

        :type keys: JSON
        :param content: 更新内容。

            - store_name（str，门店名称）
            - order_pattern（str，运力偏好）
            - service_trans_prefer（str，优先使用的运力ID,order_pattern = 2时必填）
            - address_info（对象，门店地址信息）

        :type content: JSON
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_updatestore.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_updatestore.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/intracity/updatestore",
            json=IntracityUpdatestoreRequest(keys=keys, content=content).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
