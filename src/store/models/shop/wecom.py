from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class ShopGetWeComOpenIDData(BaseResponse):
    wecom_corp_id: Optional[str] = Field(None, description="企业微信id")
    wecom_user_id: Optional[str] = Field(None, description="企业微信账号id")


class ShopGetWeComOpenIDResponse(BaseResponse):
    data: Optional[ShopGetWeComOpenIDData] = Field(None, description="回包信息")


class ShopGetWeComOpenIDRequest(BaseRequest):
    corp_id: str = Field(description="见企微文档基本概念介绍corpid小节。")
    user_id: Optional[str] = Field(
        None,
        description="见企微文档基本概念介绍userid小节, 需要保证user_id属于corp_id。",
    )
