"""小程序链接与二维码 URL 链接的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse
from ._shared import QueryUrlLinkQuotaInfo


class CloudBaseFields(RequestFields, total=False):
    """云开发静态网站自定义 H5 配置参数.

    Attributes:
        env: 云开发环境。
        domain: 静态网站自定义域名，不填则使用默认域名。
        path: 云开发静态网站 H5 页面路径，不可携带 query。
        query: 查询参数。
        resource_appid: 资源所属应用 ID。
    """

    env: Optional[str]
    domain: Optional[str]
    path: Optional[str]
    query: Optional[str]
    resource_appid: Optional[str]


class GenerateUrlLinkResponse(BaseResponse):
    """获取加密URLLink的响应数据.

    Attributes:
        url_link: 生成的小程序 URL Link。
    """

    url_link: Optional[str] = Field(None, description="生成的小程序 URL Link")


class QueryUrlLinkUrlLinkInfoCloudBase(BaseResponse):
    """云开发信息.

    Attributes:
        env: 环境标识。
        doamin: 云开发域名。
        path: 页面路径。
        query: 查询参数。
        resource_app_id: 资源所属应用的 AppID。协议字段为 resource_appid。
    """

    env: Optional[str] = Field(None, description="环境标识")
    doamin: Optional[str] = Field(None, description="云开发域名")
    path: Optional[str] = Field(None, description="页面路径")
    query: Optional[str] = Field(None, description="查询参数")
    resource_app_id: Optional[str] = Field(
        None, alias="resource_appid", description="资源所属应用的 AppID"
    )


class QueryUrlLinkUrlLinkInfo(BaseResponse):
    """url_link 配置.

    Attributes:
        app_id: 小程序 appid。
        path: 小程序页面路径。
        query: 小程序页面query。
        create_time: 创建时间，为 Unix 时间戳。
        expire_time: 到期失效时间，为 Unix 时间戳，0 表示永久生效。
        env_version: 要打开的小程序版本。
        cloud_base: 云开发信息。
    """

    app_id: Optional[str] = Field(None, alias="appid", description="小程序 appid")
    path: Optional[str] = Field(None, description="小程序页面路径")
    query: Optional[str] = Field(None, description="小程序页面query")
    create_time: Optional[int] = Field(None, description="创建时间，为 Unix 时间戳")
    expire_time: Optional[int] = Field(
        None, description="到期失效时间，为 Unix 时间戳，0 表示永久生效"
    )
    env_version: Optional[str] = Field(None, description="要打开的小程序版本")
    cloud_base: Optional[QueryUrlLinkUrlLinkInfoCloudBase] = Field(
        None, description="云开发信息"
    )


class QueryUrlLinkResponse(BaseResponse):
    """查询加密URLLink的响应数据.

    Attributes:
        url_link_info: url_link 配置。
        quota_info: quota 配置。
    """

    url_link_info: Optional[QueryUrlLinkUrlLinkInfo] = Field(
        None, description="url_link 配置"
    )
    quota_info: Optional[QueryUrlLinkQuotaInfo] = Field(None, description="quota 配置")


class GenerateUrlLinkRequest(BaseRequest):
    """获取加密URLLink的请求参数.

    Attributes:
        path: 通过 URL Link 进入的小程序页面路径，必须是已经发布的小程序存在的页面，不可携带 query。
        query: 通过 URL Link 进入小程序时的query，最大1024个字符，只支持数字，大小写英文以及部分特殊字符：!#$&'()*+,/:;=?@-._~%。
        expire_type: 默认值0.小程序 URL Link 失效类型，失效时间：0，失效间隔天数：1。
        expire_time: 到期失效的 URL Link 的失效时间，为 Unix 时间戳。
        expire_interval: 到期失效的URL Link的失效间隔天数。
        cloud_base: 云开发静态网站自定义 H5 配置参数，可配置中转的云开发 H5 页面。
        env_version: 默认值"release"。
    """

    path: Optional[str] = Field(
        None,
        description="通过 URL Link 进入的小程序页面路径，必须是已经发布的小程序存在的页面，不可携带 query。",
    )
    query: Optional[str] = Field(
        None,
        max_length=1024,
        description="通过 URL Link 进入小程序时的query，最大1024个字符，只支持数字，大小写英文以及部分特殊字符：!#$&'()*+,/:;=?@-._~%。",
    )
    expire_type: Optional[int] = Field(
        0,
        description="默认值0.小程序 URL Link 失效类型，失效时间：0，失效间隔天数：1。",
    )
    expire_time: Optional[int] = Field(
        None, description="到期失效的 URL Link 的失效时间，为 Unix 时间戳。"
    )
    expire_interval: Optional[int] = Field(
        None, description="到期失效的URL Link的失效间隔天数。"
    )
    cloud_base: Optional[RequestObject[CloudBaseFields]] = Field(
        None,
        description="云开发静态网站自定义 H5 配置参数，可配置中转的云开发 H5 页面。",
    )
    env_version: Optional[str] = Field("release", description='默认值"release"。')


class QueryUrlLinkRequest(BaseRequest):
    """查询加密URLLink的请求参数.

    Attributes:
        url_link: 小程序加密 url_link。
        query_type: 查询类型。
    """

    url_link: Optional[str] = Field(None, description="小程序加密 url_link。")
    query_type: Optional[int] = Field(None, description="查询类型。")
