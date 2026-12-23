# Generated from src/store/api/shop/channels_shop_delivery/e_waybill.py by tools/generate_aio_api.py.
"""微信小店物流电子面单接口."""

from typing import List, Optional

from .....core.request import JSON, renamed_keywords, validate_request
from .....core.responses import response_parser
from ....models.shop.channels_shop_delivery.e_waybill import (
    EWaybillAddSubOrderRequest,
    EWaybillAddSubOrderResponse,
    EWaybillBatchPrintOrderRequest,
    EWaybillBatchPrintOrderResponse,
    EWaybillCancelOrderRequest,
    EWaybillCancelOrderResponse,
    EWaybillCreateOrderRequest,
    EWaybillCreateOrderResponse,
    EWaybillCreateTemplateRequest,
    EWaybillCreateTemplateResponse,
    EWaybillDelTemplateRequest,
    EWaybillGetAcctRequest,
    EWaybillGetAcctResponse,
    EWaybillGetDeliveryListRequest,
    EWaybillGetDeliveryListResponse,
    EWaybillGetOrderRequest,
    EWaybillGetOrderResponse,
    EWaybillGetTemplateByIdRequest,
    EWaybillGetTemplateByIdResponse,
    EWaybillGetTemplateConfigResponse,
    EWaybillGetTemplateRequest,
    EWaybillGetTemplateResponse,
    EWaybillPreCreateOrderRequest,
    EWaybillPreCreateOrderResponse,
    EWaybillPrintOrderRequest,
    EWaybillUpdateCollectionInfoRequest,
    EWaybillUpdateTemplateRequest,
    GetPrintContentSupplierRequest,
    GetPrintContentSupplierResponse,
    GetServiceResultRequest,
    GetServiceResultResponse,
    StatusResponse,
)
from ..._api import StoreAPI


class EWaybillAPI(StoreAPI):
    """微信小店物流电子面单接口."""

    @validate_request
    async def e_waybill_get_template_config(
        self,
    ) -> EWaybillGetTemplateConfigResponse:
        """接口英文名：ewaybill_get_template_config.

        该接口用于获取面单标准模板。

        Returns:
            EWaybillGetTemplateConfigResponse: 包含 config 的 EWaybillGetTemplateConfigResponse 对象。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_get_template_config.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/template/config",
            result_processor=response_parser(EWaybillGetTemplateConfigResponse),
        )

    @validate_request
    async def e_waybill_create_template(
        self, *, delivery_id: str, info: JSON
    ) -> EWaybillCreateTemplateResponse:
        """接口英文名：ewaybill_createtemplate.

        该接口用于新增面单模板。

        Args:
            delivery_id (str): 快递公司编码。
            info (JSON): 模板信息。

                - template_name（str，模板名, 同一快递公司下不可重复）
                - template_desc（str，模板描述 默认填 "一联单标准模板"）
                - template_type（str，模板类型 默认填 "single"）
                - is_default（bool，是否为该快递公司默认模板）
                - options（对象列表，模板信息选项，总数必须为8个，顺序按照数组序）

        Returns:
            EWaybillCreateTemplateResponse: 包含 delivery_id、template_id。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_createtemplate.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/template/create",
            json=EWaybillCreateTemplateRequest(
                delivery_id=delivery_id, info=info
            ).to_payload(),
            result_processor=response_parser(EWaybillCreateTemplateResponse),
        )

    @validate_request
    async def e_waybill_del_template(
        self, *, delivery_id: str, template_id: str
    ) -> StatusResponse:
        """接口英文名：ewaybill_deltemplate.

        该接口用于删除面单模版。

        Args:
            delivery_id (str): 快递公司编码。
            template_id (str): 模板id。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_deltemplate.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/template/delete",
            json=EWaybillDelTemplateRequest(
                delivery_id=delivery_id, template_id=template_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def e_waybill_update_template(
        self, *, delivery_id: str, info: JSON
    ) -> StatusResponse:
        """接口英文名：ewaybill_updatetemplate.

        该接口用于更新面单模版。

        Args:
            delivery_id (str): 快递公司编码。
            info (JSON): 模板信息。

                - template_id（str，模板id）
                - template_name（str，模板名, 同一快递公司下不可重复）
                - template_desc（str，模板描述 默认填 "一联单标准模板"）
                - template_type（str，模板类型 默认填 "single"）
                - options（对象列表，模板信息选项，总数必须为8个，顺序按照数组序）
                - is_default（bool，是否为该快递公司默认模板）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_updatetemplate.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/template/update",
            json=EWaybillUpdateTemplateRequest(
                delivery_id=delivery_id, info=info
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def e_waybill_get_template(
        self, *, delivery_id: Optional[str] = None
    ) -> EWaybillGetTemplateResponse:
        """接口英文名：ewaybill_gettemplate.

        该接口用于获取面单模板信息。

        Args:
            delivery_id (Optional[str]): 快递公司编码。

        Returns:
            EWaybillGetTemplateResponse: total_template 表示所有快递公司模板信息汇总。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_gettemplate.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/template/get",
            json=EWaybillGetTemplateRequest(delivery_id=delivery_id).to_payload(),
            result_processor=response_parser(EWaybillGetTemplateResponse),
        )

    @validate_request
    async def e_waybill_get_template_by_id(
        self, *, delivery_id: str, template_id: str
    ) -> EWaybillGetTemplateByIdResponse:
        """接口英文名：ewaybill_gettemplatebyid.

        该接口用于根据模板ID获取面单模板信息。

        Args:
            delivery_id (str): 快递公司编码。
            template_id (str): 模板id。

        Returns:
            EWaybillGetTemplateByIdResponse: template_info 表示模板信息。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_gettemplatebyid.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/template/getbyid",
            json=EWaybillGetTemplateByIdRequest(
                delivery_id=delivery_id, template_id=template_id
            ).to_payload(),
            result_processor=response_parser(EWaybillGetTemplateByIdResponse),
        )

    @validate_request
    async def e_waybill_get_acct(
        self,
        *,
        need_balance: bool,
        limit: int,
        delivery_id: Optional[str] = None,
        status: Optional[int] = None,
        offset: Optional[int] = 0,
        acct_id: Optional[str] = None,
    ) -> EWaybillGetAcctResponse:
        """接口英文名：ewaybill_getacct.

        该接口用于查询开通的电子面单网点/账号信息。

        Args:
            need_balance (bool): 是否需要查询库存。
            limit (int): 单次请求数量,当need_balance=true请注意设置合理的limit推荐值小于20，否则limit过大会导致接口超时无返回。
            delivery_id (Optional[str]): 快递公司编码。
            status (Optional[int]): 状态过滤。
            offset (Optional[int]): 分页起始位置，默认0。
            acct_id (Optional[str]): 物流账号编码：每绑定一个物流商网点/月结账号分配一个acct_id。

        Returns:
            EWaybillGetAcctResponse: 包含 total_num、account_list。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_getacct.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/account/get",
            json=EWaybillGetAcctRequest(
                delivery_id=delivery_id,
                need_balance=need_balance,
                status=status,
                offset=offset,
                limit=limit,
                acct_id=acct_id,
            ).to_payload(),
            result_processor=response_parser(EWaybillGetAcctResponse),
        )

    @validate_request
    async def e_waybill_get_delivery_list(
        self, *, delivery_id: Optional[str] = None, status: Optional[int] = None
    ) -> EWaybillGetDeliveryListResponse:
        """接口英文名：ewaybill_getdeliverylist.

        该接口用于查询开通的快递公司列表。

        Args:
            delivery_id (Optional[str]): 物流服务商标识。
            status (Optional[int]): 状态过滤, 不填则全选。

        Returns:
            EWaybillGetDeliveryListResponse: 包含 shop_id、list。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_getdeliverylist.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/delivery/get",
            json=EWaybillGetDeliveryListRequest(
                delivery_id=delivery_id, status=status
            ).to_payload(),
            result_processor=response_parser(EWaybillGetDeliveryListResponse),
        )

    @renamed_keywords(ewaybill_acct_id="e_waybill_acct_id")
    @validate_request
    async def e_waybill_pre_create_order(
        self,
        *,
        delivery_id: str,
        e_waybill_acct_id: str,
        sender: JSON,
        receiver: JSON,
        ec_order_list: List[JSON],
        shop_id: str,
        site_code: Optional[str] = None,
        remark: Optional[str] = None,
    ) -> EWaybillPreCreateOrderResponse:
        """接口英文名：ewaybill_precreateorder.

        该接口用于为电子面单预取号。

        Args:
            delivery_id (str): 快递公司id。
            e_waybill_acct_id (str): 物流账号客户编码：每绑定一个物流商网点/月结账号分配一个acct_id。
            sender (JSON): 寄件人,传明文。

                - name（str，人名）
                - mobile（str，联系电话）
                - province（str，省）
                - city（str，市）
                - county（str，区）
                - street（str，街道）
                - address（str，详细地址）
            receiver (JSON): 收件人,传小店订单内获取到的用户信息即可。

                - name（str，人名）
                - mobile（str，联系电话）
                - province（str，省）
                - city（str，市）
                - county（str，区）
                - street（str，街道）
                - address（str，详细地址）
            ec_order_list (List[JSON]): 订单信息。
                每个元素使用以下字段。

                - ec_order_id（数值，订单id）
                - goods_list（对象列表，订单商品信息）
                - ewaybill_order_code（str，电子面单跨店铺取号的订单密文）
                - ewaybill_order_appid（str，跨店铺取号的订单所属店铺appid）
            shop_id (str): 面单主体ID：每个供货商分配的唯一shop_id（从ewaybill_getacct接口获取）。
            site_code (Optional[str]): 网点编码。
            remark (Optional[str]): 备注。

        Returns:
            EWaybillPreCreateOrderResponse: e_waybill_order_id 表示电子面单订单id，用于取号接口请求参数。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_precreateorder.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/order/precreate",
            json=EWaybillPreCreateOrderRequest(
                delivery_id=delivery_id,
                site_code=site_code,
                ewaybill_acct_id=e_waybill_acct_id,
                sender=sender,
                receiver=receiver,
                ec_order_list=ec_order_list,
                remark=remark,
                shop_id=shop_id,
            ).to_payload(),
            result_processor=response_parser(EWaybillPreCreateOrderResponse),
        )

    @renamed_keywords(
        ewaybill_order_id="e_waybill_order_id", ewaybill_acct_id="e_waybill_acct_id"
    )
    @validate_request
    async def e_waybill_create_order(
        self,
        *,
        e_waybill_order_id: str,
        delivery_id: str,
        e_waybill_acct_id: str,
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
    ) -> EWaybillCreateOrderResponse:
        """接口英文名：ewaybill_createorder.

        该接口用于为电子面单申请运单号。

        Args:
            e_waybill_order_id (str): 电子面单订单id，全局唯一id（从预取号接口获取或者自定义）,注意该字段类型用String传递，但是数据内容要求是Uint64。
            delivery_id (str): 快递公司id，可通过获取快递公司列表查询。
            e_waybill_acct_id (str): 物流账号编码：每绑定一个物流商网点/月结账号分配一个acct_id（从ewaybill_getacct接口获取）。
            sender (JSON): 寄件人，传明文。

                - name（str，人名）
                - mobile（str，联系电话）
                - province（str，省）
                - city（str，市）
                - county（str，区）
                - street（str，街道(收件人非必填)）
                - address（str，详细地址）
            receiver (JSON): 收件人,传小店订单内的用户收件人的信息文本即可。

                - name（str，人名）
                - mobile（str，联系电话）
                - province（str，省）
                - city（str，市）
                - county（str，区）
                - street（str，街道(收件人非必填)）
                - address（str，详细地址）
            ec_order_list (List[JSON]): 订单信息。
                每个元素使用以下字段。

                - ec_order_id（数值，订单id）
                - goods_list（对象列表，订单商品信息）
                - ewaybill_order_code（str，电子面单跨店铺取号的订单密钥）
                - ewaybill_order_appid（str，跨店铺取号的订单所属店铺appid）
            shop_id (str): 面单主体ID：每个商家分配的唯一shop_id。
            site_code (Optional[str]): 网点编码。
            remark (Optional[str]): 备注。
            return_address (Optional[JSON]): 退货地址。

                - name（str，人名）
                - mobile（str，联系电话）
                - province（str，省）
                - city（str，市）
                - county（str，区）
                - street（str，街道(收件人非必填)）
                - address（str，详细地址）
            template_id (Optional[str]): 如果需要获取打印报文，则填该字段。
            order_type (Optional[int]): 支持的类型，陆续更新中，枚举值默认为1，加盟型可以不填。
            order_vas_list (Optional[List[JSON]]): 保价等增值服务。
                每个元素使用以下字段。

                - vas_type（str，增值服务类型，目前支持的增值服务）
                - vas_value（str，增值服务值, 涉及金额单位一律为分）
            ext_info (Optional[JSON]): 温层等补充字段。

                - temperature_range（数值）
                - package_weight_g（数值）
                - package_space_x（数值）
                - package_space_y（数值）
                - package_space_z（数值）
                - package_volume_ccm（数值）
            delivery_info (Optional[JSON]): 预约上门取件、子母件等发货信息字段。

                - delivery_type（数值）
                - collected_time_begin（数值，预约上门开始时间，秒级时间戳，delivery_type=1时必填）
                - collected_time_end（数值，预约上门结束时间，秒级时间戳，delivery_type=1时必填）
                - package_quantity（数值，子母件包裹的数量,要求 2 =2则生成子母件）
                - subpackage_list（对象列表，包裹的体积和重量信息，顺丰支持该字段）

        Returns:
            EWaybillCreateOrderResponse: 包含 e_waybill_order_id、waybill_id、delivery_error_msg、print_info 等字段。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_createorder.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/order/create",
            json=EWaybillCreateOrderRequest(
                ewaybill_order_id=e_waybill_order_id,
                delivery_id=delivery_id,
                site_code=site_code,
                ewaybill_acct_id=e_waybill_acct_id,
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
            result_processor=response_parser(EWaybillCreateOrderResponse),
        )

    @renamed_keywords(
        ewaybill_order_id="e_waybill_order_id", ewaybill_acct_id="e_waybill_acct_id"
    )
    @validate_request
    async def e_waybill_add_sub_order(
        self,
        *,
        e_waybill_order_id: int,
        waybill_id: str,
        delivery_id: str,
        add_package_quantity: int,
        shop_id: str,
        e_waybill_acct_id: str,
        template_id: Optional[str] = None,
        subpackage_list: Optional[List[JSON]] = None,
        sub_order_ext_info: Optional[str] = None,
    ) -> EWaybillAddSubOrderResponse:
        """接口英文名：ewaybill_addsuborder.

        该接口用于为已取号的电子面单追加子件。

        Args:
            e_waybill_order_id (int): 电子面单订单号。
            waybill_id (str): 运单号。
            delivery_id (str): 物流服务商标识。
            add_package_quantity (int): 追加的包裹数量。
            shop_id (str): 店铺标识。
            e_waybill_acct_id (str): 电子面单账号标识。
            template_id (Optional[str]): 模板 ID。
            subpackage_list (Optional[List[JSON]]): 子包裹信息列表。
                每个元素使用以下字段。

                - weight_g（数值，商品重量，单位克）
                - space_x（数值，商品长度，单位厘米）
                - space_y（数值，商品宽度，单位厘米）
                - space_z（数值，商品高度，单位厘米）
                - package_no（str，包裹编号）
            sub_order_ext_info (Optional[str]): 子订单扩展信息。

        Returns:
            EWaybillAddSubOrderResponse: 包含 delivery_error_msg、waybill_id、waybill_id_list、print_info 等字段。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_addsuborder.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/order/addsuborder",
            json=EWaybillAddSubOrderRequest(
                ewaybill_order_id=e_waybill_order_id,
                waybill_id=waybill_id,
                delivery_id=delivery_id,
                add_package_quantity=add_package_quantity,
                template_id=template_id,
                shop_id=shop_id,
                ewaybill_acct_id=e_waybill_acct_id,
                subpackage_list=subpackage_list,
                sub_order_ext_info=sub_order_ext_info,
            ).to_payload(),
            result_processor=response_parser(EWaybillAddSubOrderResponse),
        )

    @renamed_keywords(ewaybill_order_id="e_waybill_order_id")
    @validate_request
    async def e_waybill_cancel_order(
        self, *, e_waybill_order_id: str, delivery_id: str, waybill_id: str
    ) -> EWaybillCancelOrderResponse:
        """接口英文名：ewaybill_cancelorder.

        该接口用于取消电子面单订单。

        Args:
            e_waybill_order_id (str): 电子面单订单id，全局唯一id。
            delivery_id (str): 快递公司id。
            waybill_id (str): 快递单号。

        Returns:
            EWaybillCancelOrderResponse: delivery_error_msg 表示快递公司错误码。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_cancelorder.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/order/cancel",
            json=EWaybillCancelOrderRequest(
                ewaybill_order_id=e_waybill_order_id,
                delivery_id=delivery_id,
                waybill_id=waybill_id,
            ).to_payload(),
            result_processor=response_parser(EWaybillCancelOrderResponse),
        )

    @renamed_keywords(ewaybill_order_id="e_waybill_order_id")
    @validate_request
    async def e_waybill_get_order(
        self, *, e_waybill_order_id: str
    ) -> EWaybillGetOrderResponse:
        """接口英文名：ewaybill_getorder.

        该接口用于查询面单详情。

        Args:
            e_waybill_order_id (str): 电子面单订单id，全局唯一id。

        Returns:
            EWaybillGetOrderResponse: order_info 表示电子面单列表。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_getorder.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/order/get",
            json=EWaybillGetOrderRequest(
                ewaybill_order_id=e_waybill_order_id
            ).to_payload(),
            result_processor=response_parser(EWaybillGetOrderResponse),
        )

    @renamed_keywords(ewaybill_order_id="e_waybill_order_id")
    @validate_request
    async def get_print_content_supplier(
        self,
        *,
        e_waybill_order_id: str,
        template_id: str,
        sub_waybill_id: Optional[str] = None,
    ) -> GetPrintContentSupplierResponse:
        """接口英文名：get_print_content_supplier.

        该接口用于获取打印报文。

        Args:
            e_waybill_order_id (str): 电子面单订单id，全局唯一id。
            template_id (str): 模板id, 如无需使用后台模板，可直接传递template_type做为默认模板， 如‘single’。
            sub_waybill_id (Optional[str]): 子单的物流单号，不传则返回整单的打印报文。

        Returns:
            GetPrintContentSupplierResponse: print_info 表示电子面单打印报文，打单时传给打印机使用。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_get_print_content_supplier.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/print/get",
            json=GetPrintContentSupplierRequest(
                ewaybill_order_id=e_waybill_order_id,
                template_id=template_id,
                sub_waybill_id=sub_waybill_id,
            ).to_payload(),
            result_processor=response_parser(GetPrintContentSupplierResponse),
        )

    @renamed_keywords(ewaybill_order_id="e_waybill_order_id")
    @validate_request
    async def e_waybill_print_order(
        self,
        *,
        e_waybill_order_id: str,
        delivery_id: str,
        waybill_id: str,
        re_print: int,
    ) -> StatusResponse:
        """接口英文名：ewaybill_printorder.

        该接口用于打印成功通知。

        Args:
            e_waybill_order_id (str): 电子面单订单id，全局唯一id。
            delivery_id (str): 快递公司id。
            waybill_id (str): 快递单号。
            re_print (int): 1 补打单成功 0 首次打单成功。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_printorder.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/order/print",
            json=EWaybillPrintOrderRequest(
                ewaybill_order_id=e_waybill_order_id,
                delivery_id=delivery_id,
                waybill_id=waybill_id,
                re_print=re_print,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def e_waybill_batch_print_order(
        self, *, req_list: List[JSON]
    ) -> EWaybillBatchPrintOrderResponse:
        """接口英文名：ewaybill_batchprintorder.

        该接口用于批量打印通知。

        Args:
            req_list (List[JSON]): 订单信息。
                每个元素使用以下字段。

                - ewaybill_order_id（str，电子面单订单id，全局唯一id）
                - delivery_id（str，快递公司id）
                - waybill_id（str，快递单号）
                - re_print（数值，1 补打单成功 0 首次打单成功）

        Returns:
            EWaybillBatchPrintOrderResponse: 包含 succ_e_waybill_order_id、fail_e_waybill_order_id。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_batchprintorder.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/logistics/ewaybill/biz/order/batchprint",
            json=EWaybillBatchPrintOrderRequest(req_list=req_list).to_payload(),
            result_processor=response_parser(EWaybillBatchPrintOrderResponse),
        )

    @validate_request
    async def get_service_result(
        self, *, waybill_id: str, delivery_id: Optional[str] = None
    ) -> GetServiceResultResponse:
        """接口英文名：getserviceresult.

        该接口用于查询电子面单使用的物流服务。

        Args:
            waybill_id (str): 运单号。
            delivery_id (Optional[str]): 快递公司 ID，配合运单号精确定位面单。

        Returns:
            GetServiceResultResponse: service_list 表示服务列表，无增值服务时为空。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_getserviceresult.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/logistics/ewaybill/service/get",
            json=GetServiceResultRequest(
                waybill_id=waybill_id, delivery_id=delivery_id
            ).to_payload(),
            result_processor=response_parser(GetServiceResultResponse),
        )

    @validate_request
    async def e_waybill_update_collection_info(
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
        """接口英文名：ewaybill_update_collection_info.

        该接口用于修改当面激活服务核验码。

        Args:
            waybill_id (str): 快递单号。
            order_id (int): 电子面单取号时关联的商品订单号（37单号）。
            sn_code (str): 设备SN码。
            delivery_id (Optional[str]): 快递公司ID。
            product_id (Optional[int]): 商品spu_id。
            sku_id (Optional[int]): 商品sku_id。
            imei1_code (Optional[str]): 设备IMEI码。
            imei2_code (Optional[str]): 设备IMEI码。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_update_collection_info.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/logistics/ewaybill/collection/update",
            json=EWaybillUpdateCollectionInfoRequest(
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
