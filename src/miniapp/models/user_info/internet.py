"""小程序用户信息网络的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseResponse, JSONNumber
from ....core.models import StatusResponse as StatusResponse
from ....core.models.account import (
    SessionSignatureParams as SessionSignatureParams,
)


class GetUserEncryptKeyKeyInfoList(BaseResponse):
    """用户最近三次的加密key条目.

    Attributes:
        encrypt_key: 加密key。
        version: key的版本号。
        expire_in: 剩余有效时间。
        iv: 加密iv。
        create_time: 创建key的时间戳。
    """

    encrypt_key: Optional[str] = Field(None, description="加密key")
    version: Optional[JSONNumber] = Field(None, description="key的版本号")
    expire_in: Optional[JSONNumber] = Field(None, description="剩余有效时间")
    iv: Optional[str] = Field(None, description="加密iv")
    create_time: Optional[int] = Field(None, description="创建key的时间戳")


class GetUserEncryptKeyResponse(BaseResponse):
    """获取用户encryptKey的响应数据.

    Attributes:
        key_info_list: 用户最近三次的加密key列表。
    """

    key_info_list: Optional[list[GetUserEncryptKeyKeyInfoList]] = Field(
        None, description="用户最近三次的加密key列表"
    )
