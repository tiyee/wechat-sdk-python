from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseResponse


class ListSpuPromotionTalentsListBaseTalentInfo(BaseResponse):
    nickname: Optional[str] = Field(None, description="带货者昵称")
    head_img: Optional[str] = Field(None, description="带货者头像")
    talent_app_id: Optional[str] = Field(
        None, alias="talent_appid", description="带货者appid"
    )
