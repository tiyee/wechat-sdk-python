"""视频号本地生活售后单查询的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
)
from ....core.models import StatusResponse as StatusResponse


class GetAfterSaleOrderAfterSaleOrderProductInfoGiftProductList(BaseResponse):
    """赠品信息条目.

    Attributes:
        product_id: 商品spuid。
        sku_id: 商品skuid。
        count: 退款数量。
        sku_code: 商品skucode。
        task_id: 任务标识。
    """

    product_id: Optional[str] = Field(None, description="商品spuid")
    sku_id: Optional[str] = Field(None, description="商品skuid")
    count: Optional[int] = Field(None, description="退款数量")
    sku_code: Optional[str] = Field(None, description="商品skucode")
    task_id: Optional[int] = Field(None, description="任务标识")


class GetAfterSaleOrderAfterSaleOrderProductInfoVoucherListTimesList(BaseResponse):
    """次卡次数明细条目.

    Attributes:
        serial_id: 次卡id（次级别key）。
        amount: 退款金额，单位分。
    """

    serial_id: Optional[str] = Field(None, description="次卡id（次级别key）")
    amount: Optional[int] = Field(None, description="退款金额，单位分")


class GetAfterSaleOrderAfterSaleOrderProductInfoVoucherList(BaseResponse):
    """本地生活券退款明细条目.

    Attributes:
        vourcher_code: 本地券券码（券级别key）。
        amount: 券退款金额，单位分。
        times_list: 次卡次数明细（仅次卡券有值，普通券为空）。
    """

    vourcher_code: Optional[str] = Field(None, description="本地券券码（券级别key）")
    amount: Optional[int] = Field(None, description="券退款金额，单位分")
    times_list: Optional[
        list[GetAfterSaleOrderAfterSaleOrderProductInfoVoucherListTimesList]
    ] = Field(None, description="次卡次数明细（仅次卡券有值，普通券为空）")


class GetAfterSaleOrderAfterSaleOrderProductInfo(BaseResponse):
    """售后相关商品信息.

    Attributes:
        product_id: 商品spuid。
        sku_id: 商品skuid。
        count: 售后数量。
        fast_refund: 是否极速退款。
        gift_product_list: 赠品信息。
        sku_code: 商品skucode。
        voucher_list: 本地生活券退款明细。
    """

    product_id: Optional[str] = Field(None, description="商品spuid")
    sku_id: Optional[str] = Field(None, description="商品skuid")
    count: Optional[int] = Field(None, description="售后数量")
    fast_refund: Optional[bool] = Field(None, description="是否极速退款")
    gift_product_list: Optional[
        list[GetAfterSaleOrderAfterSaleOrderProductInfoGiftProductList]
    ] = Field(None, description="赠品信息")
    sku_code: Optional[str] = Field(None, description="商品skucode")
    voucher_list: Optional[
        list[GetAfterSaleOrderAfterSaleOrderProductInfoVoucherList]
    ] = Field(None, description="本地生活券退款明细")


class GetAfterSaleOrderAfterSaleOrderRefundInfo(BaseResponse):
    """退款详情.

    Attributes:
        amount: 退款金额（分）。
        refund_reason: 标明售后单退款直接原因。
        platform_discount_return_amount: 平台优惠退款金额。
        is_low_price_insurance_refund: 是否使用运费险小额保障退款。
        is_final_refund_by_insurance: 是否最终由运费险出资。
    """

    amount: Optional[JSONNumber] = Field(None, description="退款金额（分）")
    refund_reason: Optional[JSONNumber] = Field(
        None, description="标明售后单退款直接原因"
    )
    platform_discount_return_amount: Optional[JSONNumber] = Field(
        None, description="平台优惠退款金额"
    )
    is_low_price_insurance_refund: Optional[bool] = Field(
        None, description="是否使用运费险小额保障退款"
    )
    is_final_refund_by_insurance: Optional[bool] = Field(
        None, description="是否最终由运费险出资"
    )


class GetAfterSaleOrderAfterSaleOrderReturnInfoAddressInfo(BaseResponse):
    """退货地址信息.

    Attributes:
        user_name: 收货人姓名。
        postal_code: 邮编。
        province_name: 国标收货地址第一级地址。
        city_name: 国标收货地址第二级地址。
        county_name: 国标收货地址第三级地址。
        detail_info: 详细收货地址信息。
        national_code: 收货地址国家码。
        tel_number: 收货人手机号码。
        house_number: 门牌号。
    """

    user_name: Optional[str] = Field(None, description="收货人姓名")
    postal_code: Optional[str] = Field(None, description="邮编")
    province_name: Optional[str] = Field(None, description="国标收货地址第一级地址")
    city_name: Optional[str] = Field(None, description="国标收货地址第二级地址")
    county_name: Optional[str] = Field(None, description="国标收货地址第三级地址")
    detail_info: Optional[str] = Field(None, description="详细收货地址信息")
    national_code: Optional[str] = Field(None, description="收货地址国家码")
    tel_number: Optional[str] = Field(None, description="收货人手机号码")
    house_number: Optional[str] = Field(None, description="门牌号")


class GetAfterSaleOrderAfterSaleOrderReturnInfo(BaseResponse):
    """用户退货信息.

    Attributes:
        waybill_id: 快递单号。
        delivery_id: 物流公司id。
        delivery_name: 物流公司名称。
        return_type: 退回方式：0-无物流 1-自行寄回 2-上门取件。
        address_info: 退货地址信息。
    """

    waybill_id: Optional[str] = Field(None, description="快递单号")
    delivery_id: Optional[str] = Field(None, description="物流公司id")
    delivery_name: Optional[str] = Field(None, description="物流公司名称")
    return_type: Optional[int] = Field(
        None, description="退回方式：0-无物流 1-自行寄回 2-上门取件"
    )
    address_info: Optional[GetAfterSaleOrderAfterSaleOrderReturnInfoAddressInfo] = (
        Field(None, description="退货地址信息")
    )


class GetAfterSaleOrderAfterSaleOrderMerchantUploadInfo(BaseResponse):
    """商家上传信息.

    Attributes:
        reject_reason: 拒绝原因。
        refund_certificates: 退款凭证。
    """

    reject_reason: Optional[str] = Field(None, description="拒绝原因")
    refund_certificates: Optional[list[JSONValue]] = Field(None, description="退款凭证")


class GetAfterSaleOrderAfterSaleOrderRefundResp(BaseResponse):
    """微信支付退款的响应的字段.

    Attributes:
        code: 错误码。
        ret: 状态码。
        message: 描述。
    """

    code: Optional[str] = Field(None, description="错误码")
    ret: Optional[JSONNumber] = Field(None, description="状态码")
    message: Optional[str] = Field(None, description="描述")


class GetAfterSaleOrderAfterSaleOrderExchangeProductInfo(BaseResponse):
    """换货相关商品信息.

    Attributes:
        product_id: 商品spuid。
        old_sku_id: 旧商品skuid。
        new_sku_id: 新商品skuid。
        product_cnt: 数量。
        old_sku_price: 旧商品价格。
        new_sku_price: 新商品价格。
        old_sku_code: 旧商品skucode。
        new_sku_code: 新商品skucode。
    """

    product_id: Optional[str] = Field(None, description="商品spuid")
    old_sku_id: Optional[str] = Field(None, description="旧商品skuid")
    new_sku_id: Optional[str] = Field(None, description="新商品skuid")
    product_cnt: Optional[int] = Field(None, description="数量")
    old_sku_price: Optional[int] = Field(None, description="旧商品价格")
    new_sku_price: Optional[int] = Field(None, description="新商品价格")
    old_sku_code: Optional[str] = Field(None, description="旧商品skucode")
    new_sku_code: Optional[str] = Field(None, description="新商品skucode")


class GetAfterSaleOrderAfterSaleOrderExchangeDeliveryInfoUserAddressInfo(BaseResponse):
    """地址信息.

    Attributes:
        user_name: 脱敏后的收货人姓名，订单deliver_method=0必填。
        postal_code: 邮编。
        province_name: 省份，订单deliver_method=0必填。
        city_name: 城市，订单deliver_method=0必填。
        county_name: 区。
        detail_info: 详细地址，订单deliver_method=0必填。
        national_code: 国家码。
        tel_number: 普通订单联系方式，订单deliver_method=0必填。
        house_number: 门牌号码。
        virtual_order_tel_number: 虚拟商品订单联系方式，虚拟商品订单必填(deliver_method=1)。
    """

    user_name: Optional[str] = Field(
        None, description="脱敏后的收货人姓名，订单deliver_method=0必填"
    )
    postal_code: Optional[str] = Field(None, description="邮编")
    province_name: Optional[str] = Field(
        None, description="省份，订单deliver_method=0必填"
    )
    city_name: Optional[str] = Field(None, description="城市，订单deliver_method=0必填")
    county_name: Optional[str] = Field(None, description="区")
    detail_info: Optional[str] = Field(
        None, description="详细地址，订单deliver_method=0必填"
    )
    national_code: Optional[str] = Field(None, description="国家码")
    tel_number: Optional[str] = Field(
        None, description="普通订单联系方式，订单deliver_method=0必填"
    )
    house_number: Optional[str] = Field(None, description="门牌号码")
    virtual_order_tel_number: Optional[str] = Field(
        None, description="虚拟商品订单联系方式，虚拟商品订单必填(deliver_method=1)"
    )


class GetAfterSaleOrderAfterSaleOrderExchangeDeliveryInfo(BaseResponse):
    """换货相关物流信息.

    Attributes:
        waybill_id: 快递单号。
        delivery_id: 物流公司id。
        delivery_name: 物流公司名称。
        user_address_info: 地址信息。
    """

    waybill_id: Optional[str] = Field(None, description="快递单号")
    delivery_id: Optional[str] = Field(None, description="物流公司id")
    delivery_name: Optional[str] = Field(None, description="物流公司名称")
    user_address_info: Optional[
        GetAfterSaleOrderAfterSaleOrderExchangeDeliveryInfoUserAddressInfo
    ] = Field(None, description="地址信息")


class GetAfterSaleOrderAfterSaleOrderVirtualTelNumInfo(BaseResponse):
    """虚拟号码信息.

    Attributes:
        virtual_tel_number: 虚拟号码。
        virtual_tel_expire_time: 虚拟号码过期时间。
    """

    virtual_tel_number: Optional[str] = Field(None, description="虚拟号码")
    virtual_tel_expire_time: Optional[int] = Field(None, description="虚拟号码过期时间")


class GetAfterSaleOrderAfterSaleOrderDetailsMediaInfos(BaseResponse):
    """用户举证多媒体信息条目.

    Attributes:
        media_type: 媒体类型。1：图片；2：视频。
        picture_media_id: media_type=1 时表示用户举证图片，media_type=2 时表示用户举证视频的封面，通过 mediaid 获取数据。
        video_media_id: media_type=2 时生效，用户举证的视频数据，通过 mediaid 获取数据。
        video_play_length: media_type=2 时生效，视频时长，单位为秒。
    """

    media_type: Optional[int] = Field(None, description="媒体类型。1：图片；2：视频")
    picture_media_id: Optional[str] = Field(
        None,
        description="media_type=1 时表示用户举证图片，media_type=2 时表示用户举证视频的封面，通过 mediaid 获取数据",
    )
    video_media_id: Optional[str] = Field(
        None,
        description="media_type=2 时生效，用户举证的视频数据，通过 mediaid 获取数据",
    )
    video_play_length: Optional[int] = Field(
        None, description="media_type=2 时生效，视频时长，单位为秒"
    )


class GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesPicture(BaseResponse):
    """图片信息.

    Attributes:
        ticket_url: 图片临时访问 URL。
    """

    ticket_url: Optional[str] = Field(None, description="图片临时访问 URL")


class GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesVideo(BaseResponse):
    """视频信息.

    Attributes:
        ticket_url: 视频临时访问 URL。
    """

    ticket_url: Optional[str] = Field(None, description="视频临时访问 URL")


class GetAfterSaleOrderAfterSaleOrderDetailsMediaFiles(BaseResponse):
    """售后单详情中的媒体附件.

    Attributes:
        type: 媒体类型。1：图片；2：视频。
        picture: 图片信息，type 为 1 时有值。
        video: 视频信息，type 为 2 时有值。
        video_play_length: 视频播放时长。
    """

    type: Optional[int] = Field(None, description="媒体类型。1：图片；2：视频")
    picture: Optional[GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesPicture] = Field(
        None, description="图片信息，type 为 1 时有值"
    )
    video: Optional[GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesVideo] = Field(
        None, description="视频信息，type 为 2 时有值"
    )
    video_play_length: Optional[int] = Field(None, description="视频播放时长")


class GetAfterSaleOrderAfterSaleOrderDetails(BaseResponse):
    """售后详情.

    Attributes:
        desc: 用户申请售后描述。
        receive_product: 用户是否收到货。
        media_infos: 用户举证多媒体信息（旧字段，推荐使用 INLINECODE_18）。
        media_files: 用户举证多媒体信息列表，包含图片和视频（含 C2C 存储的多媒体），推荐使用。
        cancel_time: 取消时间。
    """

    desc: Optional[str] = Field(None, description="用户申请售后描述")
    receive_product: Optional[bool] = Field(None, description="用户是否收到货")
    media_infos: Optional[list[GetAfterSaleOrderAfterSaleOrderDetailsMediaInfos]] = (
        Field(None, description="用户举证多媒体信息（旧字段，推荐使用 INLINECODE_18）")
    )
    media_files: Optional[list[GetAfterSaleOrderAfterSaleOrderDetailsMediaFiles]] = (
        Field(
            None,
            description="用户举证多媒体信息列表，包含图片和视频（含 C2C 存储的多媒体），推荐使用",
        )
    )
    cancel_time: Optional[int] = Field(None, description="取消时间")


class GetAfterSaleOrderAfterSaleOrderMerchantUpdateDetailMediaFiles(BaseResponse):
    """商家更新售后单时提交的媒体附件.

    Attributes:
        type: 媒体类型。1：图片；2：视频。
        picture: 图片信息，type 为 1 时有值。
        video: 视频信息，type 为 2 时有值。
    """

    type: Optional[int] = Field(None, description="媒体类型。1：图片；2：视频")
    picture: Optional[GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesPicture] = Field(
        None, description="图片信息，type 为 1 时有值"
    )
    video: Optional[GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesVideo] = Field(
        None, description="视频信息，type 为 2 时有值"
    )


class GetAfterSaleOrderAfterSaleOrderMerchantUpdateDetail(BaseResponse):
    """商家发起协商信息.

    Attributes:
        merchant_update_type: 协商类型。
        update_reason_type: 协商原因。
        merchant_update_desc: 协商描述。
        old_after_sale_type: 协商前售后类型。1:退款；2:退货退款；3:换货。
        new_after_sale_type: 协商后售后类型。在用户同意后生效，用户同意前，所有操作按协商前售后类型处理。1:退款；2:退货退款；3:换货。
        old_after_sale_amount: 协商前售后金额。
        new_after_sale_amount: 协商后售后金额。
        media_ids: 协商凭证图片信息（旧字段，推荐使用 INLINECODE_25）。
        media_files: 协商凭证多媒体信息列表，包含图片和视频（含 C2C 存储的多媒体），推荐使用。
        old_reason: 协商前（用户申请时）的售后原因 ID。
        new_reason: 协商后的售后原因 ID。
        old_reason_text: 协商前售后原因文案。
        new_reason_text: 协商后售后原因文案。
    """

    merchant_update_type: Optional[int] = Field(None, description="协商类型")
    update_reason_type: Optional[int] = Field(None, description="协商原因")
    merchant_update_desc: Optional[str] = Field(None, description="协商描述")
    old_after_sale_type: Optional[int] = Field(
        None, description="协商前售后类型。1:退款；2:退货退款；3:换货"
    )
    new_after_sale_type: Optional[int] = Field(
        None,
        description="协商后售后类型。在用户同意后生效，用户同意前，所有操作按协商前售后类型处理。1:退款；2:退货退款；3:换货",
    )
    old_after_sale_amount: Optional[int] = Field(None, description="协商前售后金额")
    new_after_sale_amount: Optional[JSONNumber] = Field(
        None, description="协商后售后金额"
    )
    media_ids: Optional[list[JSONValue]] = Field(
        None, description="协商凭证图片信息（旧字段，推荐使用 INLINECODE_25）"
    )
    media_files: Optional[
        list[GetAfterSaleOrderAfterSaleOrderMerchantUpdateDetailMediaFiles]
    ] = Field(
        None,
        description="协商凭证多媒体信息列表，包含图片和视频（含 C2C 存储的多媒体），推荐使用",
    )
    old_reason: Optional[str] = Field(
        None, description="协商前（用户申请时）的售后原因 ID"
    )
    new_reason: Optional[str] = Field(None, description="协商后的售后原因 ID")
    old_reason_text: Optional[str] = Field(None, description="协商前售后原因文案")
    new_reason_text: Optional[str] = Field(None, description="协商后售后原因文案")


class GetAfterSaleOrderAfterSaleOrderExchangeInfoFastExchangeInfoFastExchangeAct(
    BaseResponse
):
    """极速换货商家操作动作的字段.

    Attributes:
        merchant_confirm: 1-已确认。
        merchant_confirm_time: 确认时间戳。
        merchant_reject: 1-已拒绝。
        merchant_reject_time: 拒绝时间戳。
    """

    merchant_confirm: Optional[JSONNumber] = Field(None, description="1-已确认")
    merchant_confirm_time: Optional[int] = Field(None, description="确认时间戳")
    merchant_reject: Optional[JSONNumber] = Field(None, description="1-已拒绝")
    merchant_reject_time: Optional[int] = Field(None, description="拒绝时间戳")


class GetAfterSaleOrderAfterSaleOrderExchangeInfoFastExchangeInfo(BaseResponse):
    """极速换货字段.

    Attributes:
        fast_exchange: 是否极速换货。
        fast_exchange_act: 极速换货商家操作动作。
    """

    fast_exchange: Optional[bool] = Field(None, description="是否极速换货")
    fast_exchange_act: Optional[
        GetAfterSaleOrderAfterSaleOrderExchangeInfoFastExchangeInfoFastExchangeAct
    ] = Field(None, description="极速换货商家操作动作")


class GetAfterSaleOrderAfterSaleOrderExchangeInfo(BaseResponse):
    """换货字段.

    Attributes:
        fast_exchange_info: 极速换货字段。
    """

    fast_exchange_info: Optional[
        GetAfterSaleOrderAfterSaleOrderExchangeInfoFastExchangeInfo
    ] = Field(None, description="极速换货字段")


class GetAfterSaleOrderAfterSaleOrder(BaseResponse):
    """售后单的字段.

    Attributes:
        after_sale_order_id: 售后单号。
        status: 售后单当前状态。
        open_id: 订单归属人身份标识，在自购场景为支付者（买家），在礼物场景为收礼者。协议字段为 openid。
        union_id: 订单归属人在开放平台的唯一标识符。协议字段为 unionid。
        present_giver_open_id: 礼物订单赠送者 openid，仅送礼订单返回该字段。协议字段为 present_giver_openid。
        present_giver_union_id: 礼物订单赠送者在开放平台的唯一标识符，若当前视频号小店已绑定到微信开放平台账号下，绑定成功后产生的订单会返回，详见UnionID 机制说明。协议字段为 present_giver_unionid。
        product_info: 售后相关商品信息。
        refund_info: 退款详情。
        return_info: 用户退货信息。
        merchant_upload_info: 商家上传的信息。
        create_time: 售后单创建时间戳。
        update_time: 售后单更新时间戳。
        reason: 退款原因（后续新增的原因将不再有字面含义，请参考 reason_text）。
        reason_text: 退款原因解释，全部定义参考获取全量售后原因。
        type: 售后类型。
        complaint_id: 纠纷id，该字段可用于获取纠纷信息。
        order_id: 订单号，该字段可用于获取订单。
        refund_resp: 微信支付退款的响应。
        deadline: 仅部分待商家处理或后续仍将流转至商家处理的状态返回，表示该状态的截止时间（秒级时间戳）。
        exchange_product_info: 换货相关商品信息。
        exchange_delivery_info: 换货相关物流信息。
        virtual_tel_num_info: 虚拟号码信息。
        compensation_liability_amount: 商责额外赔付。
        details: 售后详情。
        sub_type: 售后子类型。
        merchant_update_detail: 商家发起协商信息。
        complete_time: 售后完结秒级时间戳（售后完结后有效）。
        need_offline_refund: 是否需要线下退款。
        exchange_info: 换货字段。
        after_sale_voucher_type: 售后单本地生活类型：1=未核销 2=已预约 3=已核销。协议字段为 aftersale_voucher_type。
    """

    after_sale_order_id: Optional[str] = Field(None, description="售后单号")
    status: Optional[str] = Field(None, description="售后单当前状态")
    open_id: Optional[str] = Field(
        None,
        alias="openid",
        description="订单归属人身份标识，在自购场景为支付者（买家），在礼物场景为收礼者",
    )
    union_id: Optional[str] = Field(
        None, alias="unionid", description="订单归属人在开放平台的唯一标识符"
    )
    present_giver_open_id: Optional[str] = Field(
        None,
        alias="present_giver_openid",
        description="礼物订单赠送者 openid，仅送礼订单返回该字段",
    )
    present_giver_union_id: Optional[str] = Field(
        None,
        alias="present_giver_unionid",
        description="礼物订单赠送者在开放平台的唯一标识符，若当前视频号小店已绑定到微信开放平台账号下，绑定成功后产生的订单会返回，详见UnionID 机制说明",
    )
    product_info: Optional[GetAfterSaleOrderAfterSaleOrderProductInfo] = Field(
        None, description="售后相关商品信息"
    )
    refund_info: Optional[GetAfterSaleOrderAfterSaleOrderRefundInfo] = Field(
        None, description="退款详情"
    )
    return_info: Optional[GetAfterSaleOrderAfterSaleOrderReturnInfo] = Field(
        None, description="用户退货信息"
    )
    merchant_upload_info: Optional[
        GetAfterSaleOrderAfterSaleOrderMerchantUploadInfo
    ] = Field(None, description="商家上传的信息")
    create_time: Optional[int] = Field(None, description="售后单创建时间戳")
    update_time: Optional[int] = Field(None, description="售后单更新时间戳")
    reason: Optional[str] = Field(
        None,
        description="退款原因（后续新增的原因将不再有字面含义，请参考 reason_text）",
    )
    reason_text: Optional[str] = Field(
        None, description="退款原因解释，全部定义参考获取全量售后原因"
    )
    type: Optional[str] = Field(None, description="售后类型")
    complaint_id: Optional[str] = Field(
        None, description="纠纷id，该字段可用于获取纠纷信息"
    )
    order_id: Optional[str] = Field(None, description="订单号，该字段可用于获取订单")
    refund_resp: Optional[GetAfterSaleOrderAfterSaleOrderRefundResp] = Field(
        None, description="微信支付退款的响应"
    )
    deadline: Optional[int] = Field(
        None,
        description="仅部分待商家处理或后续仍将流转至商家处理的状态返回，表示该状态的截止时间（秒级时间戳）",
    )
    exchange_product_info: Optional[
        GetAfterSaleOrderAfterSaleOrderExchangeProductInfo
    ] = Field(None, description="换货相关商品信息")
    exchange_delivery_info: Optional[
        GetAfterSaleOrderAfterSaleOrderExchangeDeliveryInfo
    ] = Field(None, description="换货相关物流信息")
    virtual_tel_num_info: Optional[GetAfterSaleOrderAfterSaleOrderVirtualTelNumInfo] = (
        Field(None, description="虚拟号码信息")
    )
    compensation_liability_amount: Optional[JSONNumber] = Field(
        None, description="商责额外赔付"
    )
    details: Optional[GetAfterSaleOrderAfterSaleOrderDetails] = Field(
        None, description="售后详情"
    )
    sub_type: Optional[str] = Field(None, description="售后子类型")
    merchant_update_detail: Optional[
        GetAfterSaleOrderAfterSaleOrderMerchantUpdateDetail
    ] = Field(None, description="商家发起协商信息")
    complete_time: Optional[int] = Field(
        None, description="售后完结秒级时间戳（售后完结后有效）"
    )
    need_offline_refund: Optional[bool] = Field(None, description="是否需要线下退款")
    exchange_info: Optional[GetAfterSaleOrderAfterSaleOrderExchangeInfo] = Field(
        None, description="换货字段"
    )
    after_sale_voucher_type: Optional[int] = Field(
        None,
        alias="aftersale_voucher_type",
        description="售后单本地生活类型：1=未核销 2=已预约 3=已核销",
    )


class GetAfterSaleOrderResponse(BaseResponse):
    """获取售后单的响应数据.

    Attributes:
        after_sale_order: 售后单。
    """

    after_sale_order: Optional[GetAfterSaleOrderAfterSaleOrder] = Field(
        None, description="售后单"
    )


class GetAfterSaleOrderRequest(BaseRequest):
    """获取售后单的请求参数.

    Attributes:
        after_sale_order_id: 售后单号。
    """

    after_sale_order_id: str = Field(description="售后单号。")
