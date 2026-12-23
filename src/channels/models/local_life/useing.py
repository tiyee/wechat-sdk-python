"""视频号本地生活核销的数据模型."""

from typing import Annotated, List, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONValue,
    max_utf8_bytes,
)
from ....core.models import StatusResponse as StatusResponse
from ._shared import (
    WithdrawConsumeFailVoucherList,
    WithdrawConsumeVoucherList,
)


class GetVoucherVoucher(BaseResponse):
    """用户券详情.

    Attributes:
        code: 券code，平台生成的code是数字加字母的组合，最长32位，商家自定义code不超过48位，也是数字加字母的组合。
        status: 券状态。
        send_time: 发放时间，时间戳。
        update_time: 最近更新时间，时间戳。
        start_time: 核销生效时间，时间戳。
        end_time: 核销结束时间，时间戳。
        consume_time: 核销时间。
        refund_time: 退款时间。
        product_id: 商品标识。
        consume_store_name: 核销门店名称。
        voucher_type: 券类型。
        voucher_buy_amount: 购券金额。
        voucher_actual_amount: 券实际金额。
        telphone_no: 联系电话。
        open_id: 用户在当前应用的 OpenID。协议字段为 openid。
        code_type: 码类型。
        order_id: 订单标识。
        sku_id: 商品规格标识。
        union_id: 用户在同一开放平台账号下的 UnionID。
    """

    code: Optional[str] = Field(
        None,
        description="券code，平台生成的code是数字加字母的组合，最长32位，商家自定义code不超过48位，也是数字加字母的组合",
    )
    status: Optional[int] = Field(None, description="券状态")
    send_time: Optional[int] = Field(None, description="发放时间，时间戳")
    update_time: Optional[int] = Field(None, description="最近更新时间，时间戳")
    start_time: Optional[int] = Field(None, description="核销生效时间，时间戳")
    end_time: Optional[int] = Field(None, description="核销结束时间，时间戳")
    consume_time: Optional[int] = Field(None, description="核销时间")
    refund_time: Optional[int] = Field(None, description="退款时间")
    product_id: Optional[str] = Field(None, description="商品标识")
    consume_store_name: Optional[str] = Field(None, description="核销门店名称")
    voucher_type: Optional[int] = Field(None, description="券类型")
    voucher_buy_amount: Optional[int] = Field(None, description="购券金额")
    voucher_actual_amount: Optional[int] = Field(None, description="券实际金额")
    telphone_no: Optional[str] = Field(None, description="联系电话")
    open_id: Optional[str] = Field(
        None, alias="openid", description="用户在当前应用的 OpenID"
    )
    code_type: Optional[int] = Field(None, description="码类型")
    order_id: Optional[str] = Field(None, description="订单标识")
    sku_id: Optional[str] = Field(None, description="商品规格标识")
    union_id: Optional[str] = Field(
        None, description="用户在同一开放平台账号下的 UnionID"
    )


class GetVoucherResponse(BaseResponse):
    """查询用户的团购优惠详情的响应数据.

    Attributes:
        voucher: 用户券详情。
    """

    voucher: Optional[GetVoucherVoucher] = Field(None, description="用户券详情")


class FindVoucherResponse(BaseResponse):
    """查询用户的团购优惠列表的响应数据.

    Attributes:
        open_id: 用户openid。
        voucher_list: 用户券列表。
        page_ctx: 翻页上下文，第一次请求填空，后续请求值为上次请求的返回。
    """

    open_id: Optional[str] = Field(None, alias="openid", description="用户openid")
    voucher_list: Optional[list[JSONValue]] = Field(None, description="用户券列表")
    page_ctx: Optional[str] = Field(
        None, description="翻页上下文，第一次请求填空，后续请求值为上次请求的返回"
    )


class ConsumeVoucherResponse(BaseResponse):
    """核销用户的团购优惠的响应数据.

    Attributes:
        voucher_list: 用户券详情。
        fail_voucher_list: 无法操作的券，在明确有券无法核销时返回，含无法核销原因,当API返回10027061时返回。
    """

    voucher_list: Optional[list[WithdrawConsumeVoucherList]] = Field(
        None, description="用户券详情"
    )
    fail_voucher_list: Optional[list[WithdrawConsumeFailVoucherList]] = Field(
        None,
        description="无法操作的券，在明确有券无法核销时返回，含无法核销原因,当API返回10027061时返回",
    )


class GetVoucherRequest(BaseRequest):
    """查询用户的团购优惠详情的请求参数.

    Attributes:
        encrypted_code: 用户订单详情页展示的二维码，需要进行URL解码。
        code: 用户的券code，查询用户的券接口返回的code。
        sku_id: 使用encrypted_code查询时，不用传sku_id。
    """

    encrypted_code: Optional[str] = Field(
        None, description="用户订单详情页展示的二维码，需要进行URL解码。"
    )
    code: Optional[str] = Field(
        None, description="用户的券code，查询用户的券接口返回的code。"
    )
    sku_id: Optional[str] = Field(
        None, description="使用encrypted_code查询时，不用传sku_id。"
    )


class FindVoucherRequest(BaseRequest):
    """查询用户的团购优惠列表的请求参数.

    Attributes:
        open_id: 用户openid。
        status: 不填代表查所有券。
        page_size: 页大小值限制: 1 ≤ value ≤ 50。
        page_ctx: 翻页上下文，第一次请求填空，后续请求值为上次请求的返回。
    """

    open_id: str = Field(alias="openid", description="用户openid。")
    status: Optional[int] = Field(None, description="不填代表查所有券。")
    page_size: int = Field(ge=1, le=50, description="页大小值限制: 1 ≤ value ≤ 50。")
    page_ctx: str = Field(
        description="翻页上下文，第一次请求填空，后续请求值为上次请求的返回。"
    )


class ConsumeVoucherRequest(BaseRequest):
    """核销用户的团购优惠的请求参数.

    Attributes:
        consume_request_no: 核销操作幂等串，商户自定义，请保证在小店下唯一 size最长128字节。
        encrypted_codes: 用户订单详情页跳转商家上小程序时可以从path上获取。
        codes: 用户的券code，用户订单详情页面的二维码扫码后获得，查询用户的团购优惠详情接口返回的code。
        sku_id: 如果不是使用encrypted_code核销，sku_id必传。
        consume_store_name: 如果需要在C端展示券的核销门店名称，可以选填（仅作为展示）size最长128字节。
        consume_channel: 核销渠道。
        out_store_id: 核销门店id，商家自定义的门店id（仅作为商家门店标记）。
        reserve_no: 如果商家在预约白名单内，且商品开启了预约，则一定要先预约才能核销。
    """

    consume_request_no: Annotated[str, max_utf8_bytes(128)] = Field(
        description="核销操作幂等串，商户自定义，请保证在小店下唯一 size最长128字节。"
    )
    encrypted_codes: Optional[List[str]] = Field(
        None, description="用户订单详情页跳转商家上小程序时可以从path上获取。"
    )
    codes: Optional[List[str]] = Field(
        None,
        description="用户的券code，用户订单详情页面的二维码扫码后获得，查询用户的团购优惠详情接口返回的code。",
    )
    sku_id: Optional[str] = Field(
        None, description="如果不是使用encrypted_code核销，sku_id必传。"
    )
    consume_store_name: Optional[Annotated[str, max_utf8_bytes(128)]] = Field(
        None,
        description="如果需要在C端展示券的核销门店名称，可以选填（仅作为展示）size最长128字节。",
    )
    consume_channel: int = Field(description="核销渠道。")
    out_store_id: Optional[str] = Field(
        None, description="核销门店id，商家自定义的门店id（仅作为商家门店标记）。"
    )
    reserve_no: Optional[str] = Field(
        None,
        description="如果商家在预约白名单内，且商品开启了预约，则一定要先预约才能核销。",
    )
