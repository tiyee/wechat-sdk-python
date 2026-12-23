"""微信小店售后保障服务的数据模型."""

from typing import List, Optional

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse
from ._shared import (
    GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesPicture,
    GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesVideo,
)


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
    """售后凭证中的媒体文件.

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


class GetGuaranteeOrderGuaranteeOrderProductInfo(BaseResponse):
    """商品信息条目.

    Attributes:
        thumb_img: 商品小图。
        title: 商品名称。
        real_price: 商品价格。
        product_cnt: 商品件数。
        detail: 商品详情。
        product_id: 商品spuid。
        sku_id: 商品skuid。
    """

    thumb_img: Optional[str] = Field(None, description="商品小图")
    title: Optional[str] = Field(None, description="商品名称")
    real_price: Optional[int] = Field(None, description="商品价格")
    product_cnt: Optional[JSONNumber] = Field(None, ge=0, description="商品件数")
    detail: Optional[str] = Field(None, description="商品详情")
    product_id: Optional[str] = Field(None, description="商品spuid")
    sku_id: Optional[str] = Field(None, description="商品skuid")


class GetGuaranteeOrderGuaranteeOrderOrderPayInfo(BaseResponse):
    """订单支付信息.

    Attributes:
        transaction_id: 交易单号。
    """

    transaction_id: Optional[str] = Field(None, description="交易单号")


class GetGuaranteeOrderGuaranteeOrderOrderPresentInfo(BaseResponse):
    """送礼信息.

    Attributes:
        present_order_id: 礼物单号。
        accept_present_time: 收礼时间。
        giver_nickname: 送礼者微信昵称。
    """

    present_order_id: Optional[int] = Field(None, description="礼物单号")
    accept_present_time: Optional[int] = Field(None, description="收礼时间")
    giver_nickname: Optional[str] = Field(None, description="送礼者微信昵称")


class GetGuaranteeOrderGuaranteeOrderFakeOnePayFourInfoNewIdentifyProofPicList(
    BaseResponse
):
    """鉴定凭证多媒体条目.

    Attributes:
        type: 媒体类型。1：图片；2：视频。
        picture: 图片信息，type 为 1 时有值。
        video: 视频信息，type 为 2 时有值。
        video_play_length: 视频时长（秒），仅 type 为 2 且上传时填写了时长时有值。
    """

    type: Optional[int] = Field(None, description="媒体类型。1：图片；2：视频")
    picture: Optional[GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesPicture] = Field(
        None, description="图片信息，type 为 1 时有值"
    )
    video: Optional[GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesVideo] = Field(
        None, description="视频信息，type 为 2 时有值"
    )
    video_play_length: Optional[JSONNumber] = Field(
        None, description="视频时长（秒），仅 type 为 2 且上传时填写了时长时有值"
    )


class GetGuaranteeOrderGuaranteeOrderFakeOnePayFourInfoNewFeeProofPicList(BaseResponse):
    """费用凭证多媒体条目.

    Attributes:
        type: 媒体类型。1：图片；2：视频。
        picture: 图片信息，type 为 1 时有值。
        video: 视频信息，type 为 2 时有值。
        video_play_length: 视频时长（秒），仅 type 为 2 且上传时填写了时长时有值。
    """

    type: Optional[int] = Field(None, description="媒体类型。1：图片；2：视频")
    picture: Optional[GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesPicture] = Field(
        None, description="图片信息，type 为 1 时有值"
    )
    video: Optional[GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesVideo] = Field(
        None, description="视频信息，type 为 2 时有值"
    )
    video_play_length: Optional[JSONNumber] = Field(
        None, description="视频时长（秒），仅 type 为 2 且上传时填写了时长时有值"
    )


class GetGuaranteeOrderGuaranteeOrderFakeOnePayFourInfo(BaseResponse):
    """假一赔四保障单详情.

    Attributes:
        identify_fee: 鉴定费用。
        product_fee: 商品费用。
        total_pay_fee: 预计赔付。
        identify_proof_pic_list: 鉴定凭证列表（旧字段，推荐使用 INLINECODE_8）。
        fee_proof_pic_list: 费用凭证列表（旧字段，推荐使用 INLINECODE_9）。
        apply_reason: 申请原因，1-假一赔三假冒注册商标，2-假一赔三假冒材质成分。
        acctual_pay: 最终赔付金额。
        new_identify_proof_pic_list: 鉴定凭证多媒体列表，包含图片和视频，推荐使用。
        new_fee_proof_pic_list: 费用凭证多媒体列表，包含图片和视频，推荐使用。
    """

    identify_fee: Optional[int] = Field(None, description="鉴定费用")
    product_fee: Optional[int] = Field(None, description="商品费用")
    total_pay_fee: Optional[int] = Field(None, description="预计赔付")
    identify_proof_pic_list: Optional[list[JSONValue]] = Field(
        None, description="鉴定凭证列表（旧字段，推荐使用 INLINECODE_8）"
    )
    fee_proof_pic_list: Optional[list[JSONValue]] = Field(
        None, description="费用凭证列表（旧字段，推荐使用 INLINECODE_9）"
    )
    apply_reason: Optional[JSONNumber] = Field(
        None, description="申请原因，1-假一赔三假冒注册商标，2-假一赔三假冒材质成分"
    )
    acctual_pay: Optional[JSONNumber] = Field(None, description="最终赔付金额")
    new_identify_proof_pic_list: Optional[
        list[GetGuaranteeOrderGuaranteeOrderFakeOnePayFourInfoNewIdentifyProofPicList]
    ] = Field(None, description="鉴定凭证多媒体列表，包含图片和视频，推荐使用")
    new_fee_proof_pic_list: Optional[
        list[GetGuaranteeOrderGuaranteeOrderFakeOnePayFourInfoNewFeeProofPicList]
    ] = Field(None, description="费用凭证多媒体列表，包含图片和视频，推荐使用")


class GetGuaranteeOrderGuaranteeOrderBadPayInfoTitlePicListNewMediaList(BaseResponse):
    """相关凭证多媒体条目.

    Attributes:
        type: 媒体类型。1：图片；2：视频。
        picture: 图片信息，type 为 1 时有值。
        video: 视频信息，type 为 2 时有值。
        video_play_length: 视频时长（秒），仅 type 为 2 且上传时填写了时长时有值。
    """

    type: Optional[int] = Field(None, description="媒体类型。1：图片；2：视频")
    picture: Optional[GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesPicture] = Field(
        None, description="图片信息，type 为 1 时有值"
    )
    video: Optional[GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesVideo] = Field(
        None, description="视频信息，type 为 2 时有值"
    )
    video_play_length: Optional[JSONNumber] = Field(
        None, description="视频时长（秒），仅 type 为 2 且上传时填写了时长时有值"
    )


class GetGuaranteeOrderGuaranteeOrderBadPayInfoTitlePicList(BaseResponse):
    """凭证多媒体条目.

    Attributes:
        title: 凭证类型，1-坏损商品图；2-全部商品图；3-包裹图。
        pic_list: 该类型下的凭证列表（旧字段，推荐使用 INLINECODE_19）。
        new_media_list: 该类型下的凭证多媒体列表，包含图片和视频，推荐使用。
    """

    title: Optional[JSONNumber] = Field(
        None, description="凭证类型，1-坏损商品图；2-全部商品图；3-包裹图"
    )
    pic_list: Optional[list[JSONValue]] = Field(
        None, description="该类型下的凭证列表（旧字段，推荐使用 INLINECODE_19）"
    )
    new_media_list: Optional[
        list[GetGuaranteeOrderGuaranteeOrderBadPayInfoTitlePicListNewMediaList]
    ] = Field(None, description="该类型下的凭证多媒体列表，包含图片和视频，推荐使用")


class GetGuaranteeOrderGuaranteeOrderBadPayInfoNewPicList(BaseResponse):
    """损坏凭证多媒体条目.

    Attributes:
        type: 媒体类型。1：图片；2：视频。
        picture: 图片信息，type 为 1 时有值。
        video: 视频信息，type 为 2 时有值。
        video_play_length: 视频时长（秒），仅 type 为 2 且上传时填写了时长时有值。
    """

    type: Optional[int] = Field(None, description="媒体类型。1：图片；2：视频")
    picture: Optional[GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesPicture] = Field(
        None, description="图片信息，type 为 1 时有值"
    )
    video: Optional[GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesVideo] = Field(
        None, description="视频信息，type 为 2 时有值"
    )
    video_play_length: Optional[JSONNumber] = Field(
        None, description="视频时长（秒），仅 type 为 2 且上传时填写了时长时有值"
    )


class GetGuaranteeOrderGuaranteeOrderBadPayInfo(BaseResponse):
    """坏损包退保障单详情.

    Attributes:
        bad_level: 损坏程度。
        content: 损坏凭证文字。
        pic_list: 损坏凭证图片列表（旧字段，推荐使用 INLINECODE_17）。
        pay_fee: 赔付金额，含运费。
        merchant_modify_level: 商家协商损坏程度。
        merchant_remark: 商家备注。
        platform_modify_level: 平台调整损坏程度。
        refund_type: 退款类型，1-仅退款，2-退货退款，3-换货。
        receive_product: 是否收到货，1-未收到货，2-收到货。
        refund_reason: 退款原因。
        refund_reason_text: 退款原因文案。
        title_pic_list: 凭证多媒体列表，按类型分组。
        new_pic_list: 损坏凭证多媒体列表，包含图片和视频，推荐使用。
    """

    bad_level: Optional[JSONNumber] = Field(None, description="损坏程度")
    content: Optional[str] = Field(None, description="损坏凭证文字")
    pic_list: Optional[list[JSONValue]] = Field(
        None, description="损坏凭证图片列表（旧字段，推荐使用 INLINECODE_17）"
    )
    pay_fee: Optional[int] = Field(None, description="赔付金额，含运费")
    merchant_modify_level: Optional[JSONNumber] = Field(
        None, description="商家协商损坏程度"
    )
    merchant_remark: Optional[str] = Field(None, description="商家备注")
    platform_modify_level: Optional[JSONNumber] = Field(
        None, description="平台调整损坏程度"
    )
    refund_type: Optional[int] = Field(
        None, description="退款类型，1-仅退款，2-退货退款，3-换货"
    )
    receive_product: Optional[JSONNumber] = Field(
        None, description="是否收到货，1-未收到货，2-收到货"
    )
    refund_reason: Optional[JSONNumber] = Field(None, description="退款原因")
    refund_reason_text: Optional[str] = Field(None, description="退款原因文案")
    title_pic_list: Optional[
        list[GetGuaranteeOrderGuaranteeOrderBadPayInfoTitlePicList]
    ] = Field(None, description="凭证多媒体列表，按类型分组")
    new_pic_list: Optional[
        list[GetGuaranteeOrderGuaranteeOrderBadPayInfoNewPicList]
    ] = Field(None, description="损坏凭证多媒体列表，包含图片和视频，推荐使用")


class GetGuaranteeOrderGuaranteeOrderHistoryList(BaseResponse):
    """协商历史条目.

    Attributes:
        event: 协商历史事件类型。
        time: 事件发生时间戳。
        content: 相关文字内容。
        kf_name: 客服名称。
        pic_list: 相关凭证列表（旧字段，推荐使用 INLINECODE_27）。
        new_media_list: 相关凭证多媒体列表，包含图片和视频，推荐使用。
    """

    event: Optional[JSONNumber] = Field(None, description="协商历史事件类型")
    time: Optional[int] = Field(None, description="事件发生时间戳")
    content: Optional[str] = Field(None, description="相关文字内容")
    kf_name: Optional[str] = Field(None, description="客服名称")
    pic_list: Optional[list[JSONValue]] = Field(
        None, description="相关凭证列表（旧字段，推荐使用 INLINECODE_27）"
    )
    new_media_list: Optional[
        list[GetGuaranteeOrderGuaranteeOrderBadPayInfoTitlePicListNewMediaList]
    ] = Field(None, description="相关凭证多媒体列表，包含图片和视频，推荐使用")


class GetGuaranteeOrderGuaranteeOrder(BaseResponse):
    """保障单详情.

    Attributes:
        guarantee_order_id: 保障单号。
        type: 保障单类型。1：假一赔三；2：坏损包退。
        order_id: 订单号。
        create_time: 保障单创建时间戳。
        update_time: 保障单更新时间戳。
        apply_reason: 申请原因。
        product_info: 商品信息。
        expire_time: 保障单过期时间。
        open_id: 买家身份标识。协议字段为 openid。
        union_id: 买家在开放平台的唯一标识符，若当前微信小店已绑定到微信开放平台账号下会返回，详见 小店UnionID 机制说明。协议字段为 unionid。
        pay_amount: 退款金额（分）。
        merchant_refuse_reason: 商家拒绝原因。
        order_pay_info: 订单支付信息。
        complete_time: 保障单完成时间。
        apply_reason_type: 申请原因。
        order_present_info: 送礼信息。
        order_type: 发起保障的订单类型；0-普通订单，10-礼物订单。
        fake_one_pay_four_info: 假一赔四保障单详情。
        bad_pay_info: 坏损包退保障单详情。
        wxa_vip_discounted_price: 小程序会员已经优惠金额，单位分。
        history_list: 协商历史。
        status: 保障单当前状态。
    """

    guarantee_order_id: Optional[int] = Field(None, description="保障单号")
    type: Optional[int] = Field(
        None, description="保障单类型。1：假一赔三；2：坏损包退"
    )
    order_id: Optional[int] = Field(None, description="订单号")
    create_time: Optional[int] = Field(None, description="保障单创建时间戳")
    update_time: Optional[int] = Field(None, description="保障单更新时间戳")
    apply_reason: Optional[str] = Field(None, description="申请原因")
    product_info: Optional[list[GetGuaranteeOrderGuaranteeOrderProductInfo]] = Field(
        None, description="商品信息"
    )
    expire_time: Optional[int] = Field(None, description="保障单过期时间")
    open_id: Optional[str] = Field(None, alias="openid", description="买家身份标识")
    union_id: Optional[str] = Field(
        None,
        alias="unionid",
        description="买家在开放平台的唯一标识符，若当前微信小店已绑定到微信开放平台账号下会返回，详见 小店UnionID 机制说明",
    )
    pay_amount: Optional[JSONNumber] = Field(None, description="退款金额（分）")
    merchant_refuse_reason: Optional[str] = Field(None, description="商家拒绝原因")
    order_pay_info: Optional[GetGuaranteeOrderGuaranteeOrderOrderPayInfo] = Field(
        None, description="订单支付信息"
    )
    complete_time: Optional[int] = Field(None, description="保障单完成时间")
    apply_reason_type: Optional[int] = Field(None, description="申请原因")
    order_present_info: Optional[GetGuaranteeOrderGuaranteeOrderOrderPresentInfo] = (
        Field(None, description="送礼信息")
    )
    order_type: Optional[int] = Field(
        None, description="发起保障的订单类型；0-普通订单，10-礼物订单"
    )
    fake_one_pay_four_info: Optional[
        GetGuaranteeOrderGuaranteeOrderFakeOnePayFourInfo
    ] = Field(None, description="假一赔四保障单详情")
    bad_pay_info: Optional[GetGuaranteeOrderGuaranteeOrderBadPayInfo] = Field(
        None, description="坏损包退保障单详情"
    )
    wxa_vip_discounted_price: Optional[int] = Field(
        None, description="小程序会员已经优惠金额，单位分"
    )
    history_list: Optional[list[GetGuaranteeOrderGuaranteeOrderHistoryList]] = Field(
        None, description="协商历史"
    )
    status: Optional[str] = Field(None, description="保障单当前状态")


class GetGuaranteeOrderResponse(BaseResponse):
    """获取保障单详情的响应数据.

    Attributes:
        guarantee_order: 保障单详情。
    """

    guarantee_order: Optional[GetGuaranteeOrderGuaranteeOrder] = Field(
        None, description="保障单详情"
    )


class SearchGuaranteeOrderGuaranteeOrderListProductInfo(BaseResponse):
    """商品信息条目.

    Attributes:
        thumb_img: 商品小图。
        title: 商品名称。
        real_price: 商品价格。
        product_cnt: 商品件数。
        detail: 商品详情。
    """

    thumb_img: Optional[str] = Field(None, description="商品小图")
    title: Optional[str] = Field(None, description="商品名称")
    real_price: Optional[int] = Field(None, description="商品价格")
    product_cnt: Optional[JSONNumber] = Field(None, ge=0, description="商品件数")
    detail: Optional[str] = Field(None, description="商品详情")


class SearchGuaranteeOrderGuaranteeOrderList(BaseResponse):
    """保障单详情条目.

    Attributes:
        guarantee_order_id: 保障单号。
        type: 保障单类型 1-假一赔四 2-坏损包退。
        order_id: 订单号。
        status: 保障单当前状态。
        create_time: 保障单创建时间戳。
        update_time: 保障单更新时间戳。
        apply_reason: 申请原因。
        product_info: 商品信息。
        expire_time: 保障单过期时间。
        open_id: 买家身份标识。协议字段为 openid。
        union_id: 买家在开放平台的唯一标识符，若当前微信小店已绑定到微信开放平台账号下会返回，详见UnionID 机制说明。协议字段为 unionid。
        pay_amount: 退款金额（分）。
        merchant_refuse_reason: 商家拒绝原因。
        order_pay_info: 订单支付信息。
        complete_time: 保障单完成时间。
        apply_reason_type: 申请原因。
        order_present_info: 送礼信息。
        order_type: 发起保障的订单类型；0-普通订单，10-礼物订单。
        fake_one_pay_four_info: 假一赔四保障单详情。
        bad_pay_info: 坏损包退保障单详情。
        wxa_vip_discounted_price: 小程序会员已经优惠金额，单位分。
        history_list: 协商历史。
    """

    guarantee_order_id: Optional[int] = Field(None, description="保障单号")
    type: Optional[int] = Field(None, description="保障单类型 1-假一赔四 2-坏损包退")
    order_id: Optional[int] = Field(None, description="订单号")
    status: Optional[str] = Field(None, description="保障单当前状态")
    create_time: Optional[int] = Field(None, description="保障单创建时间戳")
    update_time: Optional[int] = Field(None, description="保障单更新时间戳")
    apply_reason: Optional[str] = Field(None, description="申请原因")
    product_info: Optional[list[SearchGuaranteeOrderGuaranteeOrderListProductInfo]] = (
        Field(None, description="商品信息")
    )
    expire_time: Optional[int] = Field(None, description="保障单过期时间")
    open_id: Optional[str] = Field(None, alias="openid", description="买家身份标识")
    union_id: Optional[str] = Field(
        None,
        alias="unionid",
        description="买家在开放平台的唯一标识符，若当前微信小店已绑定到微信开放平台账号下会返回，详见UnionID 机制说明",
    )
    pay_amount: Optional[JSONNumber] = Field(None, description="退款金额（分）")
    merchant_refuse_reason: Optional[str] = Field(None, description="商家拒绝原因")
    order_pay_info: Optional[GetGuaranteeOrderGuaranteeOrderOrderPayInfo] = Field(
        None, description="订单支付信息"
    )
    complete_time: Optional[int] = Field(None, description="保障单完成时间")
    apply_reason_type: Optional[int] = Field(None, description="申请原因")
    order_present_info: Optional[GetGuaranteeOrderGuaranteeOrderOrderPresentInfo] = (
        Field(None, description="送礼信息")
    )
    order_type: Optional[int] = Field(
        None, description="发起保障的订单类型；0-普通订单，10-礼物订单"
    )
    fake_one_pay_four_info: Optional[
        GetGuaranteeOrderGuaranteeOrderFakeOnePayFourInfo
    ] = Field(None, description="假一赔四保障单详情")
    bad_pay_info: Optional[GetGuaranteeOrderGuaranteeOrderBadPayInfo] = Field(
        None, description="坏损包退保障单详情"
    )
    wxa_vip_discounted_price: Optional[int] = Field(
        None, description="小程序会员已经优惠金额，单位分"
    )
    history_list: Optional[list[GetGuaranteeOrderGuaranteeOrderHistoryList]] = Field(
        None, description="协商历史"
    )


class SearchGuaranteeOrderResponse(BaseResponse):
    """商家获取保障单列表的响应数据.

    Attributes:
        guarantee_order_list: 保障单详情列表。
        total_num: 保障单列表总数。
    """

    guarantee_order_list: Optional[list[SearchGuaranteeOrderGuaranteeOrderList]] = (
        Field(None, description="保障单详情列表")
    )
    total_num: Optional[int] = Field(None, description="保障单列表总数")


class GetGuaranteeOrderRequest(BaseRequest):
    """获取保障单详情的请求参数.

    Attributes:
        guarantee_order_id: 保障单号。
    """

    guarantee_order_id: int = Field(description="保障单号。")


class MerchantAcceptGuaranteeRequest(BaseRequest):
    """商家同意保障单申请的请求参数.

    Attributes:
        guarantee_order_id: 保障单号。
    """

    guarantee_order_id: int = Field(description="保障单号。")


class MerchantModifyGuaranteeRequest(BaseRequest):
    """商家协商保障单的请求参数.

    Attributes:
        guarantee_order_id: 保障单号。
        bad_level: 商家修改坏损比例，可填10/30/50/80/100。
        merchant_remark: 商家备注。
    """

    guarantee_order_id: int = Field(description="保障单号。")
    bad_level: int = Field(description="商家修改坏损比例，可填10/30/50/80/100。")
    merchant_remark: Optional[str] = Field(None, description="商家备注。")


class MerchantProofGuaranteeRequest(BaseRequest):
    """商家举证保障单的请求参数.

    Attributes:
        guarantee_order_id: 保障单号。
        content: 商家举证文字内容。
        pic_list: 举证 media_id 列表（旧字段，推荐使用 INLINECODE_2）。
        media_files: 举证材料列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_4 不再生效。
    """

    guarantee_order_id: int = Field(description="保障单号。")
    content: str = Field(description="商家举证文字内容。")
    pic_list: Optional[List[JSONValue]] = Field(
        None, description="举证 media_id 列表（旧字段，推荐使用 INLINECODE_2）。"
    )
    media_files: Optional[List[RequestObject[MediaFilesFields]]] = Field(
        None,
        description="举证材料列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_4 不再生效。",
    )


class MerchantRefuseGuaranteeRequest(BaseRequest):
    """商家拒绝保障单申请的请求参数.

    Attributes:
        guarantee_order_id: 保障单号。
        reason: 商家拒绝原因。
        pic_list: 拒绝凭证 media_id 列表（旧字段，推荐使用 INLINECODE_2）。
        media_files: 拒绝凭证列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_4 不再生效。
    """

    guarantee_order_id: int = Field(description="保障单号。")
    reason: str = Field(description="商家拒绝原因。")
    pic_list: Optional[List[JSONValue]] = Field(
        None, description="拒绝凭证 media_id 列表（旧字段，推荐使用 INLINECODE_2）。"
    )
    media_files: Optional[List[RequestObject[MediaFilesFields]]] = Field(
        None,
        description="拒绝凭证列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_4 不再生效。",
    )


class SearchGuaranteeOrderRequest(BaseRequest):
    """商家获取保障单列表的请求参数.

    Attributes:
        guarantee_order_id_list: 保障单号。
        order_id_list: 订单号。
        type: 想要获取的保障单类型；0-全部类型，1-假一赔三，2-坏损包退。
        begin_time: 保障单申请的开始时间戳。
        end_time: 保障单申请的结束时间戳。
        status_list: 保障单当前状态筛选。
        offset: 列表起始下标，默认从0开始。
        limit: 需要的保障单列表条数。
    """

    guarantee_order_id_list: Optional[List[int]] = Field(None, description="保障单号。")
    order_id_list: Optional[List[int]] = Field(None, description="订单号。")
    type: Optional[int] = Field(
        None, description="想要获取的保障单类型；0-全部类型，1-假一赔三，2-坏损包退。"
    )
    begin_time: Optional[int] = Field(None, description="保障单申请的开始时间戳。")
    end_time: Optional[int] = Field(None, description="保障单申请的结束时间戳。")
    status_list: Optional[str] = Field(None, description="保障单当前状态筛选。")
    offset: Optional[int] = Field(0, ge=0, description="列表起始下标，默认从0开始。")
    limit: int = Field(description="需要的保障单列表条数。")
