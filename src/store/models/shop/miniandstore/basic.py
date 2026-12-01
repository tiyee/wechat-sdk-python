from typing import Literal, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class UploadEcFileParams(BaseRequest):
    upload_type: Literal[0] = Field(description="上传方式")
    open_id: str = Field(
        alias="openid", min_length=1, description="上传文件关联的用户 OpenID"
    )


class UploadEcUrlParams(BaseRequest):
    upload_type: Literal[1] = Field(description="上传方式")


class GetDownloadUrlResponse(BaseResponse):
    expire_time: Optional[int] = Field(
        None, description="链接到期时间(秒)，有效期10分钟"
    )
    url: Optional[str] = Field(None, description="文件下载链接")


class UploadEcResponse(BaseResponse):
    media_id: Optional[str] = Field(None, description="文件media_id")


class GetDownloadUrlRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="下单用户openid。")
    order_id: str = Field(description="用户下单的订单号。")


class UploadEcRequest(BaseRequest):
    open_id: str = Field(
        alias="openid", description="上传资料的用户openid（upload_type=1时必填）。"
    )
    file_url: str = Field(
        description="上传文件的url，支持图片、CAD、3dMax、压缩包、PDF,Excel、Word等。"
    )
