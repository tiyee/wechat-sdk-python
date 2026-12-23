"""微信支付营销合作关系的数据模型."""

import json
from typing import Annotated, Literal, Optional, Union

from pydantic import Field, field_serializer
from typing_extensions import Required

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONObject,
    RequestFields,
    RequestObject,
)


class AppPartnerFields(RequestFields, total=False):
    """以应用标识指定的合作方.

    Attributes:
        type: 合作方类别。
        appid: 应用 AppID，最小长度为 1，最大长度为 32。
        merchant_id: 商户 ID，最大长度为 15。
    """

    type: Required[Literal["APPID"]]
    appid: Required[Annotated[str, Field(min_length=1, max_length=32)]]
    merchant_id: Optional[Annotated[str, Field(max_length=15)]]


class MerchantPartnerFields(RequestFields, total=False):
    """以商户号指定的合作方.

    Attributes:
        type: 合作方类别。
        merchant_id: 商户 ID，最小长度为 1，最大长度为 15。
        appid: 应用 AppID，最大长度为 32。
    """

    type: Required[Literal["MERCHANT"]]
    merchant_id: Required[Annotated[str, Field(min_length=1, max_length=15)]]
    appid: Optional[Annotated[str, Field(max_length=32)]]


PartnerFields = Annotated[
    Union[AppPartnerFields, MerchantPartnerFields], Field(discriminator="type")
]


class AuthorizedDataFields(RequestFields, total=False):
    """被授权数据.

    Attributes:
        business_type: 授权业务类别。
        stock_id: 库存 ID，最小长度为 1，最大长度为 20。
    """

    business_type: Required[Literal["FAVOR_STOCK", "BUSIFAVOR_STOCK"]]
    stock_id: Required[Annotated[str, Field(min_length=1, max_length=20)]]


class GetPartnershipsParams(BaseRequest):
    """查询合作关系列表的查询参数.

    Attributes:
        limit: 分页大小。
        offset: 分页页码。
        partner: 合作方信息。
        authorized_data: 被授权数据。
    """

    limit: Optional[int] = Field(None, ge=0, le=50, description="分页大小")
    offset: Optional[int] = Field(None, ge=0, description="分页页码")
    partner: Optional[RequestObject[PartnerFields]] = Field(
        None, description="合作方信息"
    )
    authorized_data: RequestObject[AuthorizedDataFields] = Field(
        description="被授权数据"
    )

    @field_serializer("partner", "authorized_data", when_used="json-unless-none")
    def encode_filter(self, value: JSONObject) -> str:
        """编码查询过滤条件.

        Args:
            value (JSONObject): 待处理的值。

        Returns:
            str: 编码后的过滤条件。
        """
        return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


class BuildPartner(BaseResponse):
    """合作方信息.

    Attributes:
        type: 合作方类别。
        app_id: 合作方Appid。协议字段为 appid。
        merchant_id: 合作方商户ID。
    """

    type: str = Field(description="合作方类别")
    app_id: Optional[str] = Field(
        None, alias="appid", max_length=32, description="合作方Appid"
    )
    merchant_id: Optional[str] = Field(None, max_length=15, description="合作方商户ID")


class BuildAuthorizedData(BaseResponse):
    """被授权数据.

    Attributes:
        business_type: 授权业务类别。
        stock_id: 授权批次ID。
    """

    business_type: str = Field(description="授权业务类别")
    stock_id: Optional[str] = Field(None, max_length=20, description="授权批次ID")


class BuildResponse(BaseResponse):
    """建立合作关系的响应数据.

    Attributes:
        partner: 合作方信息。
        authorized_data: 被授权数据。
        state: 合作状态。
        build_time: 建立合作关系时间。
        create_time: 创建时间。
        update_time: 更新时间。
    """

    partner: BuildPartner = Field(description="合作方信息")
    authorized_data: BuildAuthorizedData = Field(description="被授权数据")
    state: str = Field(description="合作状态")
    build_time: str = Field(max_length=32, description="建立合作关系时间")
    create_time: str = Field(max_length=32, description="创建时间")
    update_time: str = Field(max_length=32, description="更新时间")


class GetPartnershipsData(BaseResponse):
    """合作关系结果集条目.

    Attributes:
        partner: 合作方信息。
        authorized_data: 被授权数据。
        build_time: 建立合作关系时间。
        terminate_time: 终止合作关系时间。
        create_time: 创建时间。
        update_time: 更新时间。
    """

    partner: BuildPartner = Field(description="合作方信息")
    authorized_data: BuildAuthorizedData = Field(description="被授权数据")
    build_time: str = Field(max_length=32, description="建立合作关系时间")
    terminate_time: Optional[str] = Field(
        None, max_length=32, description="终止合作关系时间"
    )
    create_time: str = Field(max_length=32, description="创建时间")
    update_time: str = Field(max_length=32, description="更新时间")


class GetPartnershipsResponse(BaseResponse):
    """查询合作关系列表的响应数据.

    Attributes:
        data: 合作关系结果集。
        offset: 分页页码。
        limit: 分页大小。
        total_count: 总数量。
    """

    data: Optional[list[GetPartnershipsData]] = Field(
        None, description="合作关系结果集"
    )
    offset: int = Field(description="分页页码")
    limit: int = Field(description="分页大小")
    total_count: Optional[int] = Field(None, ge=0, description="总数量")


class BuildRequest(BaseRequest):
    """建立合作关系的请求参数.

    Attributes:
        partner: 合作方信息。
        authorized_data: 被授权数据。
    """

    partner: RequestObject[PartnerFields] = Field(description="合作方信息。")
    authorized_data: RequestObject[AuthorizedDataFields] = Field(
        description="被授权数据。"
    )
