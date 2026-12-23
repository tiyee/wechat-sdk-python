"""公众号用户管理公共字段的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseResponse


class GetTagFansData(BaseResponse):
    """标签下的用户信息.

    Attributes:
        open_id: 粉丝 openid 列表。
    """

    open_id: Optional[list[str]] = Field(
        None, alias="openid", description="粉丝 openid 列表"
    )
