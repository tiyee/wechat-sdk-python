# Generated from src/miniapp/api/weixin_express/same_city_distribution.py by tools/generate_aio_api.py.
"""小程序微信物流同城配送接口."""

from typing import Optional

from ....core.request import JSON, renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.weixin_express.same_city_distribution import (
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
    IntracityMockNotifyRequest,
    IntracityPreAddOrderRequest,
    IntracityQueryFlowRequest,
    IntracityQueryFlowResponse,
    IntracityQueryOrderRequest,
    IntracityQueryOrderResponse,
    IntracityQueryStoreRequest,
    IntracityQueryStoreResponse,
    IntracitySetPayModeRequest,
    IntracityStoreChargeRequest,
    IntracityStoreChargeResponse,
    IntracityStoreRefundRequest,
    IntracityStoreRefundResponse,
    IntracityUpdateStoreRequest,
    StatusResponse,
)
from .._base import MiniAppAPI


class SameCityDistributionAPI(MiniAppAPI):
    """小程序微信物流同城配送接口."""

    @renamed_keywords(user_openid="user_open_id")
    @validate_request
    async def intracity_add_order(
        self,
        wx_store_id: str,
        store_order_id: str,
        user_open_id: str,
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
    ) -> IntracityAddOrderResponse:
        """接口英文名：intracity_addorder.

        该接口用于创建配送单。

        Args:
            wx_store_id (str): 微信门店编号。
            store_order_id (str): 门店订单编号。
            user_open_id (str): 收货用户openid。
            user_lng (int): 收货用户地址经度。
            user_lat (int): 收货用户地址维度。
            user_address (str): 收货用户详细地址。
            user_name (str): 收货用户姓名。
            user_phone (str): 收货用户电话。
            order_detail_path (str): 跳转商家订单页面路径。
            order_seq (Optional[str]): 订单序号。
            verify_code_type (Optional[str]): 验证码类型。
            callback_url (Optional[str]): 订单状态回调地址。
            use_sandbox (Optional[int]): 1:使用沙箱环境; 使用测试沙箱环境，不需要充值运费就可以生成测试订单。
            cargo (Optional[JSON]): 商品信息。

                - cargo_name（str，商品名称）
                - cargo_weight（数值）
                - cargo_price（数值）
                - cargo_type（数值，商品类型，详情见其他说明物品类型列表）
                - cargo_num（数值，商品数量）
                - item_list（对象，物品列表，物品的图片和名称等）

        Returns:
            IntracityAddOrderResponse: 包含 wx_store_id、wx_order_id、store_order_id、service_trans_id 等字段。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_addorder.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_addorder.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/intracity/addorder",
            json=IntracityAddOrderRequest(
                wx_store_id=wx_store_id,
                store_order_id=store_order_id,
                user_openid=user_open_id,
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
            result_processor=response_parser(IntracityAddOrderResponse),
        )

    @validate_request
    async def intracity_apply(self) -> StatusResponse:
        """接口英文名：intracity_apply.

        该接口用于开通门店权限。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：小程序。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_apply.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_apply.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/intracity/apply",
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def intracity_balance_query(
        self,
        *,
        wx_store_id: Optional[str] = None,
        service_trans_id: Optional[str] = None,
        pay_mode: Optional[str] = None,
    ) -> IntracityBalanceQueryResponse:
        """接口英文名：intracity_balancequery.

        该接口用于门店余额查询。

        Args:
            wx_store_id (Optional[str]): 微信门店编号。
            service_trans_id (Optional[str]): 运力ID。
            pay_mode (Optional[str]): 充值/扣费主体。

        Returns:
            IntracityBalanceQueryResponse: 包含 wx_store_id、all_balance、balance_detail。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_balancequery.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_balancequery.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/intracity/balancequery",
            json=IntracityBalanceQueryRequest(
                wx_store_id=wx_store_id,
                service_trans_id=service_trans_id,
                pay_mode=pay_mode,
            ).to_payload(),
            result_processor=response_parser(IntracityBalanceQueryResponse),
        )

    @validate_request
    async def intracity_cancel_order(
        self,
        cancel_reason_id: int,
        *,
        wx_store_id: Optional[str] = None,
        store_order_id: Optional[str] = None,
        wx_order_id: Optional[str] = None,
        cancel_reason: Optional[str] = None,
    ) -> IntracityCancelOrderResponse:
        """接口英文名：intracity_cancelorder.

        该接口用于取消配送单。

        Args:
            cancel_reason_id (int): 取消原因。
            wx_store_id (Optional[str]): 微信门店编号.wx_store_id和store_order_id需要成对出现。
            store_order_id (Optional[str]): wx_store_id和store_order_id需要成对出现。
            wx_order_id (Optional[str]): 可以单独使用wx_order_id取消订单。
            cancel_reason (Optional[str]): 取消原因描述。

        Returns:
            IntracityCancelOrderResponse: 包含 wx_store_id、wx_order_id、store_order_id、order_status 等字段。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_cancelorder.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_cancelorder.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/intracity/cancelorder",
            json=IntracityCancelOrderRequest(
                wx_store_id=wx_store_id,
                store_order_id=store_order_id,
                wx_order_id=wx_order_id,
                cancel_reason_id=cancel_reason_id,
                cancel_reason=cancel_reason,
            ).to_payload(),
            result_processor=response_parser(IntracityCancelOrderResponse),
        )

    @validate_request
    async def intracity_create_store(
        self,
        *,
        out_store_id: Optional[str] = None,
        store_name: Optional[str] = None,
        order_pattern: Optional[int] = 1,
        service_trans_prefer: Optional[str] = None,
        address_info: Optional[JSON] = None,
    ) -> IntracityCreateStoreResponse:
        """接口英文名：intracity_createstore.

        该接口用于创建门店。

        Args:
            out_store_id (Optional[str]): 自定义门店编号。
            store_name (Optional[str]): 门店名称。
            order_pattern (Optional[int]): 运力偏好。1：价格优先，2：运力优先, 默认价格优先。
            service_trans_prefer (Optional[str]): 优先使用的运力ID。
            address_info (Optional[JSON]): 门店地址信息。

                - province（str，省/自治区/直辖市）
                - city（str，地级市）
                - area（str，县/县级市/区）
                - street（str，街道）
                - house（str，具体门牌号或详细地址）
                - lat（float，门店所在地纬度）
                - lng（float，门店所在地经度）
                - phone（str，门店联系电话）

        Returns:
            IntracityCreateStoreResponse: 包含 wx_store_id、out_store_id。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_createstore.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_createstore.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/intracity/createstore",
            json=IntracityCreateStoreRequest(
                out_store_id=out_store_id,
                store_name=store_name,
                order_pattern=order_pattern,
                service_trans_prefer=service_trans_prefer,
                address_info=address_info,
            ).to_payload(),
            result_processor=response_parser(IntracityCreateStoreResponse),
        )

    @validate_request
    async def intracity_get_city(
        self,
        *,
        service_trans_id: Optional[str] = None,
    ) -> IntracityGetCityResponse:
        """接口英文名：intracity_getcity.

        该接口用于查询支持同城配送的城市。

        Args:
            service_trans_id (Optional[str]): 返回指定运力的支持城市信息。

        Returns:
            IntracityGetCityResponse: support_list 表示运力支持的城市信息。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_getcity.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_getcity.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/intracity/getcity",
            json=IntracityGetCityRequest(
                service_trans_id=service_trans_id
            ).to_payload(),
            result_processor=response_parser(IntracityGetCityResponse),
        )

    @validate_request
    async def intracity_get_pay_mode(self) -> IntracityGetPayModeResponse:
        """接口英文名：intracity_getpaymode.

        该接口用于查询扣费主体。

        Returns:
            IntracityGetPayModeResponse: 包含 pay_mode、pay_app_id、pay_component_app_id。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_getpaymode.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_getpaymode.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/intracity/getpaymode",
            json=IntracityGetPayModeRequest(
                appid=self.client._require_credential("app_id")
            ).to_payload(),
            result_processor=response_parser(IntracityGetPayModeResponse),
        )

    @validate_request
    async def intracity_mock_notify(
        self,
        order_status: int,
        *,
        wx_order_id: Optional[str] = None,
        wx_store_id: Optional[str] = None,
        store_order_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：intracity_mocknotify.

        该接口用于模拟同城配送订单的状态变更通知。

        Args:
            order_status (int): 模拟通知中的同城配送订单状态，取值见本接口官方页面的“订单状态列表”。
            wx_order_id (Optional[str]): 微信订单号，可以单独使用wx_order_id。
            wx_store_id (Optional[str]): 门店ID wx_store_id和store_order_id需要成对出现。
            store_order_id (Optional[str]): 门店订单号 wx_store_id和store_order_id需要成对出现。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_mocknotify.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_mocknotify.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/intracity/mocknotify",
            json=IntracityMockNotifyRequest(
                wx_order_id=wx_order_id,
                wx_store_id=wx_store_id,
                store_order_id=store_order_id,
                order_status=order_status,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def intracity_pre_add_order(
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
        """接口英文名：intracity_preaddorder.

        该接口用于查询运费。

        Args:
            wx_store_id (str): 微信门店编号。
            user_name (str): 收件人姓名。
            user_phone (str): 收件人手机号。
            user_lng (int): 收件用户位置经度。
            user_lat (int): 收件用户位置维度。
            user_address (str): 收件用户详细地市。
            cargo_name (str): 商品名称。
            cargo (JSON): 商品重量。

                - cargo_name（str，商品名称）
                - cargo_weight（数值）
                - cargo_price（数值）
                - cargo_type（数值，商品类型，详情见其他说明物品类型列表）
                - cargo_num（数值，商品数量）
            use_sandbox (int): 是否使用沙箱。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_preaddorder.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_preaddorder.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/intracity/preaddorder",
            json=IntracityPreAddOrderRequest(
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
    async def intracity_query_flow(
        self,
        wx_store_id: str,
        flow_type: int,
        pay_mode: str,
        *,
        service_trans_id: Optional[str] = None,
        begin_time: Optional[int] = None,
        end_time: Optional[int] = None,
    ) -> IntracityQueryFlowResponse:
        """接口英文名：intracity_queryflow.

        该接口用于门店运费流水查询。

        Args:
            wx_store_id (str): 微信门店编号。
            flow_type (int): 流水类型 1:充值流水， 2:消费流水，3:退款流水。
            pay_mode (str): 扣费主体。
            service_trans_id (Optional[str]): 运力ID。
            begin_time (Optional[int]): 开始时间戳，不传默认返回最近90天的数据。
            end_time (Optional[int]): 结束时间戳，不传默认返回最近90天的数据。

        Returns:
            IntracityQueryFlowResponse: 包含 flow_list、total_pay_amt、total_refund_amt、total_deduct_amt。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_queryflow.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_queryflow.md
        """
        return await self._arequest(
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
            result_processor=response_parser(IntracityQueryFlowResponse),
        )

    @validate_request
    async def intracity_query_order(
        self,
        *,
        wx_store_id: Optional[str] = None,
        store_order_id: Optional[str] = None,
        wx_order_id: Optional[str] = None,
    ) -> IntracityQueryOrderResponse:
        """接口英文名：intracity_queryorder.

        该接口用于查询配送单。

        Args:
            wx_store_id (Optional[str]): 微信门店编号.wx_store_id和store_order_id需要成对出现。
            store_order_id (Optional[str]): wx_store_id和store_order_id需要成对出现。
            wx_order_id (Optional[str]): 可以单独使用wx_order_id查询。

        Returns:
            IntracityQueryOrderResponse: 包含 wx_order_id、store_order_id、wx_store_id、order_status 等字段。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_queryorder.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_queryorder.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/intracity/queryorder",
            json=IntracityQueryOrderRequest(
                wx_store_id=wx_store_id,
                store_order_id=store_order_id,
                wx_order_id=wx_order_id,
            ).to_payload(),
            result_processor=response_parser(IntracityQueryOrderResponse),
        )

    @validate_request
    async def intracity_query_store(
        self,
        *,
        wx_store_id: Optional[str] = None,
        out_store_id: Optional[str] = None,
    ) -> IntracityQueryStoreResponse:
        """接口英文名：intracity_querystore.

        该接口用于查询门店。

        Args:
            wx_store_id (Optional[str]): 微信门店编号。
            out_store_id (Optional[str]): 自定义门店编号。

        Returns:
            IntracityQueryStoreResponse: 包含 store_list、total。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_querystore.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_querystore.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/intracity/querystore",
            json=IntracityQueryStoreRequest(
                wx_store_id=wx_store_id, out_store_id=out_store_id
            ).to_payload(),
            result_processor=response_parser(IntracityQueryStoreResponse),
        )

    @validate_request
    async def intracity_set_pay_mode(self, pay_mode: str) -> StatusResponse:
        """接口英文名：intracity_setpaymode.

        该接口用于设置扣费主体。

        Args:
            pay_mode (str): 扣费主体。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_setpaymode.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_setpaymode.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/intracity/setpaymode",
            json=IntracitySetPayModeRequest(
                appid=self.client._require_credential("app_id"), pay_mode=pay_mode
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def intracity_store_refund(
        self,
        service_trans_id: str,
        *,
        wx_store_id: Optional[str] = None,
        pay_mode: Optional[str] = "PAY_MODE_STORE",
    ) -> IntracityStoreRefundResponse:
        """接口英文名：intracity_store_refund.

        该接口用于门店运费退款。

        Args:
            service_trans_id (str): 运力ID。
            wx_store_id (Optional[str]): 微信门店编号（pay_mode = PAY_MODE_STORE时必传，不传pay_mode时必传wx_store_id）。
            pay_mode (Optional[str]): 充值/扣费主体，不传pay_mode默认pay_mode=PAY_MODE_STORE。

        Returns:
            IntracityStoreRefundResponse: 包含 wx_store_id、refund_amount。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_store_refund.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_store_refund.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/intracity/storerefund",
            json=IntracityStoreRefundRequest(
                wx_store_id=wx_store_id,
                pay_mode=pay_mode,
                service_trans_id=service_trans_id,
            ).to_payload(),
            result_processor=response_parser(IntracityStoreRefundResponse),
        )

    @validate_request
    async def intracity_store_charge(
        self,
        service_trans_id: str,
        amount: int,
        *,
        wx_store_id: Optional[str] = None,
        pay_mode: Optional[str] = "PAY_MODE_STORE",
    ) -> IntracityStoreChargeResponse:
        """接口英文名：intracity_storecharge.

        该接口用于门店运费充值。

        Args:
            service_trans_id (str): 运力ID。
            amount (int): 充值金额 单位：分, 50元起充。
            wx_store_id (Optional[str]): 微信门店编号 pay_mode = PAY_MODE_STORE时必传，不传pay_mode时必传wx_store_id。
            pay_mode (Optional[str]): 充值主体 门店：PAY_MODE_STORE。

        Returns:
            IntracityStoreChargeResponse: 包含 pay_url、wx_store_id。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_storecharge.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_storecharge.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/intracity/storecharge",
            json=IntracityStoreChargeRequest(
                wx_store_id=wx_store_id,
                service_trans_id=service_trans_id,
                amount=amount,
                pay_mode=pay_mode,
            ).to_payload(),
            result_processor=response_parser(IntracityStoreChargeResponse),
        )

    @validate_request
    async def intracity_update_store(self, keys: JSON, content: JSON) -> StatusResponse:
        """接口英文名：intracity_updatestore.

        该接口用于更新门店。

        Args:
            keys (JSON): 门店编号。

                - wx_store_id（str，微信门店编号 wx_store_id和out_store_id二选一）
                - out_store_id（str，自定义门店编号 wx_store_id和out_store_id二选一）
            content (JSON): 更新内容。

                - store_name（str，门店名称）
                - order_pattern（str，运力偏好）
                - service_trans_prefer（str，优先使用的运力ID,order_pattern = 2时必填）
                - address_info（对象，门店地址信息）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_updatestore.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/weixin-express/same_city_distribution/api_intracity_updatestore.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/intracity/updatestore",
            json=IntracityUpdateStoreRequest(keys=keys, content=content).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
