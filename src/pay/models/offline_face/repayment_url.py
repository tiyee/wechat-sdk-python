"""微信支付线下刷脸还款链接的数据模型."""

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse


class CreateUrlResponse(BaseResponse):
    """获取校园刷脸还款链接的响应数据.

    Attributes:
        repayment_url: 还款链接。
        expire_at: 链接过期时间。
    """

    repayment_url: str = Field(description="还款链接")
    expire_at: str = Field(description="链接过期时间")


class CreateUrlRequest(BaseRequest):
    """获取校园刷脸还款链接的请求参数.

    Attributes:
        out_user_id: 商户用户ID。
        organization_id: 机构ID。
    """

    out_user_id: str = Field(description="商户用户ID。")
    organization_id: str = Field(description="机构ID。")
