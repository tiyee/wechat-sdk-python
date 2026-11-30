from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseResponse, JSONNumber


class ImgAiCropImgSize(BaseResponse):
    w: Optional[JSONNumber] = Field(None, description="宽度")
    h: Optional[JSONNumber] = Field(None, description="高度")


class ImgQrCodeCodeResultsPosLeftTop(BaseResponse):
    x: Optional[JSONNumber] = Field(None, description="x坐标")
    y: Optional[JSONNumber] = Field(None, description="y坐标")


class ImgQrCodeCodeResultsPosRightTop(BaseResponse):
    x: Optional[JSONNumber] = Field(None, description="x坐标")
    y: Optional[JSONNumber] = Field(None, description="y坐标")


class ImgQrCodeCodeResultsPosRightBottom(BaseResponse):
    x: Optional[JSONNumber] = Field(None, description="x坐标")
    y: Optional[JSONNumber] = Field(None, description="y坐标")


class ImgQrCodeCodeResultsPosLeftBottom(BaseResponse):
    x: Optional[JSONNumber] = Field(None, description="x坐标")
    y: Optional[JSONNumber] = Field(None, description="y坐标")


class ImgQrCodeCodeResultsPos(BaseResponse):
    left_top: Optional[ImgQrCodeCodeResultsPosLeftTop] = Field(
        None, description="左上角位置"
    )
    right_top: Optional[ImgQrCodeCodeResultsPosRightTop] = Field(
        None, description="右上角位置"
    )
    right_bottom: Optional[ImgQrCodeCodeResultsPosRightBottom] = Field(
        None, description="右下角位置"
    )
    left_bottom: Optional[ImgQrCodeCodeResultsPosLeftBottom] = Field(
        None, description="左下角位置"
    )
