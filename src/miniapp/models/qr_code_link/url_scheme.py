"""小程序链接与二维码 URL 跳转的数据模型."""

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
    """跳转到的目标小程序信息.

    Attributes:
        path: 页面路径。
        query: 查询参数。
        env_version: 环境版本。
    """

    path: Optional[str]
    query: Optional[str]
    env_version: Optional[str]


class SchemeDestination(RequestFields, total=False):
    """跳转到的目标小程序信息.

    Attributes:
        env_version: 环境版本。
    """

    env_version: Annotated[Optional[str], Field(default="release")]


class GenerateNfcSchemeResponse(BaseResponse):
    """获取NFC的小程序scheme的响应数据.

    Attributes:
        open_link: 生成的小程序 scheme 码。协议字段为 openlink。
    """

    open_link: Optional[str] = Field(
        None, alias="openlink", description="生成的小程序 scheme 码"
    )


class GenerateSchemeResponse(BaseResponse):
    """获取加密scheme码的响应数据.

    Attributes:
        open_link: 生成的小程序 scheme 码。协议字段为 openlink。
    """

    open_link: Optional[str] = Field(
        None, alias="openlink", description="生成的小程序 scheme 码"
    )


class QuerySchemeSchemeInfo(BaseResponse):
    """scheme 信息.

    Attributes:
        app_id: 小程序 appid。
        path: 小程序页面路径。
        query: 小程序页面query。
        create_time: 创建时间，为 Unix 时间戳。
        expire_time: 到期失效时间，为 Unix 时间戳，0 表示永久生效。
        env_version: 要打开的小程序版本。
    """

    app_id: Optional[str] = Field(None, alias="appid", description="小程序 appid")
    path: Optional[str] = Field(None, description="小程序页面路径")
    query: Optional[str] = Field(None, description="小程序页面query")
    create_time: Optional[int] = Field(None, description="创建时间，为 Unix 时间戳")
    expire_time: Optional[int] = Field(
        None, description="到期失效时间，为 Unix 时间戳，0 表示永久生效"
    )
    env_version: Optional[str] = Field(None, description="要打开的小程序版本")


class QuerySchemeResponse(BaseResponse):
    """查询scheme码的响应数据.

    Attributes:
        scheme_info: scheme 信息。
        quota_info: quota 配置。
    """

    scheme_info: Optional[QuerySchemeSchemeInfo] = Field(
        None, description="scheme 信息"
    )
    quota_info: Optional[QueryUrlLinkQuotaInfo] = Field(None, description="quota 配置")


class GenerateNFCSchemeRequest(BaseRequest):
    """获取NFC的小程序scheme的请求参数.

    Attributes:
        jump_wxa: 跳转到的目标小程序信息。
        model_id: scheme对应的设备model_id。
        sn: scheme对应的设备sn，仅一机一码时填写。
    """

    jump_wxa: Optional[RequestObject[JumpWxaFields]] = Field(
        None, description="跳转到的目标小程序信息。"
    )
    model_id: str = Field(description="scheme对应的设备model_id。")
    sn: Optional[str] = Field(
        None, description="scheme对应的设备sn，仅一机一码时填写。"
    )


class GenerateSchemeRequest(BaseRequest):
    """获取加密scheme码的请求参数.

    Attributes:
        jump_wxa: 跳转到的目标小程序信息。
        expire_time: 到期失效的 scheme 码的失效时间，为 Unix 时间戳。
        expire_type: 默认值0，到期失效的 scheme 码失效类型，失效时间：0，失效间隔天数：1。
        expire_interval: 到期失效的 scheme 码的失效间隔天数。
        is_expire: 是否设置链接的失效时间。
    """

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
    """查询scheme码的请求参数.

    Attributes:
        scheme: 小程序 scheme 码。
        query_type: 查询类型。
    """

    scheme: Optional[str] = Field(None, description="小程序 scheme 码。")
    query_type: Optional[int] = Field(None, description="查询类型。")
