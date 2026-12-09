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
    type: Required[Literal["APPID"]]
    appid: Required[Annotated[str, Field(min_length=1, max_length=32)]]
    merchant_id: Optional[Annotated[str, Field(max_length=15)]]


class MerchantPartnerFields(RequestFields, total=False):
    type: Required[Literal["MERCHANT"]]
    merchant_id: Required[Annotated[str, Field(min_length=1, max_length=15)]]
    appid: Optional[Annotated[str, Field(max_length=32)]]


PartnerFields = Annotated[
    Union[AppPartnerFields, MerchantPartnerFields], Field(discriminator="type")
]


class AuthorizedDataFields(RequestFields, total=False):
    business_type: Required[Literal["FAVOR_STOCK", "BUSIFAVOR_STOCK"]]
    stock_id: Required[Annotated[str, Field(min_length=1, max_length=20)]]


class GetPartnershipsParams(BaseRequest):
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
        return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


class BuildPartner(BaseResponse):
    type: str = Field(description="合作方类别")
    app_id: Optional[str] = Field(
        None, alias="appid", max_length=32, description="合作方Appid"
    )
    merchant_id: Optional[str] = Field(None, max_length=15, description="合作方商户ID")


class BuildAuthorizedData(BaseResponse):
    business_type: str = Field(description="授权业务类别")
    stock_id: Optional[str] = Field(None, max_length=20, description="授权批次ID")


class BuildResponse(BaseResponse):
    partner: BuildPartner = Field(description="合作方信息")
    authorized_data: BuildAuthorizedData = Field(description="被授权数据")
    state: str = Field(description="合作状态")
    build_time: str = Field(max_length=32, description="建立合作关系时间")
    create_time: str = Field(max_length=32, description="创建时间")
    update_time: str = Field(max_length=32, description="更新时间")


class GetPartnershipsData(BaseResponse):
    partner: BuildPartner = Field(description="合作方信息")
    authorized_data: BuildAuthorizedData = Field(description="被授权数据")
    build_time: str = Field(max_length=32, description="建立合作关系时间")
    terminate_time: Optional[str] = Field(
        None, max_length=32, description="终止合作关系时间"
    )
    create_time: str = Field(max_length=32, description="创建时间")
    update_time: str = Field(max_length=32, description="更新时间")


class GetPartnershipsResponse(BaseResponse):
    data: Optional[list[GetPartnershipsData]] = Field(
        None, description="合作关系结果集"
    )
    offset: int = Field(description="分页页码")
    limit: int = Field(description="分页大小")
    total_count: Optional[int] = Field(None, ge=0, description="总数量")


class BuildRequest(BaseRequest):
    partner: RequestObject[PartnerFields] = Field(description="合作方信息。")
    authorized_data: RequestObject[AuthorizedDataFields] = Field(
        description="被授权数据。"
    )
