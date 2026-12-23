"""公众号用户管理用户标识迁移的数据模型."""

from typing import List, Optional, Union

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse
from ....core.models import StatusResponse as StatusResponse


class ChangeOpenIDResultList(BaseResponse):
    """openid结果条目.

    Attributes:
        ori_open_id: 旧openid。协议字段为 ori_openid。
        new_open_id: 新openid。协议字段为 new_openid。
        err_msg: 错误描述。
    """

    ori_open_id: Optional[str] = Field(None, alias="ori_openid", description="旧openid")
    new_open_id: Optional[str] = Field(None, alias="new_openid", description="新openid")
    err_msg: Optional[str] = Field(None, description="错误描述")


class ChangeOpenIDResponse(BaseResponse):
    """在账号迁移后将原账号下的 OpenID 转换为新账号对应的 OpenID的响应数据.

    Attributes:
        result_list: openid结果列表。
    """

    result_list: Optional[list[ChangeOpenIDResultList]] = Field(
        None, description="openid结果列表"
    )


class ChangeOpenIDRequest(BaseRequest):
    """在账号迁移后将原账号下的 OpenID 转换为新账号对应的 OpenID的请求参数.

    Attributes:
        from_app_id: 原账号的原始id，不是appid。协议字段为 from_appid。
        open_id_list: 第1步中拉取的原账号用户列表，这些必须是旧账号目前关注的才行，否则会出错。协议字段为 openid_list。
    """

    from_app_id: str = Field(
        alias="from_appid", description="原账号的原始id，不是appid。"
    )
    open_id_list: Union[List[str], str] = Field(
        alias="openid_list",
        description="第1步中拉取的原账号用户列表，这些必须是旧账号目前关注的才行，否则会出错。",
    )
