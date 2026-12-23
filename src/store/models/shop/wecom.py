"""微信小店企业微信的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse
from ....core.models import StatusResponse as StatusResponse


class ShopGetWeComOpenIDData(BaseResponse):
    """回包信息.

    Attributes:
        wecom_corp_id: 企业微信id。
        wecom_user_id: 企业微信账号id。
    """

    wecom_corp_id: Optional[str] = Field(None, description="企业微信id")
    wecom_user_id: Optional[str] = Field(None, description="企业微信账号id")


class ShopGetWeComOpenIDResponse(BaseResponse):
    """获取关联账号企微id的响应数据.

    Attributes:
        data: 回包信息。
    """

    data: Optional[ShopGetWeComOpenIDData] = Field(None, description="回包信息")


class ShopGetWeComOpenIDRequest(BaseRequest):
    """获取关联账号企微id的请求参数.

    Attributes:
        corp_id: 见企微文档基本概念介绍corpid小节。
        user_id: 见企微文档基本概念介绍userid小节, 需要保证user_id属于corp_id。
    """

    corp_id: str = Field(description="见企微文档基本概念介绍corpid小节。")
    user_id: Optional[str] = Field(
        None,
        description="见企微文档基本概念介绍userid小节, 需要保证user_id属于corp_id。",
    )
