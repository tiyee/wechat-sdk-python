"""小程序图像识别公共字段的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseResponse, JSONNumber


class ImgAiCropImgSize(BaseResponse):
    """图片智能裁剪的尺寸.

    Attributes:
        w: 宽度。
        h: 高度。
    """

    w: Optional[JSONNumber] = Field(None, description="宽度")
    h: Optional[JSONNumber] = Field(None, description="高度")


class ImgQrCodeCodeResultsPosLeftTop(BaseResponse):
    """左上角位置的字段.

    Attributes:
        x: x坐标。
        y: y坐标。
    """

    x: Optional[JSONNumber] = Field(None, description="x坐标")
    y: Optional[JSONNumber] = Field(None, description="y坐标")


class ImgQrCodeCodeResultsPosRightTop(BaseResponse):
    """右上角位置的字段.

    Attributes:
        x: x坐标。
        y: y坐标。
    """

    x: Optional[JSONNumber] = Field(None, description="x坐标")
    y: Optional[JSONNumber] = Field(None, description="y坐标")


class ImgQrCodeCodeResultsPosRightBottom(BaseResponse):
    """右下角位置的字段.

    Attributes:
        x: x坐标。
        y: y坐标。
    """

    x: Optional[JSONNumber] = Field(None, description="x坐标")
    y: Optional[JSONNumber] = Field(None, description="y坐标")


class ImgQrCodeCodeResultsPosLeftBottom(BaseResponse):
    """左下角位置的字段.

    Attributes:
        x: x坐标。
        y: y坐标。
    """

    x: Optional[JSONNumber] = Field(None, description="x坐标")
    y: Optional[JSONNumber] = Field(None, description="y坐标")


class ImgQrCodeCodeResultsPos(BaseResponse):
    """二维码识别结果的位置.

    Attributes:
        left_top: 左上角位置。
        right_top: 右上角位置。
        right_bottom: 右下角位置。
        left_bottom: 左下角位置。
    """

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
