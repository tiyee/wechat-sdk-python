from typing import Optional, Union

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
)
from ....core.models import StatusResponse as StatusResponse


class CityServiceGetMedRealNameResponse(BaseResponse):
    cipher_real_name: Optional[str] = Field(
        None, description="加密后的实名信息，base64后的加密信息"
    )
    cipher_algorithm: Optional[str] = Field(
        None, description="加密算法，默认：AES_256_ECB_PKCS7Padding"
    )
    key_version: Optional[JSONNumber] = Field(
        None,
        description="实名信息加密key版本号，初始版本号为0，用于识别后续密钥更换升级",
    )
    app_id: Optional[str] = Field(None, description="业务方appid")
    open_id: Optional[str] = Field(None, description="微信用户openid")
    open_id_id: Optional[str] = Field(
        None, alias="openid_id", description="用户在当前应用的标识"
    )


class CityServiceGetMsgRelationResponse(BaseResponse):
    is_subscribed: Optional[Union[bool, int]] = Field(None, description="是否订阅")
    err_code: Optional[int] = Field(None, description="业务错误码")
    err_msg: Optional[str] = Field(None, description="业务错误说明")


class IntpElderMedGetHospNoticeListNoticeList(BaseResponse):
    notice_id: Optional[int] = Field(None, description="公告ID")
    content: Optional[str] = Field(None, description="公告内容")
    status: Optional[str] = Field(None, description="公告状态")
    preview_open_id: Optional[list[str]] = Field(
        None, alias="preview_openid", description="预览用户的 OpenID"
    )


class IntpElderMedGetHospNoticeListResponse(BaseResponse):
    notice_list: Optional[list[IntpElderMedGetHospNoticeListNoticeList]] = Field(
        None, description="公告列表"
    )
    preview_open_id: Optional[list[JSONValue]] = Field(
        None, alias="preview_openid", description="可以预览草稿的用户 openid"
    )


class IntpElderMedPublicHopsNoticeResponse(BaseResponse):
    notice_id: Optional[int] = Field(None, description="公告ID")


class PreviewHopsNoticeResponse(BaseResponse):
    notice_id: Optional[int] = Field(None, description="草稿ID")


class SetHopsNoticeResponse(BaseResponse):
    notice_id: Optional[int] = Field(None, description="草稿ID")


class CityServiceGetMedRealNameRequest(BaseRequest):
    app_id: str = Field(description="业务方appid。")
    open_id: str = Field(description="微信用户openid。")
    wx_med_auth_code: str = Field(
        alias="wxmed_authcode",
        description="实名信息code，对应url中的wxmed_authcode，有效期10分钟。",
    )


class CityServiceGetMsgRelationRequest(BaseRequest):
    business_id: str = Field(description="业务id，长辈就医业务填130。")
    open_id: str = Field(description="微信用户openid。")


class IntpElderMedGetHospNoticeListRequest(BaseRequest):
    app_id: str = Field(description="业务方公众号的appid。")
    notice_type: int = Field(description="公告类型。")


class IntpElderMedPublicHopsNoticeRequest(BaseRequest):
    app_id: str = Field(description="业务方公众号的appid。")
    notice_type: int = Field(description="公告类型。")
    notice_id: int = Field(description="公告ID。")


class PreviewHopsNoticeRequest(BaseRequest):
    app_id: str = Field(description="业务方公众号的appid。")
    notice_type: int = Field(description="公告类型。")
    notice_id: str = Field(description="公告ID。")
    preview_username: str = Field(description="可以预览公告的微信号。")
    operation: int = Field(description="操作类型。")


class SetHopsNoticeRequest(BaseRequest):
    app_id: str = Field(description="业务方公众号的appid。")
    notice_type: int = Field(description="公告类型。")
    notice_content: str = Field(
        max_length=3000,
        description="公告内容，长度限制3000个字符，支持富文本，图片用标签的方式嵌入富文本内，具体可看下文。",
    )
    notice_id: Optional[int] = Field(
        None,
        description="公告ID，不传notice_id则新增一条草稿，传notice_id不新增，会覆盖指定草稿的内容。",
    )
