"""微信小店优选联盟公共字段的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import BaseResponse


class ListSpuPromotionTalentsListBaseTalentInfo(BaseResponse):
    """推广商品的达人资料.

    Attributes:
        nickname: 带货者昵称。
        head_img: 带货者头像。
        talent_app_id: 带货者appid。协议字段为 talent_appid。
    """

    nickname: Optional[str] = Field(None, description="带货者昵称")
    head_img: Optional[str] = Field(None, description="带货者头像")
    talent_app_id: Optional[str] = Field(
        None, alias="talent_appid", description="带货者appid"
    )
