# Generated from src/miniapp/api/immediate_delivery/deliver_by_business.py by tools/generate_aio_api.py.
from typing import Optional

from ....core.request import JSON, renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.immediate_delivery.deliver_by_business import (
    AbnormalConfirmRequest,
    AbnormalConfirmResponse,
    AddLocalOrderRequest,
    AddLocalOrderResponse,
    AddTipsRequest,
    AddTipsResponse,
    BindLocalAccountRequest,
    BindLocalAccountResponse,
    CancelLocalOrderRequest,
    CancelLocalOrderResponse,
    GetAllImmeDeliveryResponse,
    GetBindAccountResponse,
    GetLocalOrderRequest,
    GetLocalOrderResponse,
    MockUpdateOrderRequest,
    MockUpdateOrderResponse,
    OpenDeliveryResponse,
    PreAddOrderRequest,
    PreAddOrderResponse,
    PreCancelOrderRequest,
    PreCancelOrderResponse,
    RealMockUpdateOrderRequest,
    RealMockUpdateOrderResponse,
    ReorderRequest,
    ReorderResponse,
)
from .._base import MiniAppAPI, _legacy_positionals


class DeliverByBusinessAPI(MiniAppAPI):
    @renamed_keywords(shopid="shop_id")
    @_legacy_positionals("shop_no")
    @validate_request
    async def abnormal_confirm(
        self,
        shop_id: str,
        shop_order_id: str,
        waybill_id: str,
        delivery_sign: Optional[str] = None,
        *,
        shop_no: str,
        remark: Optional[str] = None,
    ) -> AbnormalConfirmResponse:
        """接口英文名：abnormalConfirm

        该接口用于异常件退回商家确认。

        :param shop_id: 商家id，由配送公司分配的appkey。
        :type shop_id: str
        :param shop_order_id: 唯一标识订单的 ID，由商户生成。
        :type shop_order_id: str
        :param waybill_id: 配送单id。
        :type waybill_id: str
        :param delivery_sign: 配送签名。顺序拼接 shop_id、shop_order_id 和配送密钥，对 UTF-8 字节计算 SHA-1 并取十六进制摘要。省略时由 Client 计算。
        :type delivery_sign: Optional[str]
        :param shop_no: 商家门店编号，在配送公司登记，闪送必填，值为店铺id。 SDK 要求所有配送公司均显式传入此参数。
        :type shop_no: str
        :param remark: 备注。
        :type remark: Optional[str]
        :returns: AbnormalConfirmResponse 对象，包含 result_code、result_msg。
        :rtype: AbnormalConfirmResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_abnormalconfirm.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_abnormalconfirm.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/local/business/order/confirm_return",
            json=AbnormalConfirmRequest(
                shopid=shop_id,
                shop_order_id=shop_order_id,
                waybill_id=waybill_id,
                delivery_sign=self.client._delivery_signature(
                    shop_id, shop_order_id, delivery_sign
                ),
                shop_no=shop_no,
                remark=remark,
            ).to_payload(),
            result_processor=response_parser(AbnormalConfirmResponse),
        )

    @renamed_keywords(shopid="shop_id", openid="open_id")
    @_legacy_positionals("shop_no")
    @validate_request
    async def add_local_order(
        self,
        shop_id: str,
        shop_order_id: str,
        delivery_id: str,
        open_id: str,
        receiver: JSON,
        cargo: JSON,
        order_info: JSON,
        shop: JSON,
        delivery_token: str,
        delivery_sign: Optional[str] = None,
        *,
        shop_no: str,
        sender: Optional[JSON] = None,
        sub_biz_id: Optional[str] = None,
    ) -> AddLocalOrderResponse:
        """接口英文名：addLocalOrder

        该接口用于添加配送单。

        :param shop_id: 商家id，由配送公司分配的appkey。
        :type shop_id: str
        :param shop_order_id: 唯一标识订单的 ID，由商户生成, 不超过128字节。
        :type shop_order_id: str
        :param delivery_id: 配送公司ID。
        :type delivery_id: str
        :param open_id: 下单用户的openid。
        :type open_id: str
        :param receiver: 收件人信息。

            - name（str，姓名，最长不超过256个字符）
            - city（str，城市名称，如广州市）
            - address（str，地址(街道、小区、大厦等，用于定位)）
            - address_detail（str，地址详情(楼号、单元号、层号)）
            - phone（str，电话/手机号，最长不超过64个字符）
            - lng（数值）
            - lat（数值）
            - coordinate_type（数值）

        :type receiver: JSON
        :param cargo: 货物信息。

            - goods_value（数值）
            - goods_height（数值）
            - goods_width（数值）
            - goods_length（数值）
            - goods_weight（数值）
            - goods_detail（对象，货物详情，最长不超过10240个字符）
            - goods_pickup_info（str，货物取货信息，用于骑手到店取货，最长不超过100个字符）
            - cargo_first_class（str，品类一级类目）
            - cargo_second_class（str，品类二级类目）

        :type cargo: JSON
        :param order_info: 订单信息。

            - delivery_service_code（str，配送服务代码 不同配送公司自定义, 顺丰和达达不填）
            - expected_delivery_time（数值）
            - order_type（数值）
            - poi_seq（str，门店订单流水号，建议提供，方便骑手门店取货，最长不超过32个字符）
            - note（str，备注，最长不超过200个字符）
            - order_time（数值，用户下单付款时间, 顺丰必填, 比如1555220757）
            - is_insured（数值，是否保价，0，非保价，1.保价）
            - declared_value（数值，保价金额，单位为元，精确到分）
            - tips（数值，小费，单位为元, 下单一般不加小费）
            - is_direct_delivery（数值）
            - cash_on_delivery（数值，骑手应付金额，单位为元，精确到分）
            - cash_on_pickup（数值，骑手应收金额，单位为元，精确到分）
            - rider_pick_method（数值）
            - is_finish_code_needed（数值）
            - is_pickup_code_needed（数值）
            - expected_finish_time（数值）
            - expected_pick_time（数值）

        :type order_info: JSON
        :param shop: 商品信息，会展示到物流通知消息中。

            - wxa_path（str，商家小程序的路径，建议为订单页面）
            - img_url（str）
            - goods_name（str）
            - goods_count（数值，商品数量；shop.detail_list为空则必传）
            - wxa_appid（str）

        :type shop: JSON
        :param delivery_token: 预下单接口返回的参数，配送公司可保证在一段时间内运费不变。
        :type delivery_token: str
        :param delivery_sign: 配送签名。顺序拼接 shop_id、shop_order_id 和配送密钥，对 UTF-8 字节计算 SHA-1 并取十六进制摘要。省略时由 Client 计算。
        :type delivery_sign: Optional[str]
        :param shop_no: 商家门店编号，在配送公司登记，如果只有一个门店，美团闪送必填, 值为店铺id。 SDK 要求所有配送公司均显式传入此参数。
        :type shop_no: str
        :param sender: 发件人信息，顺丰同城急送必须填写，美团配送、达达、闪送，若传了shop_no的值可不填该字段。

            - name（str，姓名，最长不超过256个字符）
            - city（str，城市名称，如广州市）
            - address（str，地址(街道、小区、大厦等，用于定位)）
            - address_detail（str，地址详情(楼号、单元号、层号)）
            - phone（str，电话/手机号，最长不超过64个字符）
            - lng（数值）
            - lat（数值）
            - coordinate_type（数值）

        :type sender: Optional[JSON]
        :param sub_biz_id: 子商户id，区分小程序内部多个子商户。
        :type sub_biz_id: Optional[str]
        :returns: AddLocalOrderResponse 对象，包含 result_code、result_msg、fee、deliver_fee 等字段。
        :rtype: AddLocalOrderResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_addlocalorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_addlocalorder.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/local/business/order/add",
            json=AddLocalOrderRequest(
                shopid=shop_id,
                shop_order_id=shop_order_id,
                delivery_id=delivery_id,
                openid=open_id,
                sender=sender,
                receiver=receiver,
                cargo=cargo,
                order_info=order_info,
                shop=shop,
                delivery_token=delivery_token,
                delivery_sign=self.client._delivery_signature(
                    shop_id, shop_order_id, delivery_sign
                ),
                shop_no=shop_no,
                sub_biz_id=sub_biz_id,
            ).to_payload(),
            result_processor=response_parser(AddLocalOrderResponse),
        )

    @renamed_keywords(shopid="shop_id")
    @_legacy_positionals("shop_no")
    @validate_request
    async def add_tips(
        self,
        shop_id: str,
        shop_order_id: str,
        waybill_id: str,
        tips: int,
        remark: str,
        delivery_sign: Optional[str] = None,
        *,
        shop_no: str,
    ) -> AddTipsResponse:
        """接口英文名：addTips

        该接口用于添加小费。

        :param shop_id: 商家id， 由配送公司分配的appkey。
        :type shop_id: str
        :param shop_order_id: 唯一标识订单的 ID，由商户生成。
        :type shop_order_id: str
        :param waybill_id: 配送单id。
        :type waybill_id: str
        :param tips: 小费金额(单位：元) 各家配送公司最大值不同。
        :type tips: int
        :param remark: 备注。
        :type remark: str
        :param delivery_sign: 配送签名。顺序拼接 shop_id、shop_order_id 和配送密钥，对 UTF-8 字节计算 SHA-1 并取十六进制摘要。省略时由 Client 计算。
        :type delivery_sign: Optional[str]
        :param shop_no: 商家门店编号，在配送公司登记，如果只有一个门店，闪送shop_no必填，值为店铺id。 SDK 要求所有配送公司均显式传入此参数。
        :type shop_no: str
        :returns: AddTipsResponse 对象，包含 result_code、result_msg。
        :rtype: AddTipsResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_addtips.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_addtips.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/local/business/order/addtips",
            json=AddTipsRequest(
                shopid=shop_id,
                shop_order_id=shop_order_id,
                waybill_id=waybill_id,
                tips=tips,
                remark=remark,
                delivery_sign=self.client._delivery_signature(
                    shop_id, shop_order_id, delivery_sign
                ),
                shop_no=shop_no,
            ).to_payload(),
            result_processor=response_parser(AddTipsResponse),
        )

    @validate_request
    async def bind_local_account(self, delivery_id: str) -> BindLocalAccountResponse:
        """接口英文名：bindLocalAccount

        该接口用于发起绑定请求。

        :param delivery_id: 配送公司ID。
        :type delivery_id: str
        :returns: BindLocalAccountResponse 对象，包含 result_code、result_msg。
        :rtype: BindLocalAccountResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_bindlocalaccount.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_bindlocalaccount.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/local/business/shop/add",
            json=BindLocalAccountRequest(delivery_id=delivery_id).to_payload(),
            result_processor=response_parser(BindLocalAccountResponse),
        )

    @renamed_keywords(shopid="shop_id")
    @validate_request
    async def cancel_local_order(
        self,
        shop_id: str,
        shop_order_id: str,
        delivery_id: str,
        cancel_reason_id: int,
        cancel_reason: str,
        shop_no: str,
        delivery_sign: Optional[str] = None,
        *,
        waybill_id: Optional[str] = None,
    ) -> CancelLocalOrderResponse:
        """接口英文名：cancelLocalOrder

        该接口用于取消配送单。

        :param shop_id: 商家id， 由配送公司分配的appkey。
        :type shop_id: str
        :param shop_order_id: 唯一标识订单的 ID，由商户生成。
        :type shop_order_id: str
        :param delivery_id: 快递公司ID。
        :type delivery_id: str
        :param cancel_reason_id: 取消原因Id。1表示暂时不需要邮寄；2表示价格不合适；3表示订单信息有误，重新下单；4表示骑手取货不及时；5表示骑手配送不及时；6表示其他原因( 如果选择6，需要填写取消原因，否则不需要填写 )。
        :type cancel_reason_id: int
        :param cancel_reason: 取消原因。
        :type cancel_reason: str
        :param shop_no: 商家门店编号，如果只有一个门店，闪送shop_no必填，值为店铺id。 SDK 要求所有配送公司均显式传入此参数。
        :type shop_no: str
        :param delivery_sign: 配送签名。顺序拼接 shop_id、shop_order_id 和配送密钥，对 UTF-8 字节计算 SHA-1 并取十六进制摘要。省略时由 Client 计算。
        :type delivery_sign: Optional[str]
        :param waybill_id: 配送单id（顺丰同城必填）。
        :type waybill_id: Optional[str]
        :returns: CancelLocalOrderResponse 对象，包含 result_code、result_msg、deduct_fee、desc。
        :rtype: CancelLocalOrderResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_cancellocalorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_cancellocalorder.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/local/business/order/cancel",
            json=CancelLocalOrderRequest(
                shopid=shop_id,
                shop_order_id=shop_order_id,
                delivery_id=delivery_id,
                waybill_id=waybill_id,
                cancel_reason_id=cancel_reason_id,
                cancel_reason=cancel_reason,
                shop_no=shop_no,
                delivery_sign=self.client._delivery_signature(
                    shop_id, shop_order_id, delivery_sign
                ),
            ).to_payload(),
            result_processor=response_parser(CancelLocalOrderResponse),
        )

    @validate_request
    async def get_all_imme_delivery(self) -> GetAllImmeDeliveryResponse:
        """接口英文名：getAllImmeDelivery

        该接口用于获取已支持的配送公司列表。

        :returns: GetAllImmeDeliveryResponse 对象，包含 result_code、result_msg、list。
        :rtype: GetAllImmeDeliveryResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_getallimmedelivery.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_getallimmedelivery.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/local/business/delivery/getall",
            result_processor=response_parser(GetAllImmeDeliveryResponse),
        )

    @validate_request
    async def get_bind_account(self) -> GetBindAccountResponse:
        """接口英文名：getBindAccount

        该接口用于拉取已绑定账号。

        :returns: GetBindAccountResponse 对象，包含 result_code、result_msg、shop_list。
        :rtype: GetBindAccountResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_getbindaccount.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_getbindaccount.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/local/business/shop/get",
            result_processor=response_parser(GetBindAccountResponse),
        )

    @renamed_keywords(shopid="shop_id")
    @validate_request
    async def get_local_order(
        self,
        shop_id: str,
        shop_order_id: str,
        delivery_sign: Optional[str] = None,
        *,
        shop_no: Optional[str] = None,
    ) -> GetLocalOrderResponse:
        """接口英文名：getLocalOrder

        该接口用于拉取配送单信息。

        :param shop_id: 商家id， 由配送公司分配的appkey。
        :type shop_id: str
        :param shop_order_id: 唯一标识订单的 ID，由商户生成。
        :type shop_order_id: str
        :param delivery_sign: 配送签名。顺序拼接 shop_id、shop_order_id 和配送密钥，对 UTF-8 字节计算 SHA-1 并取十六进制摘要。省略时由 Client 计算。
        :type delivery_sign: Optional[str]
        :param shop_no: 商家门店编号， 在配送公司登记，如果只有一个门店，可以不填。
        :type shop_no: Optional[str]
        :returns: GetLocalOrderResponse 对象，包含 result_code、result_msg、order_status、waybill_id 等字段。
        :rtype: GetLocalOrderResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_getlocalorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_getlocalorder.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/local/business/order/get",
            json=GetLocalOrderRequest(
                shopid=shop_id,
                shop_order_id=shop_order_id,
                shop_no=shop_no,
                delivery_sign=self.client._delivery_signature(
                    shop_id, shop_order_id, delivery_sign
                ),
            ).to_payload(),
            result_processor=response_parser(GetLocalOrderResponse),
        )

    @renamed_keywords(shopid="shop_id")
    @validate_request
    async def mock_update_order(
        self,
        shop_id: str,
        shop_order_id: str,
        order_status: int,
        action_time: int,
        *,
        action_msg: Optional[str] = None,
    ) -> MockUpdateOrderResponse:
        """接口英文名：mockUpdateOrder

        该接口用于模拟配送公司更新配送单状态。

        :param shop_id: 商家id, 必须是 "test_shop_id"。
        :type shop_id: str
        :param shop_order_id: 唯一标识订单的 ID，由商户生成。
        :type shop_order_id: str
        :param order_status: 配送状态。
        :type order_status: int
        :param action_time: 状态变更时间点，Unix秒级时间戳。
        :type action_time: int
        :param action_msg: 附加信息。
        :type action_msg: Optional[str]
        :returns: MockUpdateOrderResponse 对象，包含 result_code、result_msg。
        :rtype: MockUpdateOrderResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_mockupdateorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_mockupdateorder.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/local/business/test_update_order",
            json=MockUpdateOrderRequest(
                shopid=shop_id,
                shop_order_id=shop_order_id,
                order_status=order_status,
                action_time=action_time,
                action_msg=action_msg,
            ).to_payload(),
            result_processor=response_parser(MockUpdateOrderResponse),
        )

    @validate_request
    async def open_delivery(self) -> OpenDeliveryResponse:
        """接口英文名：openDelivery

        该接口用于申请开通即时配送。

        :returns: OpenDeliveryResponse 对象，包含 result_code、result_msg。
        :rtype: OpenDeliveryResponse

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_opendelivery.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_opendelivery.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/local/business/open",
            result_processor=response_parser(OpenDeliveryResponse),
        )

    @renamed_keywords(shopid="shop_id", openid="open_id")
    @_legacy_positionals("sub_biz_id")
    @validate_request
    async def pre_add_order(
        self,
        shop_id: str,
        shop_order_id: str,
        delivery_id: str,
        open_id: str,
        receiver: JSON,
        cargo: JSON,
        order_info: JSON,
        shop: JSON,
        delivery_sign: Optional[str] = None,
        *,
        shop_no: str,
        sub_biz_id: str,
        sender: Optional[JSON] = None,
    ) -> PreAddOrderResponse:
        """接口英文名：preAddOrder

        该接口用于预下配送单。

        :param shop_id: 商家id， 由配送公司分配的appkey。
        :type shop_id: str
        :param shop_order_id: 唯一标识订单的 ID，由商户生成, 不超过128字节。
        :type shop_order_id: str
        :param delivery_id: 配送公司ID。
        :type delivery_id: str
        :param open_id: 下单用户的openid。
        :type open_id: str
        :param receiver: 收件人信息。

            - name（str，姓名，最长不超过256个字符）
            - city（str，城市名称，如广州市）
            - address（str，地址(街道、小区、大厦等，用于定位)）
            - address_detail（str，地址详情(楼号、单元号、层号)）
            - phone（str，电话/手机号，最长不超过64个字符）
            - lng（数值）
            - lat（数值）
            - coordinate_type（数值）

        :type receiver: JSON
        :param cargo: 货物信息。

            - goods_value（数值）
            - goods_height（数值）
            - goods_width（数值）
            - goods_length（数值）
            - goods_weight（数值）
            - goods_detail（对象，货物详情，最长不超过10240个字符）
            - goods_pickup_info（str，货物取货信息，用于骑手到店取货，最长不超过100个字符）
            - cargo_first_class（str，品类一级类目,）
            - cargo_second_class（str，品类二级类目）

        :type cargo: JSON
        :param order_info: 订单信息。

            - delivery_service_code（str，配送服务代码 不同配送公司自定义, 顺丰和达达不填）
            - expected_delivery_time（数值）
            - order_type（数值）
            - poi_seq（str，门店订单流水号，建议提供，方便骑手门店取货，最长不超过32个字符）
            - note（str，备注，最长不超过200个字符）
            - order_time（数值，用户下单付款时间, 顺丰必填, 比如1555220757）
            - is_insured（数值，是否保价，0，非保价，1.保价）
            - declared_value（数值，保价金额，单位为元，精确到分）
            - tips（数值，小费，单位为元, 下单一般不加小费）
            - is_direct_delivery（数值）
            - cash_on_delivery（数值，骑手应付金额，单位为元，精确到分）
            - cash_on_pickup（数值，骑手应收金额，单位为元，精确到分）
            - rider_pick_method（数值）
            - is_finish_code_needed（数值）
            - is_pickup_code_needed（数值）
            - expected_finish_time（数值）
            - expected_pick_time（数值）

        :type order_info: JSON
        :param shop: 商品信息，会展示到物流通知消息中。

            - wxa_path（str，商家小程序的路径，建议为订单页面）
            - img_url（str）
            - goods_name（str）
            - goods_count（数值，商品数量；shop.detail_list为空则必传）
            - wxa_appid（str）

        :type shop: JSON
        :param delivery_sign: 配送签名。顺序拼接 shop_id、shop_order_id 和配送密钥，对 UTF-8 字节计算 SHA-1 并取十六进制摘要。省略时由 Client 计算。
        :type delivery_sign: Optional[str]
        :param shop_no: 商家门店编号，在配送公司登记，美团、闪送必填。 SDK 要求所有配送公司均显式传入此参数。
        :type shop_no: str
        :param sub_biz_id: 子商户id，区分小程序内部多个子商户。
        :type sub_biz_id: str
        :param sender: 发件人信息，闪送、顺丰同城急送必须填写，美团配送、达达，若传了shop_no的值可不填该字段。

            - name（str，姓名，最长不超过256个字符）
            - city（str，城市名称，如广州市）
            - address（str，地址(街道、小区、大厦等，用于定位)）
            - address_detail（str，地址详情(楼号、单元号、层号)）
            - phone（str，电话/手机号，最长不超过64个字符）
            - lng（数值）
            - lat（数值）
            - coordinate_type（数值）

        :type sender: Optional[JSON]
        :returns: PreAddOrderResponse 对象，包含 result_code、result_msg、fee、deliver_fee 等字段。
        :rtype: PreAddOrderResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_preaddorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_preaddorder.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/local/business/order/pre_add",
            json=PreAddOrderRequest(
                shopid=shop_id,
                shop_order_id=shop_order_id,
                delivery_id=delivery_id,
                openid=open_id,
                sender=sender,
                receiver=receiver,
                cargo=cargo,
                order_info=order_info,
                shop=shop,
                delivery_sign=self.client._delivery_signature(
                    shop_id, shop_order_id, delivery_sign
                ),
                shop_no=shop_no,
                sub_biz_id=sub_biz_id,
            ).to_payload(),
            result_processor=response_parser(PreAddOrderResponse),
        )

    @renamed_keywords(shopid="shop_id")
    @validate_request
    async def pre_cancel_order(
        self,
        shop_id: str,
        shop_order_id: str,
        delivery_id: str,
        waybill_id: str,
        shop_no: str,
        delivery_sign: Optional[str] = None,
        *,
        cancel_reason_id: Optional[int] = None,
        cancel_reason: Optional[str] = None,
    ) -> PreCancelOrderResponse:
        """接口英文名：preCancelOrder

        该接口用于预取消配送单。

        :param shop_id: 商家id， 由配送公司分配的appkey。
        :type shop_id: str
        :param shop_order_id: 唯一标识订单的 ID，由商户生成。
        :type shop_order_id: str
        :param delivery_id: 快递公司ID。
        :type delivery_id: str
        :param waybill_id: 配送单id。
        :type waybill_id: str
        :param shop_no: 商家门店编号，在配送公司登记，闪送shop_no必填，值为店铺id。 SDK 要求所有配送公司均显式传入此参数。
        :type shop_no: str
        :param delivery_sign: 配送签名。顺序拼接 shop_id、shop_order_id 和配送密钥，对 UTF-8 字节计算 SHA-1 并取十六进制摘要。省略时由 Client 计算。
        :type delivery_sign: Optional[str]
        :param cancel_reason_id: 取消原因Id。
        :type cancel_reason_id: Optional[int]
        :param cancel_reason: 取消原因。
        :type cancel_reason: Optional[str]
        :returns: PreCancelOrderResponse 对象，包含 result_code、result_msg、deduct_fee、desc。
        :rtype: PreCancelOrderResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_precancelorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_precancelorder.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/local/business/order/precancel",
            json=PreCancelOrderRequest(
                shopid=shop_id,
                shop_order_id=shop_order_id,
                delivery_id=delivery_id,
                waybill_id=waybill_id,
                cancel_reason_id=cancel_reason_id,
                cancel_reason=cancel_reason,
                shop_no=shop_no,
                delivery_sign=self.client._delivery_signature(
                    shop_id, shop_order_id, delivery_sign
                ),
            ).to_payload(),
            result_processor=response_parser(PreCancelOrderResponse),
        )

    @renamed_keywords(shopid="shop_id")
    @validate_request
    async def real_mock_update_order(
        self,
        shop_id: str,
        shop_order_id: str,
        order_status: int,
        action_time: int,
        delivery_sign: Optional[str] = None,
        *,
        action_msg: Optional[str] = None,
    ) -> RealMockUpdateOrderResponse:
        """接口英文名：realMockUpdateOrder

        该接口用于模拟更新配送单状态。

        :param shop_id: 商家id。
        :type shop_id: str
        :param shop_order_id: 唯一标识订单的 ID，由商户生成。
        :type shop_order_id: str
        :param order_status: 要模拟的配送状态，例如 202 为取货成功、302 为配送成功。各运力支持的状态见官方页面“注意事项”。
        :type order_status: int
        :param action_time: 状态变更时间点，Unix秒级时间戳。
        :type action_time: int
        :param delivery_sign: 配送签名。顺序拼接 shop_id、shop_order_id 和配送密钥，对 UTF-8 字节计算 SHA-1 并取十六进制摘要。省略时由 Client 计算。
        :type delivery_sign: Optional[str]
        :param action_msg: 附加信息。
        :type action_msg: Optional[str]
        :returns: RealMockUpdateOrderResponse 对象，包含 result_code、result_msg。
        :rtype: RealMockUpdateOrderResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_realmockupdateorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_realmockupdateorder.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/local/business/realmock_update_order",
            json=RealMockUpdateOrderRequest(
                shopid=shop_id,
                shop_order_id=shop_order_id,
                order_status=order_status,
                action_time=action_time,
                action_msg=action_msg,
                delivery_sign=self.client._delivery_signature(
                    shop_id, shop_order_id, delivery_sign
                ),
            ).to_payload(),
            result_processor=response_parser(RealMockUpdateOrderResponse),
        )

    @renamed_keywords(shopid="shop_id", openid="open_id")
    @_legacy_positionals("shop_no")
    @validate_request
    async def reorder(
        self,
        shop_id: str,
        shop_order_id: str,
        delivery_id: str,
        open_id: str,
        receiver: JSON,
        cargo: JSON,
        order_info: JSON,
        shop: JSON,
        delivery_token: str,
        delivery_sign: Optional[str] = None,
        *,
        shop_no: str,
        sender: Optional[JSON] = None,
        sub_biz_id: Optional[str] = None,
    ) -> ReorderResponse:
        """接口英文名：reOrder

        该接口用于重新下单。

        :param shop_id: 商家id，由配送公司分配的appkey。
        :type shop_id: str
        :param shop_order_id: 唯一标识订单的 ID，由商户生成, 不超过128字节。
        :type shop_order_id: str
        :param delivery_id: 配送公司ID。
        :type delivery_id: str
        :param open_id: 下单用户的openid。
        :type open_id: str
        :param receiver: 收件人信息。

            - name（str，姓名，最长不超过256个字符）
            - city（str，城市名称，如广州市）
            - address（str，地址(街道、小区、大厦等，用于定位)）
            - address_detail（str，地址详情(楼号、单元号、层号)）
            - phone（str，电话/手机号，最长不超过64个字符）
            - lng（数值）
            - lat（数值）
            - coordinate_type（数值）

        :type receiver: JSON
        :param cargo: 货物信息。

            - goods_value（数值）
            - goods_height（数值）
            - goods_width（数值）
            - goods_length（数值）
            - goods_weight（数值）
            - goods_detail（对象，货物详情，最长不超过10240个字符）
            - goods_pickup_info（str，货物取货信息，用于骑手到店取货，最长不超过100个字符）
            - cargo_first_class（str，品类一级类目）
            - cargo_second_class（str，品类二级类目）

        :type cargo: JSON
        :param order_info: 订单信息。

            - delivery_service_code（str，配送服务代码 不同配送公司自定义, 顺丰和达达不填）
            - expected_delivery_time（数值）
            - order_type（数值）
            - poi_seq（str，门店订单流水号，建议提供，方便骑手门店取货，最长不超过32个字符）
            - note（str，备注，最长不超过200个字符）
            - order_time（数值，用户下单付款时间, 顺丰必填, 比如1555220757）
            - is_insured（数值，是否保价，0，非保价，1.保价）
            - declared_value（数值，保价金额，单位为元，精确到分）
            - tips（数值，小费，单位为元, 下单一般不加小费）
            - is_direct_delivery（数值）
            - cash_on_delivery（数值，骑手应付金额，单位为元，精确到分）
            - cash_on_pickup（数值，骑手应收金额，单位为元，精确到分）
            - rider_pick_method（数值）
            - is_finish_code_needed（数值）
            - is_pickup_code_needed（数值）
            - expected_finish_time（数值）
            - expected_pick_time（数值）

        :type order_info: JSON
        :param shop: 商品信息，会展示到物流通知消息中。

            - wxa_path（str，商家小程序的路径，建议为订单页面）
            - img_url（str）
            - goods_name（str）
            - goods_count（数值，商品数量；shop.detail_list为空则必传）
            - wxa_appid（str）

        :type shop: JSON
        :param delivery_token: 预下单接口返回的参数，配送公司可保证在一段时间内运费不变。
        :type delivery_token: str
        :param delivery_sign: 配送签名。顺序拼接 shop_id、shop_order_id 和配送密钥，对 UTF-8 字节计算 SHA-1 并取十六进制摘要。省略时由 Client 计算。
        :type delivery_sign: Optional[str]
        :param shop_no: 商家门店编号，在配送公司登记，如果只有一个门店，美团闪送必填, 值为店铺id。 SDK 要求所有配送公司均显式传入此参数。
        :type shop_no: str
        :param sender: 发件人信息，顺丰同城急送必须填写，美团配送、达达、闪送，若传了shop_no的值可不填该字段。

            - name（str，姓名，最长不超过256个字符）
            - city（str，城市名称，如广州市）
            - address（str，地址(街道、小区、大厦等，用于定位)）
            - address_detail（str，地址详情(楼号、单元号、层号)）
            - phone（str，电话/手机号，最长不超过64个字符）
            - lng（数值）
            - lat（数值）
            - coordinate_type（数值）

        :type sender: Optional[JSON]
        :param sub_biz_id: 子商户id，区分小程序内部多个子商户。
        :type sub_biz_id: Optional[str]
        :returns: ReorderResponse 对象，包含 result_code、result_msg、fee、deliver_fee 等字段。
        :rtype: ReorderResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_reorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/immediate-delivery/deliver-by-business/api_reorder.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/local/business/order/readd",
            json=ReorderRequest(
                shopid=shop_id,
                shop_order_id=shop_order_id,
                delivery_id=delivery_id,
                openid=open_id,
                sender=sender,
                receiver=receiver,
                cargo=cargo,
                order_info=order_info,
                shop=shop,
                delivery_token=delivery_token,
                delivery_sign=self.client._delivery_signature(
                    shop_id, shop_order_id, delivery_sign
                ),
                shop_no=shop_no,
                sub_biz_id=sub_biz_id,
            ).to_payload(),
            result_processor=response_parser(ReorderResponse),
        )
