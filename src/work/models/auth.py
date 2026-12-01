from typing import Optional

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONValue, StatusResponse


class GetTfaInfoBody(TypedDict, total=False):
    """获取用户二次验证信息的 JSON 业务字段。"""

    code: Required[JSONValue]


class GetTfaInfoResponse(StatusResponse):
    """获取用户二次验证信息的返回字段。"""

    user_id: JSONValue = Field(None, alias="userid", description="成员UserID")
    tfa_code: JSONValue = Field(
        None,
        description="二次验证授权码，开发者可以调用通过二次验证接口，解锁企业微信终端",
    )


class GetUserDetailBody(TypedDict, total=False):
    """获取访问用户敏感信息的 JSON 业务字段。"""

    user_ticket: Required[JSONValue]


class GetUserDetailResponse(StatusResponse):
    """获取访问用户敏感信息的返回字段。"""

    user_id: JSONValue = Field(None, alias="userid", description="成员UserID")
    gender: JSONValue = Field(None, description="性别")
    avatar: JSONValue = Field(None, description="头像url")
    qr_code: JSONValue = Field(
        None,
        description="员工个人二维码（扫描可添加为外部联系人），仅在用户同意snsapi_privateinfo授权时返回",
    )
    mobile: JSONValue = Field(
        None,
        description="手机，仅在用户同意snsapi_privateinfo授权时返回，第三方应用不可获取",
    )
    email: JSONValue = Field(
        None,
        description="邮箱，仅在用户同意snsapi_privateinfo授权时返回，第三方应用不可获取",
    )
    biz_mail: JSONValue = Field(
        None,
        description="企业邮箱，仅在用户同意snsapi_privateinfo授权时返回，第三方应用不可获取",
    )
    address: JSONValue = Field(
        None, description="仅在用户同意snsapi_privateinfo授权时返回，第三方应用不可获取"
    )


class GetUserInfoResponse(StatusResponse):
    """获取访问用户身份的返回字段。"""

    user_id: JSONValue = Field(None, alias="userid", description="成员UserID")
    user_ticket: JSONValue = Field(
        None, description="成员票据，最大为512字节，有效期为1800s"
    )
    user_doc_ticket: JSONValue = Field(
        None, description="文档检索票据，可在数据专区用于召回文档片段，有效期30天"
    )
    open_id: Optional[str] = Field(
        None, alias="openid", description="非企业成员在本企业的标识"
    )
    external_user_id: Optional[str] = Field(
        None, alias="external_userid", description="外部联系人 ID"
    )


GetuserdetailBody = GetUserDetailBody
GetuserdetailResponse = GetUserDetailResponse
GetuserinfoResponse = GetUserInfoResponse
