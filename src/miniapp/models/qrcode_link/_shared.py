from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseResponse


class QueryUrlLinkQuotaInfo(BaseResponse):
    remain_visit_quota: Optional[int] = Field(
        None, description="URL Scheme（加密+明文）/加密 URL Link 单天剩余访问次数"
    )
