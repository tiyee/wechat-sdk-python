from typing import Annotated, List, Literal, Optional

from pydantic import Field

from wechat_sdk.core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
    text_width,
)
from wechat_sdk.core.models import StatusResponse as StatusResponse


class LiveGoods(RequestFields, total=False):
    name: Optional[Annotated[str, text_width(0, 28)]]
    price: Optional[Annotated[JSONNumber, Field(multiple_of=0.01)]]
    price2: Optional[Annotated[JSONNumber, Field(multiple_of=0.01)]]


class GetGoodsInfoParams(BaseRequest):
    offset: int = Field(ge=0, description="分页条数起点")
    limit: Optional[int] = Field(
        30, ge=0, le=100, description="分页大小，默认30，不超过100"
    )
    status: Literal[0, 1, 2, 3] = Field(
        description="商品状态，0：未审核。1：审核中，2：审核通过，3：审核驳回"
    )


class AddGoodsResponse(BaseResponse):
    goods_id: Optional[JSONNumber] = Field(None, alias="goodsId", description="商品ID")
    audit_id: Optional[JSONNumber] = Field(
        None, alias="auditId", description="审核单ID"
    )


class GetGoodsAuditInfoGoods(BaseResponse):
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
    goods: Optional[list[GetGoodsAuditInfoGoods]] = Field(None, description="商品列表")
    total: Optional[int] = Field(None, description="商品个数")


class GetGoodsInfoGoods(BaseResponse):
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
    goods: Optional[list[GetGoodsInfoGoods]] = Field(None, description="商品列表")
    total: Optional[int] = Field(None, description="商品个数")


class ResubmitAuditResponse(BaseResponse):
    audit_id: Optional[JSONNumber] = Field(
        None, alias="auditId", description="审核单ID"
    )


class AddGoodsRequest(BaseRequest):
    goods_info: RequestObject[LiveGoods] = Field(
        alias="goodsInfo", description="商品信息。"
    )


class DeleteGoodsInfoRequest(BaseRequest):
    goods_id: int = Field(alias="goodsId", description="商品ID。")


class GetGoodsAuditInfoRequest(BaseRequest):
    goods_ids: List[int] = Field(description="商品ID。")


class ResetAuditRequest(BaseRequest):
    goods_id: int = Field(alias="goodsId", description="商品ID。")
    audit_id: int = Field(alias="auditId", description="审核单ID。")


class ResubmitAuditRequest(BaseRequest):
    goods_id: int = Field(alias="goodsId", description="商品ID。")


class UpdateGoodsInfoRequest(BaseRequest):
    goods_info: RequestObject[LiveGoods] = Field(
        alias="goodsInfo", description="商品信息。"
    )
