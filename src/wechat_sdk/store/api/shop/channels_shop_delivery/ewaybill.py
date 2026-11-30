from typing import List, Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.channels_shop_delivery.ewaybill import (
    EwaybillAddSubOrderRequest,
    EwaybillAddSubOrderResponse,
    EwaybillBatchPrintOrderRequest,
    EwaybillBatchPrintOrderResponse,
    EwaybillCancelOrderRequest,
    EwaybillCancelOrderResponse,
    EwaybillCreateOrderRequest,
    EwaybillCreateOrderResponse,
    EwaybillCreateTemplateRequest,
    EwaybillCreateTemplateResponse,
    EwaybillDeltemplateRequest,
    EwaybillGetAcctRequest,
    EwaybillGetAcctResponse,
    EwaybillGetDeliveryListRequest,
    EwaybillGetDeliveryListResponse,
    EwaybillGetOrderRequest,
    EwaybillGetOrderResponse,
    EwaybillGetTemplatebyidRequest,
    EwaybillGetTemplatebyidResponse,
    EwaybillGetTemplateConfigResponse,
    EwaybillGetTemplateRequest,
    EwaybillGetTemplateResponse,
    EwaybillPrecreateorderRequest,
    EwaybillPrecreateorderResponse,
    EwaybillPrintorderRequest,
    EwaybillUpdateCollectionInfoRequest,
    EwaybillUpdatetemplateRequest,
    GetPrintContentSupplierRequest,
    GetPrintContentSupplierResponse,
    GetServiceResultRequest,
    GetServiceResultResponse,
    StatusResponse,
)


class EwaybillAPI(StoreAPI):
    @validate_request
    def ewaybill_get_template_config(
        self,
    ) -> AccountResponse[EwaybillGetTemplateConfigResponse]:
        """接口英文名：ewaybill_get_template_config

        该接口用于获取面单标准模板。

        :returns: 包含 config 的 EwaybillGetTemplateConfigResponse 对象。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[EwaybillGetTemplateConfigResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_get_template_config.md
        """
        return self._request(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/template/config",
            result_processor=account_response_parser(EwaybillGetTemplateConfigResponse),
        )

    @validate_request
    def ewaybill_createtemplate(
        self, *, delivery_id: str, info: JSON
    ) -> AccountResponse[EwaybillCreateTemplateResponse]:
        """接口英文名：ewaybill_createtemplate

        该接口用于新增面单模板。

        :param delivery_id: 快递公司编码。
        :type delivery_id: str
        :param info: 模板信息。

            - template_name（str，模板名, 同一快递公司下不可重复）
            - template_desc（str，模板描述 默认填 "一联单标准模板"）
            - template_type（str，模板类型 默认填 "single"）
            - is_default（bool，是否为该快递公司默认模板）
            - options（对象列表，模板信息选项，总数必须为8个，顺序按照数组序）

        :type info: JSON
        :returns: EwaybillCreateTemplateResponse 对象，包含 delivery_id、template_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[EwaybillCreateTemplateResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_createtemplate.md
        """
        return self._request(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/template/create",
            json=EwaybillCreateTemplateRequest(
                delivery_id=delivery_id, info=info
            ).to_payload(),
            result_processor=account_response_parser(EwaybillCreateTemplateResponse),
        )

    @validate_request
    def ewaybill_deltemplate(
        self, *, delivery_id: str, template_id: str
    ) -> StatusResponse:
        """接口英文名：ewaybill_deltemplate

        该接口用于删除面单模版。

        :param delivery_id: 快递公司编码。
        :type delivery_id: str
        :param template_id: 模板id。
        :type template_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_deltemplate.md
        """
        return self._request(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/template/delete",
            json=EwaybillDeltemplateRequest(
                delivery_id=delivery_id, template_id=template_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def ewaybill_updatetemplate(
        self, *, delivery_id: str, info: JSON
    ) -> StatusResponse:
        """接口英文名：ewaybill_updatetemplate

        该接口用于更新面单模版。

        :param delivery_id: 快递公司编码。
        :type delivery_id: str
        :param info: 模板信息。

            - template_id（str，模板id）
            - template_name（str，模板名, 同一快递公司下不可重复）
            - template_desc（str，模板描述 默认填 "一联单标准模板"）
            - template_type（str，模板类型 默认填 "single"）
            - options（对象列表，模板信息选项，总数必须为8个，顺序按照数组序）
            - is_default（bool，是否为该快递公司默认模板）

        :type info: JSON
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_updatetemplate.md
        """
        return self._request(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/template/update",
            json=EwaybillUpdatetemplateRequest(
                delivery_id=delivery_id, info=info
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def ewaybill_gettemplate(
        self, *, delivery_id: Optional[str] = None
    ) -> AccountResponse[EwaybillGetTemplateResponse]:
        """接口英文名：ewaybill_gettemplate

        该接口用于获取面单模板信息。

        :param delivery_id: 快递公司编码。
        :type delivery_id: Optional[str]
        :returns: EwaybillGetTemplateResponse 对象中的 total_template 表示所有快递公司模板信息汇总。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[EwaybillGetTemplateResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_gettemplate.md
        """
        return self._request(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/template/get",
            json=EwaybillGetTemplateRequest(delivery_id=delivery_id).to_payload(),
            result_processor=account_response_parser(EwaybillGetTemplateResponse),
        )

    @validate_request
    def ewaybill_gettemplatebyid(
        self, *, delivery_id: str, template_id: str
    ) -> AccountResponse[EwaybillGetTemplatebyidResponse]:
        """接口英文名：ewaybill_gettemplatebyid

        该接口用于根据模板ID获取面单模板信息。

        :param delivery_id: 快递公司编码。
        :type delivery_id: str
        :param template_id: 模板id。
        :type template_id: str
        :returns: EwaybillGetTemplatebyidResponse 对象中的 template_info 表示模板信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[EwaybillGetTemplatebyidResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_gettemplatebyid.md
        """
        return self._request(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/template/getbyid",
            json=EwaybillGetTemplatebyidRequest(
                delivery_id=delivery_id, template_id=template_id
            ).to_payload(),
            result_processor=account_response_parser(EwaybillGetTemplatebyidResponse),
        )

    @validate_request
    def ewaybill_getacct(
        self,
        *,
        need_balance: bool,
        limit: int,
        delivery_id: Optional[str] = None,
        status: Optional[int] = None,
        offset: Optional[int] = 0,
        acct_id: Optional[str] = None,
    ) -> AccountResponse[EwaybillGetAcctResponse]:
        """接口英文名：ewaybill_getacct

        该接口用于查询开通的电子面单网点/账号信息。

        :param need_balance: 是否需要查询库存。
        :type need_balance: bool
        :param limit: 单次请求数量,当need_balance=true请注意设置合理的limit推荐值小于20，否则limit过大会导致接口超时无返回。
        :type limit: int
        :param delivery_id: 快递公司编码。
        :type delivery_id: Optional[str]
        :param status: 状态过滤。
        :type status: Optional[int]
        :param offset: 分页起始位置，默认0。
        :type offset: Optional[int]
        :param acct_id: 物流账号编码：每绑定一个物流商网点/月结账号分配一个acct_id。
        :type acct_id: Optional[str]
        :returns: EwaybillGetAcctResponse 对象，包含 total_num、account_list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[EwaybillGetAcctResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_getacct.md
        """
        return self._request(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/account/get",
            json=EwaybillGetAcctRequest(
                delivery_id=delivery_id,
                need_balance=need_balance,
                status=status,
                offset=offset,
                limit=limit,
                acct_id=acct_id,
            ).to_payload(),
            result_processor=account_response_parser(EwaybillGetAcctResponse),
        )

    @validate_request
    def ewaybill_getdeliverylist(
        self, *, delivery_id: Optional[str] = None, status: Optional[int] = None
    ) -> AccountResponse[EwaybillGetDeliveryListResponse]:
        """接口英文名：ewaybill_getdeliverylist

        该接口用于查询开通的快递公司列表。

        :param delivery_id: 物流服务商标识。
        :type delivery_id: Optional[str]
        :param status: 状态过滤, 不填则全选。
        :type status: Optional[int]
        :returns: EwaybillGetDeliveryListResponse 对象，包含 shop_id、list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[EwaybillGetDeliveryListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_getdeliverylist.md
        """
        return self._request(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/delivery/get",
            json=EwaybillGetDeliveryListRequest(
                delivery_id=delivery_id, status=status
            ).to_payload(),
            result_processor=account_response_parser(EwaybillGetDeliveryListResponse),
        )

    @validate_request
    def ewaybill_precreateorder(
        self,
        *,
        delivery_id: str,
        ewaybill_acct_id: str,
        sender: JSON,
        receiver: JSON,
        ec_order_list: List[JSON],
        shop_id: str,
        site_code: Optional[str] = None,
        remark: Optional[str] = None,
    ) -> AccountResponse[EwaybillPrecreateorderResponse]:
        """接口英文名：ewaybill_precreateorder

        该接口用于为电子面单预取号。

        :param delivery_id: 快递公司id。
        :type delivery_id: str
        :param ewaybill_acct_id: 物流账号客户编码：每绑定一个物流商网点/月结账号分配一个acct_id。
        :type ewaybill_acct_id: str
        :param sender: 寄件人,传明文。

            - name（str，人名）
            - mobile（str，联系电话）
            - province（str，省）
            - city（str，市）
            - county（str，区）
            - street（str，街道）
            - address（str，详细地址）

        :type sender: JSON
        :param receiver: 收件人,传小店订单内获取到的用户信息即可。

            - name（str，人名）
            - mobile（str，联系电话）
            - province（str，省）
            - city（str，市）
            - county（str，区）
            - street（str，街道）
            - address（str，详细地址）

        :type receiver: JSON
        :param ec_order_list: 订单信息。
            每个元素使用以下字段。

            - ec_order_id（数值，订单id）
            - goods_list（对象列表，订单商品信息）
            - ewaybill_order_code（str，电子面单跨店铺取号的订单密文）
            - ewaybill_order_appid（str，跨店铺取号的订单所属店铺appid）

        :type ec_order_list: List[JSON]
        :param shop_id: 面单主体ID：每个供货商分配的唯一shop_id（从ewaybill_getacct接口获取）。
        :type shop_id: str
        :param site_code: 网点编码。
        :type site_code: Optional[str]
        :param remark: 备注。
        :type remark: Optional[str]
        :returns: EwaybillPrecreateorderResponse 对象中的 ewaybill_order_id 表示电子面单订单id，用于取号接口请求参数。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[EwaybillPrecreateorderResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_precreateorder.md
        """
        return self._request(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/order/precreate",
            json=EwaybillPrecreateorderRequest(
                delivery_id=delivery_id,
                site_code=site_code,
                ewaybill_acct_id=ewaybill_acct_id,
                sender=sender,
                receiver=receiver,
                ec_order_list=ec_order_list,
                remark=remark,
                shop_id=shop_id,
            ).to_payload(),
            result_processor=account_response_parser(EwaybillPrecreateorderResponse),
        )

    @validate_request
    def ewaybill_createorder(
        self,
        *,
        ewaybill_order_id: str,
        delivery_id: str,
        ewaybill_acct_id: str,
        sender: JSON,
        receiver: JSON,
        ec_order_list: List[JSON],
        shop_id: str,
        site_code: Optional[str] = None,
        remark: Optional[str] = None,
        return_address: Optional[JSON] = None,
        template_id: Optional[str] = None,
        order_type: Optional[int] = 1,
        order_vas_list: Optional[List[JSON]] = None,
        ext_info: Optional[JSON] = None,
        delivery_info: Optional[JSON] = None,
    ) -> AccountResponse[EwaybillCreateOrderResponse]:
        """接口英文名：ewaybill_createorder

        该接口用于为电子面单申请运单号。

        :param ewaybill_order_id: 电子面单订单id，全局唯一id（从预取号接口获取或者自定义）,注意该字段类型用String传递，但是数据内容要求是Uint64。
        :type ewaybill_order_id: str
        :param delivery_id: 快递公司id，可通过获取快递公司列表查询。
        :type delivery_id: str
        :param ewaybill_acct_id: 物流账号编码：每绑定一个物流商网点/月结账号分配一个acct_id（从ewaybill_getacct接口获取）。
        :type ewaybill_acct_id: str
        :param sender: 寄件人，传明文。

            - name（str，人名）
            - mobile（str，联系电话）
            - province（str，省）
            - city（str，市）
            - county（str，区）
            - street（str，街道(收件人非必填)）
            - address（str，详细地址）

        :type sender: JSON
        :param receiver: 收件人,传小店订单内的用户收件人的信息文本即可。

            - name（str，人名）
            - mobile（str，联系电话）
            - province（str，省）
            - city（str，市）
            - county（str，区）
            - street（str，街道(收件人非必填)）
            - address（str，详细地址）

        :type receiver: JSON
        :param ec_order_list: 订单信息。
            每个元素使用以下字段。

            - ec_order_id（数值，订单id）
            - goods_list（对象列表，订单商品信息）
            - ewaybill_order_code（str，电子面单跨店铺取号的订单密钥）
            - ewaybill_order_appid（str，跨店铺取号的订单所属店铺appid）

        :type ec_order_list: List[JSON]
        :param shop_id: 面单主体ID：每个商家分配的唯一shop_id。
        :type shop_id: str
        :param site_code: 网点编码。
        :type site_code: Optional[str]
        :param remark: 备注。
        :type remark: Optional[str]
        :param return_address: 退货地址。

            - name（str，人名）
            - mobile（str，联系电话）
            - province（str，省）
            - city（str，市）
            - county（str，区）
            - street（str，街道(收件人非必填)）
            - address（str，详细地址）

        :type return_address: Optional[JSON]
        :param template_id: 如果需要获取打印报文，则填该字段。
        :type template_id: Optional[str]
        :param order_type: 支持的类型，陆续更新中，枚举值默认为1，加盟型可以不填。
        :type order_type: Optional[int]
        :param order_vas_list: 保价等增值服务。
            每个元素使用以下字段。

            - vas_type（str，增值服务类型，目前支持的增值服务）
            - vas_value（str，增值服务值, 涉及金额单位一律为分）

        :type order_vas_list: Optional[List[JSON]]
        :param ext_info: 温层等补充字段。

            - temperature_range（数值）
            - package_weight_g（数值）
            - package_space_x（数值）
            - package_space_y（数值）
            - package_space_z（数值）
            - package_volume_ccm（数值）

        :type ext_info: Optional[JSON]
        :param delivery_info: 预约上门取件、子母件等发货信息字段。

            - delivery_type（数值）
            - collected_time_begin（数值，预约上门开始时间，秒级时间戳，delivery_type=1时必填）
            - collected_time_end（数值，预约上门结束时间，秒级时间戳，delivery_type=1时必填）
            - package_quantity（数值，子母件包裹的数量,要求 2 =2则生成子母件）
            - subpackage_list（对象列表，包裹的体积和重量信息，顺丰支持该字段）

        :type delivery_info: Optional[JSON]
        :returns: EwaybillCreateOrderResponse 对象，包含 ewaybill_order_id、waybill_id、delivery_error_msg、print_info 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[EwaybillCreateOrderResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_createorder.md
        """
        return self._request(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/order/create",
            json=EwaybillCreateOrderRequest(
                ewaybill_order_id=ewaybill_order_id,
                delivery_id=delivery_id,
                site_code=site_code,
                ewaybill_acct_id=ewaybill_acct_id,
                sender=sender,
                receiver=receiver,
                ec_order_list=ec_order_list,
                remark=remark,
                shop_id=shop_id,
                return_address=return_address,
                template_id=template_id,
                order_type=order_type,
                order_vas_list=order_vas_list,
                ext_info=ext_info,
                delivery_info=delivery_info,
            ).to_payload(),
            result_processor=account_response_parser(EwaybillCreateOrderResponse),
        )

    @validate_request
    def ewaybill_addsuborder(
        self,
        *,
        ewaybill_order_id: int,
        waybill_id: str,
        delivery_id: str,
        add_package_quantity: int,
        shop_id: str,
        ewaybill_acct_id: str,
        template_id: Optional[str] = None,
        subpackage_list: Optional[List[JSON]] = None,
        sub_order_ext_info: Optional[str] = None,
    ) -> AccountResponse[EwaybillAddSubOrderResponse]:
        """接口英文名：ewaybill_addsuborder

        该接口用于为已取号的电子面单追加子件。

        :param ewaybill_order_id: 电子面单订单号。
        :type ewaybill_order_id: int
        :param waybill_id: 运单号。
        :type waybill_id: str
        :param delivery_id: 物流服务商标识。
        :type delivery_id: str
        :param add_package_quantity: 追加的包裹数量。
        :type add_package_quantity: int
        :param shop_id: 店铺标识。
        :type shop_id: str
        :param ewaybill_acct_id: 电子面单账号标识。
        :type ewaybill_acct_id: str
        :param template_id: 模板 ID。
        :type template_id: Optional[str]
        :param subpackage_list: 子包裹信息列表。
            每个元素使用以下字段。

            - weight_g（数值，商品重量，单位克）
            - space_x（数值，商品长度，单位厘米）
            - space_y（数值，商品宽度，单位厘米）
            - space_z（数值，商品高度，单位厘米）
            - package_no（str，包裹编号）

        :type subpackage_list: Optional[List[JSON]]
        :param sub_order_ext_info: 子订单扩展信息。
        :type sub_order_ext_info: Optional[str]
        :returns: EwaybillAddSubOrderResponse 对象，包含 delivery_error_msg、waybill_id、waybill_id_list、print_info 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[EwaybillAddSubOrderResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_addsuborder.md
        """
        return self._request(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/order/addsuborder",
            json=EwaybillAddSubOrderRequest(
                ewaybill_order_id=ewaybill_order_id,
                waybill_id=waybill_id,
                delivery_id=delivery_id,
                add_package_quantity=add_package_quantity,
                template_id=template_id,
                shop_id=shop_id,
                ewaybill_acct_id=ewaybill_acct_id,
                subpackage_list=subpackage_list,
                sub_order_ext_info=sub_order_ext_info,
            ).to_payload(),
            result_processor=account_response_parser(EwaybillAddSubOrderResponse),
        )

    @validate_request
    def ewaybill_cancelorder(
        self, *, ewaybill_order_id: str, delivery_id: str, waybill_id: str
    ) -> AccountResponse[EwaybillCancelOrderResponse]:
        """接口英文名：ewaybill_cancelorder

        该接口用于取消电子面单订单。

        :param ewaybill_order_id: 电子面单订单id，全局唯一id。
        :type ewaybill_order_id: str
        :param delivery_id: 快递公司id。
        :type delivery_id: str
        :param waybill_id: 快递单号。
        :type waybill_id: str
        :returns: EwaybillCancelOrderResponse 对象中的 delivery_error_msg 表示快递公司错误码。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[EwaybillCancelOrderResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_cancelorder.md
        """
        return self._request(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/order/cancel",
            json=EwaybillCancelOrderRequest(
                ewaybill_order_id=ewaybill_order_id,
                delivery_id=delivery_id,
                waybill_id=waybill_id,
            ).to_payload(),
            result_processor=account_response_parser(EwaybillCancelOrderResponse),
        )

    @validate_request
    def ewaybill_getorder(
        self, *, ewaybill_order_id: str
    ) -> AccountResponse[EwaybillGetOrderResponse]:
        """接口英文名：ewaybill_getorder

        该接口用于查询面单详情。

        :param ewaybill_order_id: 电子面单订单id，全局唯一id。
        :type ewaybill_order_id: str
        :returns: EwaybillGetOrderResponse 对象中的 order_info 表示电子面单列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[EwaybillGetOrderResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_getorder.md
        """
        return self._request(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/order/get",
            json=EwaybillGetOrderRequest(
                ewaybill_order_id=ewaybill_order_id
            ).to_payload(),
            result_processor=account_response_parser(EwaybillGetOrderResponse),
        )

    @validate_request
    def get_print_content_supplier(
        self,
        *,
        ewaybill_order_id: str,
        template_id: str,
        sub_waybill_id: Optional[str] = None,
    ) -> AccountResponse[GetPrintContentSupplierResponse]:
        """接口英文名：get_print_content_supplier

        该接口用于获取打印报文。

        :param ewaybill_order_id: 电子面单订单id，全局唯一id。
        :type ewaybill_order_id: str
        :param template_id: 模板id, 如无需使用后台模板，可直接传递template_type做为默认模板， 如‘single’。
        :type template_id: str
        :param sub_waybill_id: 子单的物流单号，不传则返回整单的打印报文。
        :type sub_waybill_id: Optional[str]
        :returns: GetPrintContentSupplierResponse 对象中的 print_info 表示电子面单打印报文，打单时传给打印机使用。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetPrintContentSupplierResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_get_print_content_supplier.md
        """
        return self._request(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/print/get",
            json=GetPrintContentSupplierRequest(
                ewaybill_order_id=ewaybill_order_id,
                template_id=template_id,
                sub_waybill_id=sub_waybill_id,
            ).to_payload(),
            result_processor=account_response_parser(GetPrintContentSupplierResponse),
        )

    @validate_request
    def ewaybill_printorder(
        self,
        *,
        ewaybill_order_id: str,
        delivery_id: str,
        waybill_id: str,
        re_print: int,
    ) -> StatusResponse:
        """接口英文名：ewaybill_printorder

        该接口用于打印成功通知。

        :param ewaybill_order_id: 电子面单订单id，全局唯一id。
        :type ewaybill_order_id: str
        :param delivery_id: 快递公司id。
        :type delivery_id: str
        :param waybill_id: 快递单号。
        :type waybill_id: str
        :param re_print: 1 补打单成功 0 首次打单成功。
        :type re_print: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_printorder.md
        """
        return self._request(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/order/print",
            json=EwaybillPrintorderRequest(
                ewaybill_order_id=ewaybill_order_id,
                delivery_id=delivery_id,
                waybill_id=waybill_id,
                re_print=re_print,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def ewaybill_batchprintorder(
        self, *, req_list: List[JSON]
    ) -> AccountResponse[EwaybillBatchPrintOrderResponse]:
        """接口英文名：ewaybill_batchprintorder

        该接口用于批量打印通知。

        :param req_list: 订单信息。
            每个元素使用以下字段。

            - ewaybill_order_id（str，电子面单订单id，全局唯一id）
            - delivery_id（str，快递公司id）
            - waybill_id（str，快递单号）
            - re_print（数值，1 补打单成功 0 首次打单成功）

        :type req_list: List[JSON]
        :returns: EwaybillBatchPrintOrderResponse 对象，包含 succ_ewaybill_order_id、fail_ewaybill_order_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[EwaybillBatchPrintOrderResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_batchprintorder.md
        """
        return self._request(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/order/batchprint",
            json=EwaybillBatchPrintOrderRequest(req_list=req_list).to_payload(),
            result_processor=account_response_parser(EwaybillBatchPrintOrderResponse),
        )

    @validate_request
    def getserviceresult(
        self, *, waybill_id: str, delivery_id: Optional[str] = None
    ) -> AccountResponse[GetServiceResultResponse]:
        """接口英文名：getserviceresult

        该接口用于查询电子面单使用的物流服务。

        :param waybill_id: 运单号。
        :type waybill_id: str
        :param delivery_id: 快递公司 ID，配合运单号精确定位面单。
        :type delivery_id: Optional[str]
        :returns: GetServiceResultResponse 对象中的 service_list 表示服务列表，无增值服务时为空。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetServiceResultResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_getserviceresult.md
        """
        return self._request(
            "POST",
            "/channels/ec/logistics/ewaybill/service/get",
            json=GetServiceResultRequest(
                waybill_id=waybill_id, delivery_id=delivery_id
            ).to_payload(),
            result_processor=account_response_parser(GetServiceResultResponse),
        )

    @validate_request
    def ewaybill_update_collection_info(
        self,
        *,
        waybill_id: str,
        order_id: int,
        sn_code: str,
        delivery_id: Optional[str] = None,
        product_id: Optional[int] = None,
        sku_id: Optional[int] = None,
        imei1_code: Optional[str] = None,
        imei2_code: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：ewaybill_update_collection_info

        该接口用于修改当面激活服务核验码。

        :param waybill_id: 快递单号。
        :type waybill_id: str
        :param order_id: 电子面单取号时关联的商品订单号（37单号）。
        :type order_id: int
        :param sn_code: 设备SN码。
        :type sn_code: str
        :param delivery_id: 快递公司ID。
        :type delivery_id: Optional[str]
        :param product_id: 商品spu_id。
        :type product_id: Optional[int]
        :param sku_id: 商品sku_id。
        :type sku_id: Optional[int]
        :param imei1_code: 设备IMEI码。
        :type imei1_code: Optional[str]
        :param imei2_code: 设备IMEI码。
        :type imei2_code: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_update_collection_info.md
        """
        return self._request(
            "POST",
            "/channels/ec/logistics/ewaybill/collection/update",
            json=EwaybillUpdateCollectionInfoRequest(
                waybill_id=waybill_id,
                delivery_id=delivery_id,
                order_id=order_id,
                product_id=product_id,
                sku_id=sku_id,
                sn_code=sn_code,
                imei1_code=imei1_code,
                imei2_code=imei2_code,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
