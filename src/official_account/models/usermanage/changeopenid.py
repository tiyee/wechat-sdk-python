from typing import List, Optional, Union

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class ChangeOpenIDResultList(BaseResponse):
    ori_openid: Optional[str] = Field(None, description="旧openid")
    new_openid: Optional[str] = Field(None, description="新openid")
    err_msg: Optional[str] = Field(None, description="错误描述")


class ChangeOpenIDResponse(BaseResponse):
    result_list: Optional[list[ChangeOpenIDResultList]] = Field(
        None, description="openid结果列表"
    )


class ChangeOpenIDRequest(BaseRequest):
    from_appid: str = Field(description="原账号的原始id，不是appid。")
    openid_list: Union[List[str], str] = Field(
        description="第1步中拉取的原账号用户列表，这些必须是旧账号目前关注的才行，否则会出错。"
    )
