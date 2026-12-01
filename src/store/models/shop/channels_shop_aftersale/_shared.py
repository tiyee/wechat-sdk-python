from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseResponse


class GetAfterSaleOrderAfterSaleOrderVirtualTelNumInfo(BaseResponse):
    virtual_tel_number: Optional[str] = Field(None, description="虚拟号码")
    virtual_tel_expire_time: Optional[int] = Field(None, description="虚拟号码过期时间")


class GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesPicture(BaseResponse):
    ticket_url: Optional[str] = Field(None, description="图片临时访问 URL")


class GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesVideo(BaseResponse):
    ticket_url: Optional[str] = Field(None, description="视频临时访问 URL")
