from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse


class GetCommitStatusParams(BaseRequest):
    sub_mch_id: Optional[str] = Field(
        None, alias="sub_mchid", max_length=32, description="子商户号"
    )
    brand_id: int = Field(alias="brandid", description="品牌ID")
    app_id: str = Field(
        alias="appid", max_length=128, min_length=1, description="应用ID"
    )


class GetCommitStatusResponse(BaseResponse):
    points_commit_status: Optional[str] = Field(None, description="商圈会员待积分状态")
