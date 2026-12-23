"""微信小店小程序与小店合作基础服务的数据模型."""

from typing import Literal, Optional

from pydantic import Field

from .....core.models import BaseRequest, BaseResponse
from .....core.models import StatusResponse as StatusResponse


class UploadEcFileParams(BaseRequest):
    """上传资料的查询参数.

    Attributes:
        upload_type: 上传方式。
        open_id: 上传文件关联的用户 OpenID。协议字段为 openid。
    """

    upload_type: Literal[0] = Field(description="上传方式")
    open_id: str = Field(
        alias="openid", min_length=1, description="上传文件关联的用户 OpenID"
    )


class UploadEcUrlParams(BaseRequest):
    """上传资料的查询参数.

    Attributes:
        upload_type: 上传方式。
    """

    upload_type: Literal[1] = Field(description="上传方式")


class GetDownloadUrlResponse(BaseResponse):
    """获取文件下载链接的响应数据.

    Attributes:
        expire_time: 链接到期时间(秒)，有效期10分钟。
        url: 文件下载链接。
    """

    expire_time: Optional[int] = Field(
        None, description="链接到期时间(秒)，有效期10分钟"
    )
    url: Optional[str] = Field(None, description="文件下载链接")


class UploadEcResponse(BaseResponse):
    """上传资料的响应数据.

    Attributes:
        media_id: 文件media_id。
    """

    media_id: Optional[str] = Field(None, description="文件media_id")


class GetDownloadUrlRequest(BaseRequest):
    """获取文件下载链接的请求参数.

    Attributes:
        open_id: 下单用户openid。
        order_id: 用户下单的订单号。
    """

    open_id: str = Field(alias="openid", description="下单用户openid。")
    order_id: str = Field(description="用户下单的订单号。")


class UploadEcRequest(BaseRequest):
    """上传资料的请求参数.

    Attributes:
        open_id: 上传资料的用户openid（upload_type=1时必填）。
        file_url: 上传文件的url，支持图片、CAD、3dMax、压缩包、PDF,Excel、Word等。
    """

    open_id: str = Field(
        alias="openid", description="上传资料的用户openid（upload_type=1时必填）。"
    )
    file_url: str = Field(
        description="上传文件的url，支持图片、CAD、3dMax、压缩包、PDF,Excel、Word等。"
    )
