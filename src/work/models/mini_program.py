from typing import Annotated, Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class JsCodeToSessionResponse(StatusResponse):
    """用小程序临时登录码换取用户身份和会话密钥的返回字段。"""

    corp_id: JSONValue = Field(None, alias="corpid", description="用户所属企业的corpid")
    user_id: JSONValue = Field(
        None,
        alias="userid",
        description="用户在企业内的UserID，对应管理端的账号，企业内唯一",
    )
    session_key: JSONValue = Field(None, description="会话密钥")


class TransferSessionBody(TypedDict, total=False):
    """获取下级/下游企业小程序session的 JSON 业务字段。"""

    user_id: Required[Annotated[str, Field(alias="userid")]]
    session_key: Required[str]


class TransferSessionResponse(StatusResponse):
    """获取下级/下游企业小程序session的返回字段。"""

    user_id: Optional[str] = Field(
        None, alias="userid", description="下级/下游企业用户的ID"
    )
    session_key: Optional[str] = Field(None, description="属于下级/下游企业的会话密钥")


Jscode2sessionResponse = JsCodeToSessionResponse
