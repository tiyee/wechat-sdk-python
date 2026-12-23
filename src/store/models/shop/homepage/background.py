"""微信小店首页背景图的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import BaseRequest, BaseResponse, JSONNumber
from .....core.models import StatusResponse as StatusResponse


class SubmitBackgroundApplyResponse(BaseResponse):
    """提交背景图申请的响应数据.

    Attributes:
        apply_id: 申请编号。
    """

    apply_id: Optional[int] = Field(None, description="申请编号")


class GetBackgroundApply(BaseResponse):
    """最近一次流程中的申请的字段.

    Attributes:
        apply_id: 申请编号。
        state: 申请状态。
        audit_desc: 审核结果描述。
        img_url: 图片url。
    """

    apply_id: Optional[int] = Field(None, description="申请编号")
    state: Optional[JSONNumber] = Field(None, description="申请状态")
    audit_desc: Optional[str] = Field(None, description="审核结果描述")
    img_url: Optional[str] = Field(None, description="图片url")


class GetBackgroundResponse(BaseResponse):
    """查询背景图的响应数据.

    Attributes:
        img_url: 当前生效的背景图片url。
        apply: 最近一次流程中的申请。
    """

    img_url: Optional[str] = Field(None, description="当前生效的背景图片url")
    apply: Optional[GetBackgroundApply] = Field(
        None, description="最近一次流程中的申请"
    )


class SubmitBackgroundApplyRequest(BaseRequest):
    """提交背景图申请的请求参数.

    Attributes:
        img_url: 图片链接。
    """

    img_url: str = Field(description="图片链接。")


class CancelBackgroundApplyRequest(BaseRequest):
    """撤销主页背景图申请的请求参数.

    Attributes:
        apply_id: 申请编号。
    """

    apply_id: int = Field(description="申请编号。")
