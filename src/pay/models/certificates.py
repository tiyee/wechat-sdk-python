from typing import Optional

from pydantic import AwareDatetime, Field

from wechat_sdk.core.models import BaseResponse


class GetCertificatesDataEncryptCertificate(BaseResponse):
    algorithm: str = Field(max_length=32, description="加密证书的算法")
    nonce: str = Field(max_length=16, description="加密证书的随机串")
    associated_data: Optional[str] = Field(
        None, max_length=16, description="加密证书的附加数据"
    )
    ciphertext: str = Field(max_length=1048576, description="加密后的证书内容")


class GetCertificatesData(BaseResponse):
    serial_no: str = Field(min_length=1, description="微信支付平台证书的序列号")
    effective_time: Optional[AwareDatetime] = Field(None, description="证书启用时间")
    expire_time: Optional[AwareDatetime] = Field(None, description="证书弃用时间")
    encrypt_certificate: GetCertificatesDataEncryptCertificate = Field(
        description="证书信息"
    )


class GetCertificatesResponse(BaseResponse):
    data: list[GetCertificatesData] = Field(description="验签时使用的平台证书序列号")
