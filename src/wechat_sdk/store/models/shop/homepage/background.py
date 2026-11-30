from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse


class SubmitbackgroundapplyResponse(BaseResponse):
    apply_id: Optional[int] = Field(None, description="申请编号")


class GetBackgroundApply(BaseResponse):
    apply_id: Optional[int] = Field(None, description="申请编号")
    state: Optional[JSONNumber] = Field(None, description="申请状态")
    audit_desc: Optional[str] = Field(None, description="审核结果描述")
    img_url: Optional[str] = Field(None, description="图片url")


class GetBackgroundResponse(BaseResponse):
    img_url: Optional[str] = Field(None, description="当前生效的背景图片url")
    apply: Optional[GetBackgroundApply] = Field(
        None, description="最近一次流程中的申请"
    )


class SubmitbackgroundapplyRequest(BaseRequest):
    img_url: str = Field(description="图片链接。")


class CancelbackgroundapplyRequest(BaseRequest):
    apply_id: int = Field(description="申请编号。")
