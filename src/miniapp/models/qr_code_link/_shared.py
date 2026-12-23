"""小程序链接与二维码公共字段的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseResponse


class QueryUrlLinkQuotaInfo(BaseResponse):
    """URL 链接生成额度.

    Attributes:
        remain_visit_quota: URL Scheme（加密+明文）/加密 URL Link 单天剩余访问次数。
    """

    remain_visit_quota: Optional[int] = Field(
        None, description="URL Scheme（加密+明文）/加密 URL Link 单天剩余访问次数"
    )
