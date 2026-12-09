from typing import Annotated, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse
from ._shared import QueryUrlLinkQuotaInfo


class JumpWxaFields(RequestFields, total=False):
    path: Optional[str]
    query: Optional[str]
    env_version: Optional[str]


class SchemeDestination(RequestFields, total=False):
    env_version: Annotated[Optional[str], Field(default="release")]


class GenerateNfcSchemeResponse(BaseResponse):
    open_link: Optional[str] = Field(
        None, alias="openlink", description="生成的小程序 scheme 码"
    )


class GenerateSchemeResponse(BaseResponse):
    open_link: Optional[str] = Field(
        None, alias="openlink", description="生成的小程序 scheme 码"
    )


class QuerySchemeSchemeInfo(BaseResponse):
    app_id: Optional[str] = Field(None, alias="appid", description="小程序 appid")
    path: Optional[str] = Field(None, description="小程序页面路径")
    query: Optional[str] = Field(None, description="小程序页面query")
    create_time: Optional[int] = Field(None, description="创建时间，为 Unix 时间戳")
    expire_time: Optional[int] = Field(
        None, description="到期失效时间，为 Unix 时间戳，0 表示永久生效"
    )
    env_version: Optional[str] = Field(None, description="要打开的小程序版本")


class QuerySchemeResponse(BaseResponse):
    scheme_info: Optional[QuerySchemeSchemeInfo] = Field(
        None, description="scheme 信息"
    )
    quota_info: Optional[QueryUrlLinkQuotaInfo] = Field(None, description="quota 配置")


class GenerateNFCSchemeRequest(BaseRequest):
    jump_wxa: Optional[RequestObject[JumpWxaFields]] = Field(
        None, description="跳转到的目标小程序信息。"
    )
    model_id: str = Field(description="scheme对应的设备model_id。")
    sn: Optional[str] = Field(
        None, description="scheme对应的设备sn，仅一机一码时填写。"
    )


class GenerateSchemeRequest(BaseRequest):
    jump_wxa: Optional[RequestObject[SchemeDestination]] = Field(
        None, description="跳转到的目标小程序信息。"
    )
    expire_time: Optional[int] = Field(
        None, description="到期失效的 scheme 码的失效时间，为 Unix 时间戳。"
    )
    expire_type: Optional[int] = Field(
        0,
        description="默认值0，到期失效的 scheme 码失效类型，失效时间：0，失效间隔天数：1。",
    )
    expire_interval: Optional[int] = Field(
        None, description="到期失效的 scheme 码的失效间隔天数。"
    )
    is_expire: Optional[bool] = Field(None, description="是否设置链接的失效时间。")


class QuerySchemeRequest(BaseRequest):
    scheme: Optional[str] = Field(None, description="小程序 scheme 码。")
    query_type: Optional[int] = Field(None, description="查询类型。")
