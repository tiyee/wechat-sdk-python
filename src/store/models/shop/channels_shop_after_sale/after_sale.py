"""微信小店售后处理的数据模型."""

from typing import List, Optional

from pydantic import Field, model_validator

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
    check_timestamp_span,
)
from .....core.models import StatusResponse as StatusResponse
from ._shared import (
    GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesPicture,
    GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesVideo,
    GetAfterSaleOrderAfterSaleOrderVirtualTelNumInfo,
)


class ExchangeSkuInfoFields(RequestFields, total=False):
    """换货信息.

    Attributes:
        new_sku_id: 新 SKU 标识。
    """

    new_sku_id: Optional[str]


class TimesListFields(RequestFields, total=False):
    """次数记录.

    Attributes:
        serial_id: 序列号。
        amount: 该券退款金额，单位分。
    """

    serial_id: Optional[str]
    amount: Optional[JSONNumber]


class VoucherListFields(RequestFields, total=False):
    """本地生活券订单必填条目.

    Attributes:
        voucher_code: 凭证码。
        sku_id: SKU 标识。
        amount: 该券退款金额，单位分。
        times_list: 时间列表。
    """

    voucher_code: Optional[str]
    sku_id: Optional[str]
    amount: Optional[JSONNumber]
    times_list: Optional[list[TimesListFields]]


class PictureFields(RequestFields, total=False):
    """图片凭证.

    Attributes:
        c2c_url: C2C 链接。
    """

    c2c_url: Optional[str]


class VideoFields(RequestFields, total=False):
    """视频信息.

    Attributes:
        c2c_url: C2C 链接。
    """

    c2c_url: Optional[str]


class MediaFilesFields(RequestFields, total=False):
    """拒绝凭证条目.

    Attributes:
        type: 类型。
        picture: 图片。
        video: 视频内容。
        video_play_length: 视频播放时长。
    """

    type: Optional[JSONNumber]
    picture: Optional[PictureFields]
    video: Optional[VideoFields]
    video_play_length: Optional[JSONNumber]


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


class ApplyVirtualTelNumResponse(BaseResponse):
    """售后单兑换虚拟号的响应数据.

    Attributes:
        virtual_tel_number: 虚拟号号码。
        virtual_tel_expire_time: 虚拟号有效期。
    """

    virtual_tel_number: Optional[str] = Field(None, description="虚拟号号码")
    virtual_tel_expire_time: Optional[int] = Field(None, description="虚拟号有效期")


class GenAfterSaleOrderResponse(BaseResponse):
    """代用户发起售后的响应数据.

    Attributes:
        after_sale_id: 售后ID。协议字段为 aftersale_id。
        after_sale_order_id: 售后单号。
    """

    after_sale_id: Optional[int] = Field(
        None, alias="aftersale_id", description="售后ID"
    )
    after_sale_order_id: Optional[str] = Field(None, description="售后单号")


class GetAfterSaleListResponse(BaseResponse):
    """获取售后单列表的响应数据.

    Attributes:
        after_sale_order_id_list: 售后单号列表。
        has_more: 是否还有下一页。
        next_key: 翻页参数。
    """

    after_sale_order_id_list: Optional[list[str]] = Field(
        None, description="售后单号列表"
    )
    has_more: Optional[bool] = Field(None, description="是否还有数据")
    next_key: Optional[str] = Field(None, description="翻页参数")


class GetAfterSaleReasonReasonList(BaseResponse):
    """售后原因条目.

    Attributes:
        reason: 售后原因枚举。
        reason_text: 售后原因说明。
    """

    reason: Optional[str] = Field(None, description="售后原因枚举")
    reason_text: Optional[str] = Field(None, description="售后原因说明")


class GetAfterSaleReasonResponse(BaseResponse):
    """获取全量售后原因的响应数据.

    Attributes:
        reason_list: 售后原因列表。
    """

    reason_list: Optional[list[GetAfterSaleReasonReasonList]] = Field(
        None, description="售后原因列表"
    )


class GetAfterSaleRejectReasonReasonList(BaseResponse):
    """售后拒绝原因条目.

    Attributes:
        reject_reason_type: 售后拒绝原因枚举。
        reject_reason_type_text: 售后拒绝原因说明。
        reject_reason: 售后拒绝原因默认描述。
        reject_scene: 售后拒绝原因适用场景。
        need_proof: 是否需要凭证。
    """

    reject_reason_type: Optional[int] = Field(None, description="售后拒绝原因枚举")
    reject_reason_type_text: Optional[str] = Field(None, description="售后拒绝原因说明")
    reject_reason: Optional[str] = Field(None, description="售后拒绝原因默认描述")
    reject_scene: Optional[JSONNumber] = Field(None, description="售后拒绝原因适用场景")
    need_proof: Optional[JSONNumber] = Field(None, description="是否需要凭证")


class GetAfterSaleRejectReasonResponse(BaseResponse):
    """获取拒绝售后原因的响应数据.

    Attributes:
        reason_list: 售后拒绝原因列表。
    """

    reason_list: Optional[list[GetAfterSaleRejectReasonReasonList]] = Field(
        None, description="售后拒绝原因列表"
    )


class RefundPriceDiffResponse(BaseResponse):
    """代用户发起退差价的响应数据.

    Attributes:
        after_sale_id: 售后ID。协议字段为 aftersale_id。
        after_sale_order_id: 售后单号。
    """

    after_sale_id: Optional[str] = Field(
        None, alias="aftersale_id", description="售后ID"
    )
    after_sale_order_id: Optional[str] = Field(None, description="售后单号")


class MmecApiGetExchangeableSkuListResponse(BaseResponse):
    """查询可换货列表的响应数据.

    Attributes:
        sku_id_list: 可换 SKU ID 列表。
    """

    sku_id_list: Optional[list[str]] = Field(None, description="可换 SKU ID 列表")


class MmecApiGetAfterSaleReasonByOrderRefundNotShipReasonList(BaseResponse):
    """未发货订单的退款原因.

    Attributes:
        reason: 原因ID。
        reason_text: 原因描述。
    """

    reason: Optional[str] = Field(None, description="原因ID")
    reason_text: Optional[str] = Field(None, description="原因描述")


class MmecApiGetAfterSaleReasonByOrderRefundNotReceiveReasonList(BaseResponse):
    """未收货订单的退款原因.

    Attributes:
        reason: 原因ID。
        reason_text: 原因描述。
    """

    reason: Optional[str] = Field(None, description="原因ID")
    reason_text: Optional[str] = Field(None, description="原因描述")


class MmecApiGetAfterSaleReasonByOrderRefundReceiveReasonList(BaseResponse):
    """已收货订单的退款原因.

    Attributes:
        reason: 原因ID。
        reason_text: 原因描述。
    """

    reason: Optional[str] = Field(None, description="原因ID")
    reason_text: Optional[str] = Field(None, description="原因描述")


class MmecApiGetAfterSaleReasonByOrderRefundReturnReasonList(BaseResponse):
    """退货退款原因.

    Attributes:
        reason: 原因ID。
        reason_text: 原因描述。
    """

    reason: Optional[str] = Field(None, description="原因ID")
    reason_text: Optional[str] = Field(None, description="原因描述")


class MmecApiGetAfterSaleReasonByOrderExchangeReasonList(BaseResponse):
    """换货原因.

    Attributes:
        reason: 原因ID。
        reason_text: 原因描述。
    """

    reason: Optional[str] = Field(None, description="原因ID")
    reason_text: Optional[str] = Field(None, description="原因描述")


class MmecApiGetAfterSaleReasonByOrderResponse(BaseResponse):
    """按订单获取可选售后原因的响应数据.

    Attributes:
        refund_not_ship_reason_list: 未发货-仅退款可选售后原因列表，元素为对象，含 reason(售后原因ID,string) 与 reason_text(售后原因文案,string)。
        refund_not_receive_reason_list: 已发货（用户未收到货）-仅退款可选售后原因列表，元素为对象，含 reason 与 reason_text。
        refund_receive_reason_list: 已收到货-仅退款可选售后原因列表，元素为对象，含 reason 与 reason_text。
        refund_return_reason_list: 已收到货-退货退款可选售后原因列表，元素为对象，含 reason 与 reason_text。
        exchange_reason_list: 换货可选售后原因列表，元素为对象，含 reason 与 reason_text。
        reship_reason_list: 补寄可选售后原因列表（新增），元素为对象，含 reason 与 reason_text。
    """

    refund_not_ship_reason_list: Optional[
        list[MmecApiGetAfterSaleReasonByOrderRefundNotShipReasonList]
    ] = Field(
        None,
        description="未发货-仅退款可选售后原因列表，元素为对象，含 reason(售后原因ID,string) 与 reason_text(售后原因文案,string)",
    )
    refund_not_receive_reason_list: Optional[
        list[MmecApiGetAfterSaleReasonByOrderRefundNotReceiveReasonList]
    ] = Field(
        None,
        description="已发货（用户未收到货）-仅退款可选售后原因列表，元素为对象，含 reason 与 reason_text",
    )
    refund_receive_reason_list: Optional[
        list[MmecApiGetAfterSaleReasonByOrderRefundReceiveReasonList]
    ] = Field(
        None,
        description="已收到货-仅退款可选售后原因列表，元素为对象，含 reason 与 reason_text",
    )
    refund_return_reason_list: Optional[
        list[MmecApiGetAfterSaleReasonByOrderRefundReturnReasonList]
    ] = Field(
        None,
        description="已收到货-退货退款可选售后原因列表，元素为对象，含 reason 与 reason_text",
    )
    exchange_reason_list: Optional[
        list[MmecApiGetAfterSaleReasonByOrderExchangeReasonList]
    ] = Field(
        None, description="换货可选售后原因列表，元素为对象，含 reason 与 reason_text"
    )
    reship_reason_list: Optional[list[dict[str, JSONValue]]] = Field(
        None,
        description="补寄可选售后原因列表（新增），元素为对象，含 reason 与 reason_text",
    )


class GetAfterSaleOrderRequest(BaseRequest):
    """获取售后单的请求参数.

    Attributes:
        after_sale_order_id: 售后单号。
    """

    after_sale_order_id: str = Field(description="售后单号。")


class AcceptApplyRequest(BaseRequest):
    """同意售后的请求参数.

    Attributes:
        after_sale_order_id: 售后单号。
        address_id: 同意退货时传入地址id，否则后续接口在处理缺少地址信息的请求时将报错。
        accept_type: 1 同意买家退货（退货退款或换货）；2 同意退款（仅退款或已收货）；3 在退货退款单待买家退货时提前退款。省略时微信按售后单类型和状态选择操作。
    """

    after_sale_order_id: str = Field(description="售后单号。")
    address_id: Optional[str] = Field(
        None,
        description="同意退货时传入地址id，否则后续接口在处理缺少地址信息的请求时将报错。",
    )
    accept_type: Optional[int] = Field(
        None,
        description="1 同意买家退货（退货退款或换货）；2 同意退款（仅退款或已收货）；3 在退货退款单待买家退货时提前退款。省略时微信按售后单类型和状态选择操作。",
    )


class AcceptExchangeReshipRequest(BaseRequest):
    """换货发货的请求参数.

    Attributes:
        after_sale_order_id: 售后单号。
        waybill_id: 快递单号。
        delivery_id: 快递公司id，通过获取快递公司列表接口获得，非主流快递公司可以填OTHER。
    """

    after_sale_order_id: str = Field(description="售后单号。")
    waybill_id: str = Field(description="快递单号。")
    delivery_id: str = Field(
        description="快递公司id，通过获取快递公司列表接口获得，非主流快递公司可以填OTHER。"
    )


class ApplyVirtualTelNumRequest(BaseRequest):
    """售后单兑换虚拟号的请求参数.

    Attributes:
        after_sale_order_id: 售后单号。
    """

    after_sale_order_id: int = Field(description="售后单号。")


class GenAfterSaleOrderRequest(BaseRequest):
    """代用户发起售后的请求参数.

    Attributes:
        request_id: 请求唯一ID，失败时可用相同ID进行重试，可避免重复发起售后。
        order_id: 订单ID。
        product_id: 商品ID。
        sku_id: 商品SKUID。
        count: 发起售后数量，换货场景仅支持填1。
        amount: 售后退款金额，单位分，非换货场景必填。
        reason: 售后原因。
        type: 售后类型，REFUND：仅退款。
        address_id: 售后类型为退货退款时，退货的地址ID，参考获取地址列表。
        desc: 代发起售后补充说明。
        exchange_sku_info: 换货信息：type=EXCHANGE 时必填。
        voucher_list: 本地生活券订单必填。
    """

    request_id: str = Field(
        description="请求唯一ID，失败时可用相同ID进行重试，可避免重复发起售后。"
    )
    order_id: str = Field(description="订单ID。")
    product_id: str = Field(description="商品ID。")
    sku_id: str = Field(description="商品SKUID。")
    count: Optional[int] = Field(None, description="发起售后数量，换货场景仅支持填1。")
    amount: Optional[int] = Field(
        None, description="售后退款金额，单位分，非换货场景必填。"
    )
    reason: str = Field(description="售后原因。")
    type: str = Field(description="售后类型，REFUND：仅退款。")
    address_id: Optional[str] = Field(
        None, description="售后类型为退货退款时，退货的地址ID，参考获取地址列表。"
    )
    desc: Optional[str] = Field(None, description="代发起售后补充说明。")
    exchange_sku_info: Optional[RequestObject[ExchangeSkuInfoFields]] = Field(
        None, description="换货信息：type=EXCHANGE 时必填。"
    )
    voucher_list: Optional[List[RequestObject[VoucherListFields]]] = Field(
        None, description="本地生活券订单必填。"
    )


class GetAfterSaleListRequest(BaseRequest):
    """获取售后单列表的请求参数.

    Attributes:
        begin_create_time: 售后单创建启始时间。
        end_create_time: 售后单创建结束时间，end_create_time减去begin_create_time不得大于24小时。
        next_key: 翻页参数，从第二页开始传，来源于上一页的返回值。
        begin_update_time: 售后单更新起始时间。
        end_update_time: 售后单更新结束时间，end_update_time减去begin_update_time不得大于24小时。
    """

    begin_create_time: Optional[int] = Field(None, description="售后单创建启始时间。")
    end_create_time: Optional[int] = Field(
        None,
        description="售后单创建结束时间，end_create_time减去begin_create_time不得大于24小时。",
    )
    next_key: Optional[str] = Field(
        None, description="翻页参数，从第二页开始传，来源于上一页的返回值。"
    )
    begin_update_time: Optional[int] = Field(None, description="售后单更新起始时间。")
    end_update_time: Optional[int] = Field(
        None,
        description="售后单更新结束时间，end_update_time减去begin_update_time不得大于24小时。",
    )

    @model_validator(mode="after")
    def check_time_range(self):
        """检查起止时间和允许的区间长度.

        Returns:
            通过校验的 GetAfterSaleListRequest 实例。
        """
        if self.begin_create_time is not None and self.end_create_time is not None:
            check_timestamp_span(
                self.begin_create_time, self.end_create_time, 24 * 3600
            )
        if self.begin_update_time is not None and self.end_update_time is not None:
            check_timestamp_span(
                self.begin_update_time, self.end_update_time, 24 * 3600
            )
        return self


class MerchantUpdateAfterSaleRequest(BaseRequest):
    """向买家发起售后协商的请求参数.

    Attributes:
        after_sale_order_id: 售后单号。
        type: 协商修改后的售后类型。1：退款；2：退货退款；3：换货；4：补寄。
        amount: 金额（单位：分）。
        merchant_update_desc: 协商描述。
        update_reason_type: 协商原因，详见注意事项“update_reason_type协商原因”。
        merchant_update_type: 协商类型。1：已协商一致，邀请买家取消售后；2：邀请买家核实与补充凭证；3：修改买家售后申请。
        media_ids: 协商凭证 media_id 列表（旧字段，推荐使用 INLINECODE_2）。
        new_sku_id: 商家指定的新换商品 sku_id，type 为换货时必填。
        product_cnt: 商家指定的新换商品数量，type 为换货时必填。
        media_files: 协商凭证列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_6 不再生效。
        reason: 协商修改售后原因 ID，见按订单获取可选售后原因。
    """

    after_sale_order_id: str = Field(description="售后单号。")
    type: int = Field(
        description="协商修改后的售后类型。1：退款；2：退货退款；3：换货；4：补寄。"
    )
    amount: Optional[int] = Field(None, description="金额（单位：分）。")
    merchant_update_desc: str = Field(description="协商描述。")
    update_reason_type: int = Field(
        description="协商原因，详见注意事项“update_reason_type协商原因”。"
    )
    merchant_update_type: int = Field(
        description="协商类型。1：已协商一致，邀请买家取消售后；2：邀请买家核实与补充凭证；3：修改买家售后申请。"
    )
    media_ids: Optional[List[JSONValue]] = Field(
        None, description="协商凭证 media_id 列表（旧字段，推荐使用 INLINECODE_2）。"
    )
    new_sku_id: Optional[int] = Field(
        None, description="商家指定的新换商品 sku_id，type 为换货时必填。"
    )
    product_cnt: Optional[int] = Field(
        None, description="商家指定的新换商品数量，type 为换货时必填。"
    )
    media_files: Optional[List[RequestObject[MediaFilesFields]]] = Field(
        None,
        description="协商凭证列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_6 不再生效。",
    )
    reason: Optional[str] = Field(
        None, description="协商修改售后原因 ID，见按订单获取可选售后原因。"
    )


class RejectApplyRequest(BaseRequest):
    """拒绝售后的请求参数.

    Attributes:
        after_sale_order_id: 售后单号。
        reject_reason: 拒绝原因具体描述，可使用默认描述，也可以自定义描述。
        reject_reason_type: 拒绝原因枚举值。
        media_files: 拒绝凭证列表，支持图片和视频，每项通过 C2C 链接提交。
    """

    after_sale_order_id: str = Field(description="售后单号。")
    reject_reason: Optional[str] = Field(
        None, description="拒绝原因具体描述，可使用默认描述，也可以自定义描述。"
    )
    reject_reason_type: int = Field(description="拒绝原因枚举值。")
    media_files: Optional[List[RequestObject[MediaFilesFields]]] = Field(
        None, description="拒绝凭证列表，支持图片和视频，每项通过 C2C 链接提交。"
    )


class RejectExchangeReshipRequest(BaseRequest):
    """换货拒绝发货的请求参数.

    Attributes:
        after_sale_order_id: 售后单号。
        reject_reason: 拒绝原因具体描述，可使用默认描述，也可以自定义描述。
        reject_reason_type: 拒绝原因枚举值。
        reject_certificates: 拒绝凭证 media_id 列表（旧字段，推荐使用 INLINECODE_2）。
        media_files: 拒绝凭证列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_4 不再生效。
    """

    after_sale_order_id: str = Field(description="售后单号。")
    reject_reason: Optional[str] = Field(
        None, description="拒绝原因具体描述，可使用默认描述，也可以自定义描述。"
    )
    reject_reason_type: Optional[int] = Field(None, description="拒绝原因枚举值。")
    reject_certificates: Optional[List[JSONValue]] = Field(
        None, description="拒绝凭证 media_id 列表（旧字段，推荐使用 INLINECODE_2）。"
    )
    media_files: Optional[List[RequestObject[MediaFilesFields]]] = Field(
        None,
        description="拒绝凭证列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_4 不再生效。",
    )


class UploadRefundCertificateRequest(BaseRequest):
    """上传退款凭证的请求参数.

    Attributes:
        after_sale_order_id: 售后单号。
        refund_certificates: 退款凭证，可使用图片上传接口获取media_id（数据类型填0）。
        desc: 描述。
    """

    after_sale_order_id: str = Field(description="售后单号。")
    refund_certificates: List[JSONValue] = Field(
        description="退款凭证，可使用图片上传接口获取media_id（数据类型填0）。"
    )
    desc: str = Field(description="描述。")


class RefundPriceDiffRequest(BaseRequest):
    """代用户发起退差价的请求参数.

    Attributes:
        request_id: 请求唯一ID，失败时可用相同ID进行重试，可避免重复发起售后。
        order_id: 订单ID。
        product_id: 商品ID。
        sku_id: 商品SKUID。
        amount: 售后退款金额，单位分。
        reason: 售后原因。
        desc: 代发起售后补充说明。
    """

    request_id: str = Field(
        description="请求唯一ID，失败时可用相同ID进行重试，可避免重复发起售后。"
    )
    order_id: str = Field(description="订单ID。")
    product_id: str = Field(description="商品ID。")
    sku_id: str = Field(description="商品SKUID。")
    amount: int = Field(description="售后退款金额，单位分。")
    reason: str = Field(description="售后原因。")
    desc: Optional[str] = Field(None, description="代发起售后补充说明。")


class HandleFastExchangeReceiptRequest(BaseRequest):
    """商家处理极速换货用户退货的请求参数.

    Attributes:
        after_sale_order_id: 售后单号。
        act: 处理动作。1：同意；2：拒绝。
        reject_reason: 拒绝原因具体描述，可使用默认描述，也可以自定义描述。
        reject_reason_type: 拒绝原因枚举值，选择 reject_scene 为 7 的场景。
        merchant_text: 补充描述。
        reject_confirm_exchange: 举证材料 media_id 列表（旧字段，推荐使用 INLINECODE_2）。
        media_files: 举证材料列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_4 不再生效。
    """

    after_sale_order_id: str = Field(description="售后单号。")
    act: int = Field(description="处理动作。1：同意；2：拒绝。")
    reject_reason: Optional[str] = Field(
        None, description="拒绝原因具体描述，可使用默认描述，也可以自定义描述。"
    )
    reject_reason_type: Optional[int] = Field(
        None, description="拒绝原因枚举值，选择 reject_scene 为 7 的场景。"
    )
    merchant_text: Optional[str] = Field(None, description="补充描述。")
    reject_confirm_exchange: Optional[List[JSONValue]] = Field(
        None, description="举证材料 media_id 列表（旧字段，推荐使用 INLINECODE_2）。"
    )
    media_files: Optional[List[RequestObject[MediaFilesFields]]] = Field(
        None,
        description="举证材料列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_4 不再生效。",
    )


class MmecApiGetExchangeableSkuListRequest(BaseRequest):
    """查询可换货列表的请求参数.

    Attributes:
        order_id: 订单号。
        product_id: 商品ID。
        sku_id: SKU 标识。
    """

    order_id: str = Field(description="订单号。")
    product_id: str = Field(description="商品ID。")
    sku_id: str = Field(description="sku ID。")


class MerchantReshipRequest(BaseRequest):
    """商家补寄发货的请求参数.

    Attributes:
        after_sale_order_id: 售后单号。
        waybill_id: 快递单号。
        delivery_id: 快递公司id，通过获取快递公司列表接口获得，非主流快递公司可以填OTHER。
    """

    after_sale_order_id: str = Field(description="售后单号。")
    waybill_id: str = Field(description="快递单号。")
    delivery_id: str = Field(
        description="快递公司id，通过获取快递公司列表接口获得，非主流快递公司可以填OTHER。"
    )


class MerchantUpdateReshipExpressRequest(BaseRequest):
    """商家更新补寄物流信息的请求参数.

    Attributes:
        after_sale_order_id: 售后单号。
        waybill_id: 快递单号。
        delivery_id: 快递公司id，通过获取快递公司列表接口获得，非主流快递公司可以填OTHER。
    """

    after_sale_order_id: str = Field(description="售后单号。")
    waybill_id: str = Field(description="快递单号。")
    delivery_id: str = Field(
        description="快递公司id，通过获取快递公司列表接口获得，非主流快递公司可以填OTHER。"
    )


class MmecApiGetAfterSaleReasonByOrderRequest(BaseRequest):
    """按订单获取可选售后原因的请求参数.

    Attributes:
        order_id: 订单号。
        sku_id: 商品 SKU ID，必须属于该订单。
    """

    order_id: str = Field(description="订单号。")
    sku_id: str = Field(description="商品 SKU ID，必须属于该订单。")
