from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse
from wechat_sdk.core.models.account import (
    SessionSignatureParams as SessionSignatureParams,
)


class GetUserEncryptKeyKeyInfoList(BaseResponse):
    encrypt_key: Optional[str] = Field(None, description="加密key")
    version: Optional[JSONNumber] = Field(None, description="key的版本号")
    expire_in: Optional[JSONNumber] = Field(None, description="剩余有效时间")
    iv: Optional[str] = Field(None, description="加密iv")
    create_time: Optional[int] = Field(None, description="创建key的时间戳")


class GetUserEncryptKeyResponse(BaseResponse):
    key_info_list: Optional[list[GetUserEncryptKeyKeyInfoList]] = Field(
        None, description="用户最近三次的加密key列表"
    )
