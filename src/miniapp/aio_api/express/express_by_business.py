# Generated from src/miniapp/api/express/express_by_business.py by tools/generate_aio_api.py.
from typing import List, Optional

from ....core.request import JSON, renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.express.express_by_business import (
    AddOrderRequest,
    AddOrderResponse,
    BatchGetOrderRequest,
    BatchGetOrderResponse,
    BindAccountRequest,
    CancelOrderRequest,
    CancelOrderResponse,
    GetAllAccountResponse,
    GetAllDeliveryResponse,
    GetOrderRequest,
    GetOrderResponse,
    GetPathRequest,
    GetPathResponse,
    GetPrinterResponse,
    GetQuotaRequest,
    GetQuotaResponse,
    StatusResponse,
    TestUpdateOrderRequest,
    UpdatePrinterRequest,
)
from .._base import MiniAppAPI, _legacy_positionals


class ExpressByBusinessAPI(MiniAppAPI):
    @_legacy_positionals("service")
    @renamed_keywords(openid="open_id", tagid="tag_id", wx_appid="wx_app_id")
    @validate_request
    async def add_order(
        self,
        order_id: str,
        open_id: Optional[str] = None,
        *,
        delivery_id: str,
        biz_id: str,
        add_source: int,
        sender: JSON,
        receiver: JSON,
        cargo: JSON,
        shop: JSON,
        insured: JSON,
        service: JSON,
        custom_remark: Optional[str] = None,
        tag_id: Optional[int] = None,
        wx_app_id: Optional[str] = None,
        expect_time: Optional[int] = None,
        take_mode: Optional[int] = 0,
    ) -> AddOrderResponse:
        """接口英文名：addOrder

        该接口用于生成运单。

        :param order_id: 订单ID，须保证全局唯一，不超过512字节。
        :type order_id: str
        :param open_id: 用户的 OpenID。App 或 H5 订单（add_source=2）可省略，此时微信不发送物流服务通知。其他来源必须提供。
        :type open_id: Optional[str]
        :param delivery_id: 快递公司ID，参见getAllDelivery。
        :type delivery_id: str
        :param biz_id: 快递客户编码或者现付编码。
        :type biz_id: str
        :param add_source: 订单来源，0为小程序订单，2为App或H5订单，填2则不发送物流服务通知。
        :type add_source: int
        :param sender: 发件人信息。

            - name（str，发/收件人姓名，不超过64字节）
            - tel（str，发/收件人座机号码，若不填写则必须填写 mobile，不超过32字节）
            - mobile（str，发/收件人手机号码，若不填写则必须填写 tel，不超过32字节）
            - company（str，发/收件人公司名称，不超过64字节）
            - post_code（str，发/收件人邮编，不超过10字节）
            - country（str，发/收件人国家，不超过64字节）
            - province（str）
            - city（str）
            - area（str）
            - address（str）

        :type sender: JSON
        :param receiver: 收件人信息。

            - name（str，发/收件人姓名，不超过64字节）
            - tel（str，发/收件人座机号码，若不填写则必须填写 mobile，不超过32字节）
            - mobile（str，发/收件人手机号码，若不填写则必须填写 tel，不超过32字节）
            - company（str，发/收件人公司名称，不超过64字节）
            - post_code（str，发/收件人邮编，不超过10字节）
            - country（str，发/收件人国家，不超过64字节）
            - province（str）
            - city（str）
            - area（str）
            - address（str）

        :type receiver: JSON
        :param cargo: 包裹信息，将传递给快递公司。

            - count（数值，包裹数量, 默认为1）
            - weight（数值，货物总重量，比如1.2，单位是千克(kg)）
            - space_x（数值，货物长度，比如20.0，单位是厘米(cm)）
            - space_y（数值，货物宽度，比如15.0，单位是厘米(cm)）
            - space_z（数值，货物高度，比如10.0，单位是厘米(cm)）
            - detail_list（对象列表，每项的 name 为商品名，count 为该商品的数量）

        :type cargo: JSON
        :param shop: 商品信息，会展示到物流服务通知和电子面单中。

            - wxa_path（str，商家小程序的路径，建议为订单页面）
            - img_url（str）
            - goods_name（str）
            - goods_count（数值，商品数量；shop.detail_list为空则必传）
            - detail_list（对象，商品详情列表，适配多商品场景，用以消息落地页展示）

        :type shop: JSON
        :param insured: 保价信息。

            - use_insured（数值，是否保价，0 表示不保价，1 表示保价）
            - insured_value（数值，保价金额，单位是分，比如: 10000 表示 100 元）

        :type insured: JSON
        :param service: 服务类型。

            - service_type（数值）
            - service_name（str）

        :type service: JSON
        :param custom_remark: 快递备注信息，比如"易碎物品"，不超过1024字节。
        :type custom_remark: Optional[str]
        :param tag_id: 订单标签id，用于平台型小程序区分平台上的入驻方，tagid须与入驻方账号一一对应，非平台型小程序无需填写该字段。
        :type tag_id: Optional[int]
        :param wx_app_id: App或H5的appid，add_source=2时必填，需和开通了物流助手的小程序绑定同一open帐号。
        :type wx_app_id: Optional[str]
        :param expect_time: Unix 时间戳, 单位秒，顺丰必须传。
        :type expect_time: Optional[int]
        :param take_mode: 分单策略，【0：线下网点签约，1：总部签约结算】，不传默认线下网点签约。
        :type take_mode: Optional[int]
        :returns: AddOrderResponse 对象，包含 order_id、waybill_id、delivery_result_code、delivery_result_msg 等字段。
        :rtype: AddOrderResponse

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_addorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_addorder.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/business/order/add",
            json=AddOrderRequest(
                order_id=order_id,
                openid=open_id,
                delivery_id=delivery_id,
                biz_id=biz_id,
                custom_remark=custom_remark,
                tagid=tag_id,
                add_source=add_source,
                wx_appid=wx_app_id,
                sender=sender,
                receiver=receiver,
                cargo=cargo,
                shop=shop,
                insured=insured,
                service=service,
                expect_time=expect_time,
                take_mode=take_mode,
            ).to_payload(),
            result_processor=response_parser(AddOrderResponse),
        )

    @validate_request
    async def batch_get_order(self, order_list: List[JSON]) -> BatchGetOrderResponse:
        """接口英文名：batchGetOrder

        该接口用于批量获取运单数据。

        :param order_list: 订单列表, 最多不能超过100个。
            每个元素使用以下字段。

            - order_id（str，订单 ID，需保证全局唯一）
            - delivery_id（str）
            - waybill_id（str，运单ID）

        :type order_list: List[JSON]
        :returns: BatchGetOrderResponse 对象中的 order_list 表示运单列表。
        :rtype: BatchGetOrderResponse

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_batchgetorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_batchgetorder.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/business/order/batchget",
            json=BatchGetOrderRequest(order_list=order_list).to_payload(),
            result_processor=response_parser(BatchGetOrderResponse),
        )

    @renamed_keywords(type="bind_action")
    @validate_request
    async def bind_account(
        self,
        bind_action: str,
        biz_id: str,
        delivery_id: str,
        *,
        password: Optional[str] = None,
        remark_content: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：bindAccount

        该接口用于绑定/解绑物流账号。

        :param bind_action: bind表示绑定，unbind表示解除绑定。
        :type bind_action: str
        :param biz_id: 快递公司客户编码。
        :type biz_id: str
        :param delivery_id: 快递公司ID。
        :type delivery_id: str
        :param password: 快递公司客户密码。
        :type password: Optional[str]
        :param remark_content: 备注内容（提交EMS审核需要） 格式要求： 电话：xxxxx 联系人：xxxxx 服务类型：xxxxx 发货地址：xxxx。
        :type remark_content: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_bindaccount.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_bindaccount.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/business/account/bind",
            json=BindAccountRequest(
                type=bind_action,
                biz_id=biz_id,
                delivery_id=delivery_id,
                password=password,
                remark_content=remark_content,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def cancel_order(
        self,
        delivery_id: str,
        waybill_id: str,
        order_id: str,
        *,
        open_id: Optional[str] = None,
    ) -> CancelOrderResponse:
        """接口英文名：cancelOrder

        该接口用于取消运单。

        :param delivery_id: 快递公司ID，参见getAllDelivery。
        :type delivery_id: str
        :param waybill_id: 运单ID。
        :type waybill_id: str
        :param order_id: 订单 ID，需保证全局唯一。
        :type order_id: str
        :param open_id: 用户openid，当add_source=2时无需填写（不发送物流服务通知）。
        :type open_id: Optional[str]
        :returns: CancelOrderResponse 对象，包含 delivery_result_code、delivery_result_msg。
        :rtype: CancelOrderResponse

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_cancelorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_cancelorder.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/business/order/cancel",
            json=CancelOrderRequest(
                openid=open_id,
                delivery_id=delivery_id,
                waybill_id=waybill_id,
                order_id=order_id,
            ).to_payload(),
            result_processor=response_parser(CancelOrderResponse),
        )

    @validate_request
    async def get_all_account(self) -> GetAllAccountResponse:
        """接口英文名：getAllAccount

        该接口用于获取所有绑定的物流账号。

        :returns: GetAllAccountResponse 对象，包含 count、list。
        :rtype: GetAllAccountResponse

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getallaccount.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getallaccount.md
        """
        return await self._encryptable_request(
            "GET",
            "/cgi-bin/express/business/account/getall",
            result_processor=response_parser(GetAllAccountResponse),
        )

    @validate_request
    async def get_all_delivery(self) -> GetAllDeliveryResponse:
        """接口英文名：getAllDelivery

        该接口用于获取支持的快递公司列表。

        :returns: GetAllDeliveryResponse 对象，包含 count、data。
        :rtype: GetAllDeliveryResponse

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getalldelivery.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getalldelivery.md
        """
        return await self._encryptable_request(
            "GET",
            "/cgi-bin/express/business/delivery/getall",
            result_processor=response_parser(GetAllDeliveryResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def get_order(
        self,
        order_id: str,
        delivery_id: str,
        *,
        open_id: Optional[str] = None,
        waybill_id: Optional[str] = None,
        print_type: Optional[int] = 0,
    ) -> GetOrderResponse:
        """接口英文名：getOrder

        该接口用于获取运单数据。

        :param order_id: 订单 ID，需保证全局唯一。
        :type order_id: str
        :param delivery_id: 快递公司ID，参见getAllDelivery, 必须和waybill_id对应。
        :type delivery_id: str
        :param open_id: 该参数仅在getOrder接口生效，batchGetOrder接口不生效。
        :type open_id: Optional[str]
        :param waybill_id: 运单ID。
        :type waybill_id: Optional[str]
        :param print_type: 本次获取的打印面单类型：0 二联单（默认），1 一联单。
        :type print_type: Optional[int]
        :returns: GetOrderResponse 对象，包含 print_html、waybill_data、order_id、delivery_id 等字段。
        :rtype: GetOrderResponse

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getorder.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/business/order/get",
            json=GetOrderRequest(
                order_id=order_id,
                openid=open_id,
                delivery_id=delivery_id,
                waybill_id=waybill_id,
                print_type=print_type,
            ).to_payload(),
            result_processor=response_parser(GetOrderResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def get_path(
        self,
        delivery_id: str,
        waybill_id: str,
        *,
        open_id: Optional[str] = None,
        order_id: Optional[str] = None,
    ) -> GetPathResponse:
        """接口英文名：getPath

        该接口用于查询运单轨迹。

        :param delivery_id: 快递公司ID，参见getAllDelivery。
        :type delivery_id: str
        :param waybill_id: 运单ID。
        :type waybill_id: str
        :param open_id: 用户openid，当add_source=2时无需填写（不发送物流服务通知）。
        :type open_id: Optional[str]
        :param order_id: 订单标识。
        :type order_id: Optional[str]
        :returns: GetPathResponse 对象，包含 open_id、delivery_id、waybill_id、path_item_num 等字段。
        :rtype: GetPathResponse

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getpath.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getpath.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/business/path/get",
            json=GetPathRequest(
                openid=open_id,
                delivery_id=delivery_id,
                waybill_id=waybill_id,
                order_id=order_id,
            ).to_payload(),
            result_processor=response_parser(GetPathResponse),
        )

    @validate_request
    async def get_printer(self) -> GetPrinterResponse:
        """接口英文名：getPrinter

        该接口用于获取打印员。

        :returns: GetPrinterResponse 对象，包含 count、open_id、tag_id_list。
        :rtype: GetPrinterResponse

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getprinter.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getprinter.md
        """
        return await self._encryptable_request(
            "GET",
            "/cgi-bin/express/business/printer/getall",
            result_processor=response_parser(GetPrinterResponse),
        )

    @validate_request
    async def get_quota(self, delivery_id: str, biz_id: str) -> GetQuotaResponse:
        """接口英文名：getQuota

        该接口用于获取电子面单余额。

        :param delivery_id: 快递公司ID，参见getAllDelivery。
        :type delivery_id: str
        :param biz_id: 快递公司客户编码。
        :type biz_id: str
        :returns: GetQuotaResponse 对象中的 quota_num 表示电子面单余额。
        :rtype: GetQuotaResponse

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getquota.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getquota.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/business/quota/get",
            json=GetQuotaRequest(delivery_id=delivery_id, biz_id=biz_id).to_payload(),
            result_processor=response_parser(GetQuotaResponse),
        )

    @validate_request
    async def test_update_order(
        self,
        biz_id: str,
        order_id: str,
        delivery_id: str,
        waybill_id: str,
        action_time: int,
        action_type: int,
        action_msg: str,
    ) -> StatusResponse:
        """接口英文名：testUpdateOrder

        该接口用于模拟更新订单状态。

        :param biz_id: 商户id,需填test_biz_id。
        :type biz_id: str
        :param order_id: 订单号。
        :type order_id: str
        :param delivery_id: 快递公司id,需填TEST。
        :type delivery_id: str
        :param waybill_id: 运单号。
        :type waybill_id: str
        :param action_time: 轨迹变化 Unix 时间戳。
        :type action_time: int
        :param action_type: 轨迹变化类型,详情查看下方其他说明。
        :type action_type: int
        :param action_msg: 轨迹变化具体信息说明,使用UTF-8编码。
        :type action_msg: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_testupdateorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_testupdateorder.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/business/test_update_order",
            json=TestUpdateOrderRequest(
                biz_id=biz_id,
                order_id=order_id,
                delivery_id=delivery_id,
                waybill_id=waybill_id,
                action_time=action_time,
                action_type=action_type,
                action_msg=action_msg,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(openid="open_id", tagid_list="tag_id_list")
    @validate_request
    async def update_printer(
        self,
        open_id: str,
        update_type: str,
        *,
        tag_id_list: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：updatePrinter

        该接口用于配置面单打印员。

        :param open_id: 打印员 openid。
        :type open_id: str
        :param update_type: 更新类型。
        :type update_type: str
        :param tag_id_list: 用于平台型小程序设置入驻方的打印员面单打印权限。
        :type tag_id_list: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_updateprinter.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_updateprinter.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/express/business/printer/update",
            json=UpdatePrinterRequest(
                openid=open_id, update_type=update_type, tagid_list=tag_id_list
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
