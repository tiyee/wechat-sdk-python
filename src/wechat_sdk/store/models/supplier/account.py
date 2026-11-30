from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetSupplierBaseInfoBusinessMode(BaseResponse):
    is_dropshipping: Optional[bool] = Field(
        None, description="可用代发模式（个人主体/企业主体均可使用）"
    )
    is_supply: Optional[bool] = Field(
        None, description="可用供货模式（仅企业主体可用）"
    )


class GetSupplierBaseInfoResponse(BaseResponse):
    name: Optional[str] = Field(None, description="供货商名称")
    head_img: Optional[str] = Field(None, description="供货商头像")
    subject_type: Optional[int] = Field(None, description="供货商主体")
    business_mode: Optional[GetSupplierBaseInfoBusinessMode] = Field(
        None, description="供货商可用的经营模式"
    )
