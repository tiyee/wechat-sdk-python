"""微信小店供货商账号的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseResponse
from ....core.models import StatusResponse as StatusResponse


class GetSupplierBaseInfoBusinessMode(BaseResponse):
    """供货商可用的经营模式的字段.

    Attributes:
        is_dropshipping: 可用代发模式（个人主体/企业主体均可使用）。
        is_supply: 可用供货模式（仅企业主体可用）。
    """

    is_dropshipping: Optional[bool] = Field(
        None, description="可用代发模式（个人主体/企业主体均可使用）"
    )
    is_supply: Optional[bool] = Field(
        None, description="可用供货模式（仅企业主体可用）"
    )


class GetSupplierBaseInfoResponse(BaseResponse):
    """获取供货商基础信息的响应数据.

    Attributes:
        name: 供货商名称。
        head_img: 供货商头像。
        subject_type: 供货商主体。
        business_mode: 供货商可用的经营模式。
    """

    name: Optional[str] = Field(None, description="供货商名称")
    head_img: Optional[str] = Field(None, description="供货商头像")
    subject_type: Optional[int] = Field(None, description="供货商主体")
    business_mode: Optional[GetSupplierBaseInfoBusinessMode] = Field(
        None, description="供货商可用的经营模式"
    )
