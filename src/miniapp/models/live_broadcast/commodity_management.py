"""小程序直播商品管理的数据模型."""

from typing import Annotated, List, Literal, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
    text_width,
)
from ....core.models import StatusResponse as StatusResponse


class LiveGoods(RequestFields, total=False):
    """商品信息.

    Attributes:
        name: 商品名称，最长 14 个汉字，1 个汉字相当于 2 个字符。
        price: 价格，单位为元，最多保留两位小数。
        price2: 第二档价格，单位为元，最多保留两位小数。
    """

    name: Optional[Annotated[str, text_width(0, 28)]]
    price: Optional[Annotated[JSONNumber, Field(multiple_of=0.01)]]
    price2: Optional[Annotated[JSONNumber, Field(multiple_of=0.01)]]


class GetGoodsInfoParams(BaseRequest):
    """获取商品列表的查询参数.

    Attributes:
        offset: 分页条数起点。
        limit: 分页大小，默认30，不超过100。
        status: 商品状态，0：未审核。1：审核中，2：审核通过，3：审核驳回。
    """

    offset: int = Field(ge=0, description="分页条数起点")
    limit: Optional[int] = Field(
        30, ge=0, le=100, description="分页大小，默认30，不超过100"
    )
    status: Literal[0, 1, 2, 3] = Field(
        description="商品状态，0：未审核。1：审核中，2：审核通过，3：审核驳回"
    )


class AddGoodsResponse(BaseResponse):
    """添加并提审商品的响应数据.

    Attributes:
        goods_id: 商品ID。协议字段为 goodsId。
        audit_id: 审核单ID。协议字段为 auditId。
    """

    goods_id: Optional[JSONNumber] = Field(None, alias="goodsId", description="商品ID")
    audit_id: Optional[JSONNumber] = Field(
        None, alias="auditId", description="审核单ID"
    )


class GetGoodsAuditInfoGoods(BaseResponse):
    """商品条目.

    Attributes:
        goods_id: 商品ID。
        name: 商品名称，最长14个汉字，1个汉字相当于2个字符。
        cover_img_url: 填入mediaID（mediaID获取后，三天内有效）。
        url: 商品详情页的小程序路径，路径参数存在 url 的，该参数的值需要进行 encode 处理再填入。
        price_type: 价格类型，1：一口价（只需要传入price，price2不传） 2：价格区间（price字段为左边界，price2字段为右边界，price和price2必传） 3：显示折扣价（price字段为原价，price2字段为现价， price和price2必传）。协议字段为 priceType。
        price: 数字，最多保留两位小数，单位元。
        price2: 数字，最多保留两位小数，单位元。
        audit_status: 审核状态（0：未审核，1：审核中，2:审核通过，3审核失败）。
        third_party_tag: 1、2：表示是为 API 添加商品，否则是直播控制台添加的商品。
        third_party_app_id: 当商品为第三方小程序的商品则填写为对应第三方小程序的appid，自身小程序商品则填空。协议字段为 thirdPartyAppid。
    """

    goods_id: Optional[str] = Field(None, description="商品ID")
    name: Optional[str] = Field(
        None, description="商品名称，最长14个汉字，1个汉字相当于2个字符"
    )
    cover_img_url: Optional[str] = Field(
        None, description="填入mediaID（mediaID获取后，三天内有效）"
    )
    url: Optional[str] = Field(
        None,
        description="商品详情页的小程序路径，路径参数存在 url 的，该参数的值需要进行 encode 处理再填入",
    )
    price_type: Optional[JSONNumber] = Field(
        None,
        alias="priceType",
        description="价格类型，1：一口价（只需要传入price，price2不传） 2：价格区间（price字段为左边界，price2字段为右边界，price和price2必传） 3：显示折扣价（price字段为原价，price2字段为现价， price和price2必传）",
    )
    price: Optional[JSONNumber] = Field(
        None, description="数字，最多保留两位小数，单位元"
    )
    price2: Optional[JSONNumber] = Field(
        None, description="数字，最多保留两位小数，单位元"
    )
    audit_status: Optional[str] = Field(
        None, description="审核状态（0：未审核，1：审核中，2:审核通过，3审核失败）"
    )
    third_party_tag: Optional[JSONNumber] = Field(
        None, description="1、2：表示是为 API 添加商品，否则是直播控制台添加的商品"
    )
    third_party_app_id: Optional[str] = Field(
        None,
        alias="thirdPartyAppid",
        description="当商品为第三方小程序的商品则填写为对应第三方小程序的appid，自身小程序商品则填空",
    )


class GetGoodsAuditInfoResponse(BaseResponse):
    """获取商品的信息与审核状态的响应数据.

    Attributes:
        goods: 商品列表。
        total: 商品个数。
    """

    goods: Optional[list[GetGoodsAuditInfoGoods]] = Field(None, description="商品列表")
    total: Optional[int] = Field(None, description="商品个数")


class GetGoodsInfoGoods(BaseResponse):
    """商品条目.

    Attributes:
        goods_id: 商品ID。协议字段为 goodsId。
        name: 商品名称，最长14个汉字，1个汉字相当于2个字符。
        cover_img_url: 填入mediaID（mediaID获取后，三天内有效）。协议字段为 coverImgUrl。
        url: 商品详情页的小程序路径，路径参数存在 url 的，该参数的值需要进行 encode 处理再填入。
        price_type: 价格类型，1：一口价（只需要传入price，price2不传） 2：价格区间（price字段为左边界，price2字段为右边界，price和price2必传） 3：显示折扣价（price字段为原价，price2字段为现价， price和price2必传）。协议字段为 priceType。
        price: 数字，最多保留两位小数，单位元。
        price2: 数字，最多保留两位小数，单位元。
        third_party_tag: 1、2：表示是为 API 添加商品，否则是直播控制台添加的商品。
        third_party_app_id: 当商品为第三方小程序的商品则填写为对应第三方小程序的appid，自身小程序商品则填空。协议字段为 thirdPartyAppid。
    """

    goods_id: Optional[str] = Field(None, alias="goodsId", description="商品ID")
    name: Optional[str] = Field(
        None, description="商品名称，最长14个汉字，1个汉字相当于2个字符"
    )
    cover_img_url: Optional[str] = Field(
        None,
        alias="coverImgUrl",
        description="填入mediaID（mediaID获取后，三天内有效）",
    )
    url: Optional[str] = Field(
        None,
        description="商品详情页的小程序路径，路径参数存在 url 的，该参数的值需要进行 encode 处理再填入",
    )
    price_type: Optional[JSONNumber] = Field(
        None,
        alias="priceType",
        description="价格类型，1：一口价（只需要传入price，price2不传） 2：价格区间（price字段为左边界，price2字段为右边界，price和price2必传） 3：显示折扣价（price字段为原价，price2字段为现价， price和price2必传）",
    )
    price: Optional[JSONNumber] = Field(
        None, description="数字，最多保留两位小数，单位元"
    )
    price2: Optional[JSONNumber] = Field(
        None, description="数字，最多保留两位小数，单位元"
    )
    third_party_tag: Optional[JSONNumber] = Field(
        None, description="1、2：表示是为 API 添加商品，否则是直播控制台添加的商品"
    )
    third_party_app_id: Optional[str] = Field(
        None,
        alias="thirdPartyAppid",
        description="当商品为第三方小程序的商品则填写为对应第三方小程序的appid，自身小程序商品则填空",
    )


class GetGoodsInfoResponse(BaseResponse):
    """获取商品列表的响应数据.

    Attributes:
        goods: 商品列表。
        total: 商品个数。
    """

    goods: Optional[list[GetGoodsInfoGoods]] = Field(None, description="商品列表")
    total: Optional[int] = Field(None, description="商品个数")


class ResubmitAuditResponse(BaseResponse):
    """重新提交商品审核的响应数据.

    Attributes:
        audit_id: 审核单ID。协议字段为 auditId。
    """

    audit_id: Optional[JSONNumber] = Field(
        None, alias="auditId", description="审核单ID"
    )


class AddGoodsRequest(BaseRequest):
    """添加并提审商品的请求参数.

    Attributes:
        goods_info: 商品信息。协议字段为 goodsInfo。
    """

    goods_info: RequestObject[LiveGoods] = Field(
        alias="goodsInfo", description="商品信息。"
    )


class DeleteGoodsInfoRequest(BaseRequest):
    """删除商品的请求参数.

    Attributes:
        goods_id: 商品ID。协议字段为 goodsId。
    """

    goods_id: int = Field(alias="goodsId", description="商品ID。")


class GetGoodsAuditInfoRequest(BaseRequest):
    """获取商品的信息与审核状态的请求参数.

    Attributes:
        goods_ids: 商品ID。
    """

    goods_ids: List[int] = Field(description="商品ID。")


class ResetAuditRequest(BaseRequest):
    """撤回商品审核的请求参数.

    Attributes:
        goods_id: 商品ID。协议字段为 goodsId。
        audit_id: 审核单ID。协议字段为 auditId。
    """

    goods_id: int = Field(alias="goodsId", description="商品ID。")
    audit_id: int = Field(alias="auditId", description="审核单ID。")


class ResubmitAuditRequest(BaseRequest):
    """重新提交商品审核的请求参数.

    Attributes:
        goods_id: 商品ID。协议字段为 goodsId。
    """

    goods_id: int = Field(alias="goodsId", description="商品ID。")


class UpdateGoodsInfoRequest(BaseRequest):
    """更新商品的请求参数.

    Attributes:
        goods_info: 商品信息。协议字段为 goodsInfo。
    """

    goods_info: RequestObject[LiveGoods] = Field(
        alias="goodsInfo", description="商品信息。"
    )
