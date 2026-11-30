from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse


class GetCommitStatusParams(BaseRequest):
    sub_mchid: Optional[str] = Field(None, max_length=32, description="子商户号")
    brandid: int = Field(description="品牌ID")
    appid: str = Field(max_length=128, min_length=1, description="应用ID")


class GetCommitStatusResponse(BaseResponse):
    points_commit_status: Optional[str] = Field(None, description="商圈会员待积分状态")
