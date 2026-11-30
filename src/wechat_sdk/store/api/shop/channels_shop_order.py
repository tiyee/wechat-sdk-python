from typing import Any, List, Optional, Union

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.channels_shop_order import (
    AcceptorderaddressmodifyapplyRequest,
    ApplyrealnumberRequest,
    ApplyVirtualNumberAgainRequest,
    ApplyVirtualNumberAgainResponse,
    ApprovepreshipmentchangeskuRequest,
    ChangedeliveryinfoRequest,
    ChangemerchantnotesRequest,
    ChangeorderaddressRequest,
    ChangeorderpriceRequest,
    DecodeSensitiveInfoRequest,
    DecodeSensitiveInfoResponse,
    DelayVirtualNumberRequest,
    DelayVirtualNumberResponse,
    GetOrderListRequest,
    GetOrderListResponse,
    GetOrderRequest,
    GetOrderResponse,
    GetPresentSubOrderRequest,
    GetPresentSubOrderResponse,
    GetPreshipmentChangeSkuWaitHandleListRequest,
    GetPreshipmentChangeSkuWaitHandleListResponse,
    GetRealNumberViewAuditRequest,
    GetRealNumberViewAuditResponse,
    PresentnoteRequest,
    PrivateNumberAddPhoneRequest,
    PrivateNumberAddPhoneResponse,
    PrivateNumberGetShopPhoneRequest,
    PrivateNumberGetShopPhoneResponse,
    PrivatenumbersendverifycodeRequest,
    PullShopUserBookingListRequest,
    PullShopUserBookingListResponse,
    QueryDeliveryNegotiationRequest,
    QueryDeliveryNegotiationResponse,
    RejectorderaddressmodifyapplyRequest,
    RejectpreshipmentchangeskuRequest,
    SearchOrderRequest,
    SearchOrderResponse,
    SetBlindBoxItemRequest,
    SetBlindBoxItemResponse,
    StatusResponse,
    SubmitdeliverynegotiationRequest,
    SubmitfreshinspectinfoRequest,
)


class ChannelsShopOrderAPI(StoreAPI):
    @validate_request
    def getorderlist(
        self,
        *,
        create_time_range: Optional[JSON] = None,
        update_time_range: Optional[JSON] = None,
        status: Optional[int] = None,
        openid: Optional[str] = None,
        page_size: Optional[int] = None,
        next_key: Optional[str] = None,
    ) -> AccountResponse[GetOrderListResponse]:
        """接口英文名：getorderlist

        该接口用于获取订单列表。

        :param create_time_range: 订单创建时间范围，时间范围至少填一个。

            - start_time（数值，秒级时间戳（距离end_time不可超过7天））
            - end_time（数值，秒级时间戳（距离start_time不可超过7天））

        :type create_time_range: Optional[JSON]
        :param update_time_range: 订单更新时间范围，时间范围至少填一个。

            - start_time（数值，秒级时间戳（距离end_time不可超过7天））
            - end_time（数值，秒级时间戳（距离start_time不可超过7天））

        :type update_time_range: Optional[JSON]
        :param status: 订单状态，具体枚举值请参考下文。
        :type status: Optional[int]
        :param openid: 买家身份标识，可通过 订单下单通知、订单通知：合作帐号小程序 获取。
        :type openid: Optional[str]
        :param page_size: 每页数量(不超过100)。
        :type page_size: Optional[int]
        :param next_key: 分页参数，上一页请求返回。
        :type next_key: Optional[str]
        :returns: GetOrderListResponse 对象，包含 order_id_list、next_key、has_more。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetOrderListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_getorderlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/list/get",
            json=GetOrderListRequest(
                create_time_range=create_time_range,
                update_time_range=update_time_range,
                status=status,
                openid=openid,
                page_size=page_size,
                next_key=next_key,
            ).to_payload(),
            result_processor=account_response_parser(GetOrderListResponse),
        )

    @validate_request
    def getorder(self, *, order_id: str) -> AccountResponse[GetOrderResponse]:
        """接口英文名：getorder

        该接口用于获取订单详情。

        :param order_id: 订单 ID，可通过 获取订单列表 接口获取。
        :type order_id: str
        :returns: GetOrderResponse 对象中的 order 表示订单结构。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetOrderResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_getorder.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/get",
            json=GetOrderRequest(order_id=order_id).to_payload(),
            result_processor=account_response_parser(GetOrderResponse),
        )

    @validate_request
    def searchorder(
        self,
        *,
        search_condition: JSON,
        page_size: int,
        on_aftersale_order_exist: Optional[int] = None,
        status: Optional[int] = None,
        next_key: Optional[str] = None,
    ) -> AccountResponse[SearchOrderResponse]:
        """接口英文名：searchorder

        该接口用于按条件搜索小店订单。

        :param search_condition: 搜索条件，备注：搜索条件下的参数必须至少设置一个字段，否则接口报错。

            - title（str，商品标题关键词）
            - sku_code（str，商品编码）
            - user_name（str，收件人）
            - tel_number（str）
            - order_id（数值，选填，只搜一个订单时使用）
            - merchant_notes（str，商家备注）
            - customer_notes（str，买家备注）
            - tel_number_last4（str，收件人电话后四位）
            - address_under_review（bool，申请修改地址审核中）
            - present_order_id（str，礼物单号）

        :type search_condition: JSON
        :param page_size: 每页数量(不超过100)。
        :type page_size: int
        :param on_aftersale_order_exist: 售后筛选：省略查全部订单，0 查无进行中售后的订单，1 查至少有一笔进行中售后的订单。
        :type on_aftersale_order_exist: Optional[int]
        :param status: 订单状态。
        :type status: Optional[int]
        :param next_key: 分页参数，上一页请求返回。
        :type next_key: Optional[str]
        :returns: SearchOrderResponse 对象，包含 order_id_list、next_key、has_more。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[SearchOrderResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_searchorder.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/search",
            json=SearchOrderRequest(
                search_condition=search_condition,
                on_aftersale_order_exist=on_aftersale_order_exist,
                status=status,
                page_size=page_size,
                next_key=next_key,
            ).to_payload(),
            result_processor=account_response_parser(SearchOrderResponse),
        )

    @validate_request
    def changeorderprice(
        self,
        *,
        order_id: int,
        change_order_infos: List[JSON],
        change_express: bool,
        express_fee: Optional[int] = None,
    ) -> StatusResponse:
        """接口英文名：changeorderprice

        该接口用于修改订单价格。

        :param order_id: 订单id，可通过获取订单列表接口获取。
        :type order_id: int
        :param change_order_infos: 商品信息。
            每个元素使用以下字段。

            - product_id（数值，商品id）
            - sku_id（数值，商品sku）
            - change_price（数值，修改后的商品实付价格）

        :type change_order_infos: List[JSON]
        :param change_express: 是否修改运费。
        :type change_express: bool
        :param express_fee: 修改后的运费价格（change_express=true时要指定，不填默认为0），以分为单位。
        :type express_fee: Optional[int]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_changeorderprice.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/price/update",
            json=ChangeorderpriceRequest(
                order_id=order_id,
                change_order_infos=change_order_infos,
                change_express=change_express,
                express_fee=express_fee,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def changemerchantnotes(
        self,
        *,
        order_id: str,
        merchant_notes: str,
        merchant_notes_tag_color: Optional[int] = None,
    ) -> StatusResponse:
        """接口英文名：changemerchantnotes

        该接口用于修改订单备注。

        :param order_id: 订单id，可通过获取订单列表接口获取。
        :type order_id: str
        :param merchant_notes: 备注内容。
        :type merchant_notes: str
        :param merchant_notes_tag_color: 商家备注标签颜色。
        :type merchant_notes_tag_color: Optional[int]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_changemerchantnotes.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/merchantnotes/update",
            json=ChangemerchantnotesRequest(
                order_id=order_id,
                merchant_notes=merchant_notes,
                merchant_notes_tag_color=merchant_notes_tag_color,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def changeorderaddress(
        self, *, order_id: int, user_address: JSON
    ) -> StatusResponse:
        """接口英文名：changeorderaddress

        该接口用于修改订单地址。

        :param order_id: 订单id，可通过获取订单列表接口获取。
        :type order_id: int
        :param user_address: 新地址。

            - user_name（str，收货人姓名，订单deliver_method=0必填）
            - postal_code（str，邮编）
            - province_name（str，省份，订单deliver_method=0必填）
            - city_name（str，城市，订单deliver_method=0必填）
            - county_name（str，区）
            - detail_info（str，详细地址，订单deliver_method=0必填）
            - national_code（str，国家码）
            - tel_number（str，普通订单联系方式，订单deliver_method=0必填）
            - house_number（str，门牌号码）
            - virtual_order_tel_number（str，虚拟商品订单联系方式，虚拟商品订单必填(deliver_method=1)）

        :type user_address: JSON
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_changeorderaddress.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/address/update",
            json=ChangeorderaddressRequest(
                order_id=order_id, user_address=user_address
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def changedeliveryinfo(
        self,
        *,
        order_id: int,
        delivery_list: Optional[List[JSON]] = None,
        change_infos: Optional[List[JSON]] = None,
    ) -> StatusResponse:
        """接口英文名：changedeliveryinfo

        该接口用于修改物流信息。

        :param order_id: 订单id，可通过获取订单列表接口获取。
        :type order_id: int
        :param delivery_list: 整单物流信息，不支持拆单。
            每个元素使用以下字段。

            - deliver_type（数值，发货方式，1:自寄快递发货，目前仅支持1）
            - delivery_id（str）
            - waybill_id（str，快递单号）
            - product_infos（对象列表，包裹中的商品信息）

        :type delivery_list: Optional[List[JSON]]
        :param change_infos: 更新包裹物流信息，支持拆单。
            每个元素使用以下字段。

            - old（对象，包裹原物流信息）
            - new（对象，包裹新物流信息）

        :type change_infos: Optional[List[JSON]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_changedeliveryinfo.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/deliveryinfo/update",
            json=ChangedeliveryinfoRequest(
                order_id=order_id,
                delivery_list=delivery_list,
                change_infos=change_infos,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def acceptorderaddressmodifyapply(self, *, order_id: str) -> StatusResponse:
        """接口英文名：acceptorderaddressmodifyapply

        该接口用于同意用户修改收货地址申请。

        :param order_id: 订单id，可通过获取订单列表接口获取。
        :type order_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_acceptorderaddressmodifyapply.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/addressmodify/accept",
            json=AcceptorderaddressmodifyapplyRequest(order_id=order_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def rejectorderaddressmodifyapply(self, *, order_id: str) -> StatusResponse:
        """接口英文名：rejectorderaddressmodifyapply

        该接口用于拒绝用户修改收货地址申请。

        :param order_id: 订单 ID，可通过 获取订单列表 接口获取。
        :type order_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_rejectorderaddressmodifyapply.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/addressmodify/reject",
            json=RejectorderaddressmodifyapplyRequest(order_id=order_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def submitfreshinspectinfo(
        self, *, order_id: str, audit_items: List[JSON]
    ) -> StatusResponse:
        """接口英文名：submitfreshinspectinfo

        该接口用于上传生鲜质检信息。

        :param order_id: 订单id。
        :type order_id: str
        :param audit_items: 审核项。
            每个元素使用以下字段。

            - item_name（str，审核项名称）
            - item_value（str，图片/视频url）

        :type audit_items: List[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_submitfreshinspectinfo.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/freshinspect/submit",
            json=SubmitfreshinspectinfoRequest(
                order_id=order_id, audit_items=audit_items
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def presentnote(self, *, present_order_id: str, notes: str) -> StatusResponse:
        """接口英文名：presentnote

        该接口用于为礼物订单添加备注。

        :param present_order_id: 礼物订单ID。
        :type present_order_id: str
        :param notes: 礼物订单备注信息。
        :type notes: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_presentnote.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/presentnote/add",
            json=PresentnoteRequest(
                present_order_id=present_order_id, notes=notes
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getpresentsuborder(
        self, *, present_order_id: str
    ) -> AccountResponse[GetPresentSubOrderResponse]:
        """接口英文名：getpresentsuborder

        该接口用于获取礼物单的子单列表。

        :param present_order_id: 礼物单号。
        :type present_order_id: str
        :returns: GetPresentSubOrderResponse 对象中的 order_ids 表示订单号列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPresentSubOrderResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_getpresentsuborder.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/presentsuborder/get",
            json=GetPresentSubOrderRequest(
                present_order_id=present_order_id
            ).to_payload(),
            result_processor=account_response_parser(GetPresentSubOrderResponse),
        )

    @validate_request
    def getpreshipmentchangeskuwaithandlelist(
        self, *, page: int, page_size: int
    ) -> AccountResponse[GetPreshipmentChangeSkuWaitHandleListResponse]:
        """接口英文名：getpreshipmentchangeskuwaithandlelist

        该接口用于获取所有待发货前更换sku待处理请求。

        :param page: 分页参数。
        :type page: int
        :param page_size: 每一页需要展示的条数。
        :type page_size: int
        :returns: GetPreshipmentChangeSkuWaitHandleListResponse 对象中的 order_ids 表示等待商家处理的换款请求订单id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPreshipmentChangeSkuWaitHandleListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_getpreshipmentchangeskuwaithandlelist.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/preshipmentchangesku/get",
            json=GetPreshipmentChangeSkuWaitHandleListRequest(
                page=page, page_size=page_size
            ).to_payload(),
            result_processor=account_response_parser(
                GetPreshipmentChangeSkuWaitHandleListResponse
            ),
        )

    @validate_request
    def approvepreshipmentchangesku(self, *, order_id: str) -> StatusResponse:
        """接口英文名：approvepreshipmentchangesku

        该接口用于同意待发货前更换sku请求。

        :param order_id: 订单id。
        :type order_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_approvepreshipmentchangesku.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/preshipmentchangesku/approve",
            json=ApprovepreshipmentchangeskuRequest(order_id=order_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def rejectpreshipmentchangesku(self, *, order_id: str) -> StatusResponse:
        """接口英文名：rejectpreshipmentchangesku

        该接口用于拒绝待发货前更换sku请求。

        :param order_id: 订单id。
        :type order_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_rejectpreshipmentchangesku.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/preshipmentchangesku/reject",
            json=RejectpreshipmentchangeskuRequest(order_id=order_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def decodesensitiveinfo(
        self, *, order_id: str
    ) -> AccountResponse[DecodeSensitiveInfoResponse]:
        """接口英文名：decodesensitiveinfo

        该接口用于解密订单中的详细收货信息。

        :param order_id: 订单 id。
        :type order_id: str
        :returns: DecodeSensitiveInfoResponse 对象，包含 address_info、virtual_number_info。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DecodeSensitiveInfoResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_decodesensitiveinfo.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/sensitiveinfo/decode",
            json=DecodeSensitiveInfoRequest(order_id=order_id).to_payload(),
            result_processor=account_response_parser(DecodeSensitiveInfoResponse),
        )

    @validate_request
    def applyrealnumber(
        self,
        *,
        order_id: str,
        apply_type: int,
        apply_reason: str,
        pic_media_ids: List[Any],
    ) -> StatusResponse:
        """接口英文名：applyrealnumber

        该接口用于申请查看订单真实号码。

        :param order_id: 订单号。
        :type order_id: str
        :param apply_type: 申请原因枚举值。
        :type apply_type: int
        :param apply_reason: 申请原因。
        :type apply_reason: str
        :param pic_media_ids: 申请原因图片证明， 1-5 张。
        :type pic_media_ids: List[Any]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_applyrealnumber.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/realnumber/apply",
            json=ApplyrealnumberRequest(
                order_id=order_id,
                apply_type=apply_type,
                apply_reason=apply_reason,
                pic_media_ids=pic_media_ids,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getrealnumberviewaudit(
        self, *, order_id: str
    ) -> AccountResponse[GetRealNumberViewAuditResponse]:
        """接口英文名：getrealnumberviewaudit

        该接口用于查看订单真实号审核状态。

        :param order_id: 订单号。
        :type order_id: str
        :returns: GetRealNumberViewAuditResponse 对象，包含 apply_time、audit_state、apply_reason、task_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetRealNumberViewAuditResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_getrealnumberviewaudit.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/realnumberviewaudit/get",
            json=GetRealNumberViewAuditRequest(order_id=order_id).to_payload(),
            result_processor=account_response_parser(GetRealNumberViewAuditResponse),
        )

    @validate_request
    def applyvirtualnumberagain(
        self, *, order_id: str
    ) -> AccountResponse[ApplyVirtualNumberAgainResponse]:
        """接口英文名：applyvirtualnumberagain

        该接口用于为订单重新申请虚拟号码。

        :param order_id: 订单号。
        :type order_id: str
        :returns: ApplyVirtualNumberAgainResponse 对象，包含 virtual_number、extension、apply_quota。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ApplyVirtualNumberAgainResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_applyvirtualnumberagain.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/virtualnumber/applyagain",
            json=ApplyVirtualNumberAgainRequest(order_id=order_id).to_payload(),
            result_processor=account_response_parser(ApplyVirtualNumberAgainResponse),
        )

    @validate_request
    def delayvirtualnumber(
        self, *, order_id: str, has_delay_times: Optional[int] = 0
    ) -> AccountResponse[DelayVirtualNumberResponse]:
        """接口英文名：delayvirtualnumber

        该接口用于延长订单虚拟号的有效期。

        :param order_id: 订单号，19位数字字符串。
        :type order_id: str
        :param has_delay_times: 当前已延期次数，可通过获取订单详情接口拿到，不填默认为 0。
        :type has_delay_times: Optional[int]
        :returns: DelayVirtualNumberResponse 对象，包含 expiration、available_extend_num。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DelayVirtualNumberResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_delayvirtualnumber.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/virtualnumber/delay",
            json=DelayVirtualNumberRequest(
                order_id=order_id, has_delay_times=has_delay_times
            ).to_payload(),
            result_processor=account_response_parser(DelayVirtualNumberResponse),
        )

    @validate_request
    def privatenumberaddphone(
        self, *, mobile: str, verify_code: str, wxusername: str
    ) -> AccountResponse[PrivateNumberAddPhoneResponse]:
        """接口英文名：privatenumberaddphone

        该接口用于添加待认证的手机号。

        :param mobile: 待认证的手机号。
        :type mobile: str
        :param verify_code: 通过获取短信验证码接口获取的短信验证码。
        :type verify_code: str
        :param wxusername: 小店成员的微信号。
        :type wxusername: str
        :returns: PrivateNumberAddPhoneResponse 对象，包含 qrcode_url、status。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[PrivateNumberAddPhoneResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_privatenumberaddphone.md
        """
        return self._request(
            "POST",
            "/channels/ec/merchant/privatenumber/addphone",
            json=PrivateNumberAddPhoneRequest(
                mobile=mobile, verify_code=verify_code, wxusername=wxusername
            ).to_payload(),
            result_processor=account_response_parser(PrivateNumberAddPhoneResponse),
        )

    @validate_request
    def privatenumbersendverifycode(self, *, mobile: str) -> StatusResponse:
        """接口英文名：privatenumbersendverifycode

        该接口用于获取短信验证码。

        :param mobile: 需要实名认证的手机号。
        :type mobile: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_privatenumbersendverifycode.md
        """
        return self._request(
            "POST",
            "/channels/ec/merchant/privatenumber/sendverifycode",
            json=PrivatenumbersendverifycodeRequest(mobile=mobile).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def privatenumbergetshopphone(
        self, *, mobile: str
    ) -> AccountResponse[PrivateNumberGetShopPhoneResponse]:
        """接口英文名：PrivateNumberGetShopPhone

        该接口用于获取小店手机号认证状态。

        :param mobile: 用于查询的手机号。
        :type mobile: str
        :returns: PrivateNumberGetShopPhoneResponse 对象，包含 status、fail_reason。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[PrivateNumberGetShopPhoneResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_privatenumbergetshopphone.md
        """
        return self._request(
            "POST",
            "/channels/ec/merchant/privatenumber/getphone",
            json=PrivateNumberGetShopPhoneRequest(mobile=mobile).to_payload(),
            result_processor=account_response_parser(PrivateNumberGetShopPhoneResponse),
        )

    @validate_request
    def submitdeliverynegotiation(
        self,
        *,
        order_id: str,
        predict_delivery_time: int,
        reason: int,
        remark: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：submitdeliverynegotiation

        该接口用于提交发货协商申请。

        :param order_id: 订单ID。
        :type order_id: str
        :param predict_delivery_time: 预计发货时间(秒级时间戳)。
        :type predict_delivery_time: int
        :param reason: 协商原因。
        :type reason: int
        :param remark: 备注。
        :type remark: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_submitdeliverynegotiation.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/deliverynegotiation/submit",
            json=SubmitdeliverynegotiationRequest(
                order_id=order_id,
                predict_delivery_time=predict_delivery_time,
                reason=reason,
                remark=remark,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def querydeliverynegotiation(
        self, *, order_id_list: List[int]
    ) -> AccountResponse[QueryDeliveryNegotiationResponse]:
        """接口英文名：querydeliverynegotiation

        该接口用于获取发货协商结果。

        :param order_id_list: 订单ID数组。
        :type order_id_list: List[int]
        :returns: QueryDeliveryNegotiationResponse 对象中的 negotiation_list 表示协商结果列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[QueryDeliveryNegotiationResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_querydeliverynegotiation.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/deliverynegotiation/result/get",
            json=QueryDeliveryNegotiationRequest(
                order_id_list=order_id_list
            ).to_payload(),
            result_processor=account_response_parser(QueryDeliveryNegotiationResponse),
        )

    @validate_request
    def pullshopuserbookinglist(
        self,
        *,
        time_range_order_create: JSON,
        time_range_booking_predict: JSON,
        order_id_list: Optional[List[int]] = None,
        booking_type: Optional[int] = None,
        page_info: Optional[JSON] = None,
    ) -> AccountResponse[PullShopUserBookingListResponse]:
        """接口英文名：pullshopuserbookinglist

        该接口用于获取用户预约发货列表。

        :param time_range_order_create: 下单时间范围（间隔不超过7天）。

            - start_time（数值，时间戳（秒级））
            - end_time（数值，时间戳（秒级））

        :type time_range_order_create: JSON
        :param time_range_booking_predict: 预约发货时间范围（间隔不超过7天）。

            - start_time（数值，时间戳（秒级））
            - end_time（数值，时间戳（秒级））

        :type time_range_booking_predict: JSON
        :param order_id_list: 订单ID数组。
        :type order_id_list: Optional[List[int]]
        :param booking_type: 用户预约类型。
        :type booking_type: Optional[int]
        :param page_info: 页码信息。

            - offset（数值）
            - limit（数值，默认为20，不能超过100）
            - next_key（str，分页参数，上一页请求返回）

        :type page_info: Optional[JSON]
        :returns: PullShopUserBookingListResponse 对象，包含 record_list、next_page、total。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[PullShopUserBookingListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_pullshopuserbookinglist.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/userbooking/list",
            json=PullShopUserBookingListRequest(
                order_id_list=order_id_list,
                booking_type=booking_type,
                time_range_order_create=time_range_order_create,
                time_range_booking_predict=time_range_booking_predict,
                page_info=page_info,
            ).to_payload(),
            result_processor=account_response_parser(PullShopUserBookingListResponse),
        )

    @validate_request
    def setblindboxitem(
        self, *, order_id: str, item_list: Union[JSON, List[JSON]]
    ) -> AccountResponse[SetBlindBoxItemResponse]:
        """接口英文名：setblindboxitem

        该接口用于设置潮玩订单盲盒款式。

        :param order_id: 订单号。
        :type order_id: str
        :param item_list: 回传的盲盒款式列表。

            - product_id（str，商品id）
            - sku_id（str，商品skuid）
            - item_unique_id（str，某件商品的常量编号）
            - blind_box_item_id（str，盲盒款式id）

        :type item_list: Union[JSON, List[JSON]]
        :returns: SetBlindBoxItemResponse 对象中的 fail_item_list 表示设置失败的盲盒款式列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[SetBlindBoxItemResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_setblindboxitem.md
        """
        return self._request(
            "POST",
            "/channels/ec/order/blindboxitem/set",
            json=SetBlindBoxItemRequest(
                order_id=order_id, item_list=item_list
            ).to_payload(),
            result_processor=account_response_parser(SetBlindBoxItemResponse),
        )
