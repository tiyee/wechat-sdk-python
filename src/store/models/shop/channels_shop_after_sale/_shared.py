"""微信小店售后公共字段的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import BaseResponse


class GetAfterSaleOrderAfterSaleOrderVirtualTelNumInfo(BaseResponse):
    """售后单关联的虚拟电话号码.

    Attributes:
        virtual_tel_number: 虚拟号码。
        virtual_tel_expire_time: 虚拟号码过期时间。
    """

    virtual_tel_number: Optional[str] = Field(None, description="虚拟号码")
    virtual_tel_expire_time: Optional[int] = Field(None, description="虚拟号码过期时间")


class GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesPicture(BaseResponse):
    """售后材料中的图片.

    Attributes:
        ticket_url: 图片临时访问 URL。
    """

    ticket_url: Optional[str] = Field(None, description="图片临时访问 URL")


class GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesVideo(BaseResponse):
    """售后材料中的视频.

    Attributes:
        ticket_url: 视频临时访问 URL。
    """

    ticket_url: Optional[str] = Field(None, description="视频临时访问 URL")
