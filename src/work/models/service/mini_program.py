from pydantic import Field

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
    open_user_id: JSONValue = Field(None, alias="open_userid", description="全局唯一")


Jscode2sessionResponse = JsCodeToSessionResponse
