"""小程序人脸核验的数据模型."""

from typing import Optional

from pydantic import Field

from ...core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from ...core.models import StatusResponse as StatusResponse


class CertInfoFields(RequestFields, total=False):
    """用户身份信息.

    Attributes:
        cert_type: 证件类型。
        cert_name: 证件姓名。
        cert_no: 证件号码。
    """

    cert_type: Optional[str]
    cert_name: Optional[str]
    cert_no: Optional[str]


class GetVerifyIdResponse(BaseResponse):
    """获取用户人脸核身会话唯一标识的响应数据.

    Attributes:
        verify_id: 微信侧生成的人脸核身会话唯一标识，用于后续接口调用。
        expires_in: verify_id 有效期，过期后无法发起核身，默认值3600，单位：秒。
    """

    verify_id: Optional[str] = Field(
        None,
        max_length=256,
        description="微信侧生成的人脸核身会话唯一标识，用于后续接口调用",
    )
    expires_in: Optional[int] = Field(
        None, description="verify_id 有效期，过期后无法发起核身，默认值3600，单位：秒"
    )


class QueryVerifyInfoResponse(BaseResponse):
    """查询用户人脸核身真实验证结果的响应数据.

    Attributes:
        verify_ret: 人脸核身验证结果。
    """

    verify_ret: Optional[JSONNumber] = Field(None, description="人脸核身验证结果")


class GetVerifyIdRequest(BaseRequest):
    """获取用户人脸核身会话唯一标识的请求参数.

    Attributes:
        out_seq_no: 业务方系统内部流水号，要求5-32个字符内，只能包含数字、大小写字母和_-字符，且在同一个appid下唯一。
        cert_info: 用户身份信息。
        open_id: 用户身份标识。协议字段为 openid。
    """

    out_seq_no: str = Field(
        min_length=5,
        max_length=32,
        description="业务方系统内部流水号，要求5-32个字符内，只能包含数字、大小写字母和_-字符，且在同一个appid下唯一。",
    )
    cert_info: RequestObject[CertInfoFields] = Field(description="用户身份信息。")
    open_id: str = Field(alias="openid", description="用户身份标识。")


class QueryVerifyInfoRequest(BaseRequest):
    """查询用户人脸核身真实验证结果的请求参数.

    Attributes:
        verify_id: getVerifyId 接口返回的人脸核身会话唯一标识。
        out_seq_no: 业务方系统外部流水号，必须和 getVerifyId 接口传入的一致。
        cert_hash: 根据 getVerifyId 中传入的证件信息生成的信息摘要，计算方式见注意事项。
        open_id: 用户身份标识，必须和 getVerifyId 接口传入的一致。协议字段为 openid。
    """

    verify_id: str = Field(description="getVerifyId 接口返回的人脸核身会话唯一标识。")
    out_seq_no: str = Field(
        description="业务方系统外部流水号，必须和 getVerifyId 接口传入的一致。"
    )
    cert_hash: str = Field(
        description="根据 getVerifyId 中传入的证件信息生成的信息摘要，计算方式见注意事项。"
    )
    open_id: str = Field(
        alias="openid", description="用户身份标识，必须和 getVerifyId 接口传入的一致。"
    )
