from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse


class CreateUrlResponse(BaseResponse):
    repayment_url: str = Field(description="还款链接")
    expire_at: str = Field(description="链接过期时间")


class CreateUrlRequest(BaseRequest):
    out_user_id: str = Field(description="商户用户ID。")
    organization_id: str = Field(description="机构ID。")
