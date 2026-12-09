from typing import Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class SceneFields(RequestFields, total=False):
    scene_id: Optional[JSONNumber]
    scene_str: Optional[str]


class ActionInfoFields(RequestFields, total=False):
    scene: Optional[SceneFields]


class CreateQrCodeResponse(BaseResponse):
    ticket: Optional[str] = Field(
        None, description="获取的二维码ticket，凭借此ticket可以在有效时间内换取二维码"
    )
    expire_seconds: Optional[int] = Field(
        None, ge=0, le=2592000, description="该二维码有效时间，以秒为单位"
    )
    url: Optional[str] = Field(
        None,
        description="二维码图片解析后的地址，开发者可根据该地址自行生成需要的二维码图片",
    )


class CreateQRCodeRequest(BaseRequest):
    expire_seconds: Optional[int] = Field(
        None,
        le=2592000,
        description="二维码有效时间（秒），最大2592000，仅临时二维码需要。",
    )
    action_name: str = Field(description="二维码类型。")
    action_info: RequestObject[ActionInfoFields] = Field(description="二维码详细信息。")
