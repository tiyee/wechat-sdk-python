from typing import List, Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.express.express_by_business import (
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


class ExpressByBusinessAPI(MiniAppAPI):
    @validate_request
    def addorder(
        self,
        order_id: str,
        openid: str,
        delivery_id: str,
        biz_id: str,
        add_source: int,
        sender: JSON,
        receiver: JSON,
        cargo: JSON,
        shop: JSON,
        insured: JSON,
        service: JSON,
        *,
        custom_remark: Optional[str] = None,
        tagid: Optional[int] = None,
        wx_appid: Optional[str] = None,
        expect_time: Optional[int] = None,
        take_mode: Optional[int] = 0,
    ) -> AccountResponse[AddOrderResponse]:
        """接口英文名：addOrder

        该接口用于生成运单。

        :param order_id: 订单ID，须保证全局唯一，不超过512字节。
        :type order_id: str
        :param openid: 用户openid，当add_source=2时无需填写（不发送物流服务通知）。
        :type openid: str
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
            - detail_list（对象列表，货物总重量，单位是千克(kg)）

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
        :param tagid: 订单标签id，用于平台型小程序区分平台上的入驻方，tagid须与入驻方账号一一对应，非平台型小程序无需填写该字段。
        :type tagid: Optional[int]
        :param wx_appid: App或H5的appid，add_source=2时必填，需和开通了物流助手的小程序绑定同一open帐号。
        :type wx_appid: Optional[str]
        :param expect_time: Unix 时间戳, 单位秒，顺丰必须传。
        :type expect_time: Optional[int]
        :param take_mode: 分单策略，【0：线下网点签约，1：总部签约结算】，不传默认线下网点签约。
        :type take_mode: Optional[int]
        :returns: AddOrderResponse 对象，包含 order_id、waybill_id、delivery_resultcode、delivery_resultmsg 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AddOrderResponse]

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_addorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_addorder.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/business/order/add",
            json=AddOrderRequest(
                order_id=order_id,
                openid=openid,
                delivery_id=delivery_id,
                biz_id=biz_id,
                custom_remark=custom_remark,
                tagid=tagid,
                add_source=add_source,
                wx_appid=wx_appid,
                sender=sender,
                receiver=receiver,
                cargo=cargo,
                shop=shop,
                insured=insured,
                service=service,
                expect_time=expect_time,
                take_mode=take_mode,
            ).to_payload(),
            result_processor=account_response_parser(AddOrderResponse),
        )

    @validate_request
    def batchgetorder(
        self, order_list: List[JSON]
    ) -> AccountResponse[BatchGetOrderResponse]:
        """接口英文名：batchGetOrder

        该接口用于批量获取运单数据。

        :param order_list: 订单列表, 最多不能超过100个。
            每个元素使用以下字段。

            - order_id（str，订单 ID，需保证全局唯一）
            - delivery_id（str）
            - waybill_id（str，运单ID）

        :type order_list: List[JSON]
        :returns: BatchGetOrderResponse 对象中的 order_list 表示运单列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[BatchGetOrderResponse]

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_batchgetorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_batchgetorder.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/business/order/batchget",
            json=BatchGetOrderRequest(order_list=order_list).to_payload(),
            result_processor=account_response_parser(BatchGetOrderResponse),
        )

    @validate_request
    def bindaccount(
        self,
        type: str,
        biz_id: str,
        delivery_id: str,
        *,
        password: Optional[str] = None,
        remark_content: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：bindAccount

        该接口用于绑定/解绑物流账号。

        :param type: bind表示绑定，unbind表示解除绑定。
        :type type: str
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
        return self._request(
            "POST",
            "/cgi-bin/express/business/account/bind",
            json=BindAccountRequest(
                type=type,
                biz_id=biz_id,
                delivery_id=delivery_id,
                password=password,
                remark_content=remark_content,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def cancelorder(
        self,
        delivery_id: str,
        waybill_id: str,
        order_id: str,
        *,
        openid: Optional[str] = None,
    ) -> AccountResponse[CancelOrderResponse]:
        """接口英文名：cancelOrder

        该接口用于取消运单。

        :param delivery_id: 快递公司ID，参见getAllDelivery。
        :type delivery_id: str
        :param waybill_id: 运单ID。
        :type waybill_id: str
        :param order_id: 订单 ID，需保证全局唯一。
        :type order_id: str
        :param openid: 用户openid，当add_source=2时无需填写（不发送物流服务通知）。
        :type openid: Optional[str]
        :returns: CancelOrderResponse 对象，包含 delivery_resultcode、delivery_resultmsg。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CancelOrderResponse]

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_cancelorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_cancelorder.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/business/order/cancel",
            json=CancelOrderRequest(
                openid=openid,
                delivery_id=delivery_id,
                waybill_id=waybill_id,
                order_id=order_id,
            ).to_payload(),
            result_processor=account_response_parser(CancelOrderResponse),
        )

    @validate_request
    def getallaccount(self) -> AccountResponse[GetAllAccountResponse]:
        """接口英文名：getAllAccount

        该接口用于获取所有绑定的物流账号。

        :returns: GetAllAccountResponse 对象，包含 count、list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetAllAccountResponse]

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getallaccount.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getallaccount.md
        """
        return self._encryptable_request(
            "GET",
            "/cgi-bin/express/business/account/getall",
            result_processor=account_response_parser(GetAllAccountResponse),
        )

    @validate_request
    def getalldelivery(self) -> AccountResponse[GetAllDeliveryResponse]:
        """接口英文名：getAllDelivery

        该接口用于获取支持的快递公司列表。

        :returns: GetAllDeliveryResponse 对象，包含 count、data。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetAllDeliveryResponse]

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getalldelivery.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getalldelivery.md
        """
        return self._encryptable_request(
            "GET",
            "/cgi-bin/express/business/delivery/getall",
            result_processor=account_response_parser(GetAllDeliveryResponse),
        )

    @validate_request
    def getorder(
        self,
        order_id: str,
        delivery_id: str,
        *,
        openid: Optional[str] = None,
        waybill_id: Optional[str] = None,
        print_type: Optional[int] = 0,
    ) -> AccountResponse[GetOrderResponse]:
        """接口英文名：getOrder

        该接口用于获取运单数据。

        :param order_id: 订单 ID，需保证全局唯一。
        :type order_id: str
        :param delivery_id: 快递公司ID，参见getAllDelivery, 必须和waybill_id对应。
        :type delivery_id: str
        :param openid: 该参数仅在getOrder接口生效，batchGetOrder接口不生效。
        :type openid: Optional[str]
        :param waybill_id: 运单ID。
        :type waybill_id: Optional[str]
        :param print_type: 本次获取的打印面单类型：0 二联单（默认），1 一联单。
        :type print_type: Optional[int]
        :returns: GetOrderResponse 对象，包含 print_html、waybill_data、order_id、delivery_id 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetOrderResponse]

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getorder.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getorder.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/business/order/get",
            json=GetOrderRequest(
                order_id=order_id,
                openid=openid,
                delivery_id=delivery_id,
                waybill_id=waybill_id,
                print_type=print_type,
            ).to_payload(),
            result_processor=account_response_parser(GetOrderResponse),
        )

    @validate_request
    def getpath(
        self,
        delivery_id: str,
        waybill_id: str,
        *,
        openid: Optional[str] = None,
        order_id: Optional[str] = None,
    ) -> AccountResponse[GetPathResponse]:
        """接口英文名：getPath

        该接口用于查询运单轨迹。

        :param delivery_id: 快递公司ID，参见getAllDelivery。
        :type delivery_id: str
        :param waybill_id: 运单ID。
        :type waybill_id: str
        :param openid: 用户openid，当add_source=2时无需填写（不发送物流服务通知）。
        :type openid: Optional[str]
        :param order_id: 订单标识。
        :type order_id: Optional[str]
        :returns: GetPathResponse 对象，包含 openid、delivery_id、waybill_id、path_item_num 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPathResponse]

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getpath.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getpath.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/business/path/get",
            json=GetPathRequest(
                openid=openid,
                delivery_id=delivery_id,
                waybill_id=waybill_id,
                order_id=order_id,
            ).to_payload(),
            result_processor=account_response_parser(GetPathResponse),
        )

    @validate_request
    def getprinter(self) -> AccountResponse[GetPrinterResponse]:
        """接口英文名：getPrinter

        该接口用于获取打印员。

        :returns: GetPrinterResponse 对象，包含 count、openid、tagid_list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPrinterResponse]

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getprinter.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getprinter.md
        """
        return self._encryptable_request(
            "GET",
            "/cgi-bin/express/business/printer/getall",
            result_processor=account_response_parser(GetPrinterResponse),
        )

    @validate_request
    def getquota(
        self, delivery_id: str, biz_id: str
    ) -> AccountResponse[GetQuotaResponse]:
        """接口英文名：getQuota

        该接口用于获取电子面单余额。

        :param delivery_id: 快递公司ID，参见getAllDelivery。
        :type delivery_id: str
        :param biz_id: 快递公司客户编码。
        :type biz_id: str
        :returns: GetQuotaResponse 对象中的 quota_num 表示电子面单余额。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetQuotaResponse]

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getquota.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_getquota.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/business/quota/get",
            json=GetQuotaRequest(delivery_id=delivery_id, biz_id=biz_id).to_payload(),
            result_processor=account_response_parser(GetQuotaResponse),
        )

    @validate_request
    def testupdateorder(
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
        return self._request(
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

    @validate_request
    def updateprinter(
        self,
        openid: str,
        update_type: str,
        *,
        tagid_list: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：updatePrinter

        该接口用于配置面单打印员。

        :param openid: 打印员 openid。
        :type openid: str
        :param update_type: 更新类型。
        :type update_type: str
        :param tagid_list: 用于平台型小程序设置入驻方的打印员面单打印权限。
        :type tagid_list: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序（仅认证）。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_updateprinter.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/express/express-by-business/api_updateprinter.md
        """
        return self._request(
            "POST",
            "/cgi-bin/express/business/printer/update",
            json=UpdatePrinterRequest(
                openid=openid, update_type=update_type, tagid_list=tagid_list
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
