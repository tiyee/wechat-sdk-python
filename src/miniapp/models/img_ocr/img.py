"""小程序图像识别图片处理的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseResponse, JSONNumber
from ....core.models import StatusResponse as StatusResponse
from ....core.models.account import ImageUrlParams as ImageUrlParams
from ._shared import (
    ImgAiCropImgSize,
    ImgQrCodeCodeResultsPos,
)


class ImgAiCropResults(BaseResponse):
    """智能裁剪结果条目.

    Attributes:
        crop_left: 左上角x。
        crop_top: 左上角y。
        crop_right: 右下角x。
        crop_bottom: 右下角y。
    """

    crop_left: Optional[JSONNumber] = Field(None, description="左上角x")
    crop_top: Optional[JSONNumber] = Field(None, description="左上角y")
    crop_right: Optional[JSONNumber] = Field(None, description="右下角x")
    crop_bottom: Optional[JSONNumber] = Field(None, description="右下角y")


class ImgAiCropResponse(BaseResponse):
    """图片智能裁剪的响应数据.

    Attributes:
        results: 智能裁剪结果。
        img_size: 图片大小。
    """

    results: Optional[list[ImgAiCropResults]] = Field(None, description="智能裁剪结果")
    img_size: Optional[ImgAiCropImgSize] = Field(None, description="图片大小")


class ImgQrCodeCodeResults(BaseResponse):
    """处理结果条目.

    Attributes:
        type_name: 码的类型。
        data: 码的信息。
        pos: 码的坐标。
    """

    type_name: Optional[str] = Field(None, description="码的类型")
    data: Optional[str] = Field(None, description="码的信息")
    pos: Optional[ImgQrCodeCodeResultsPos] = Field(None, description="码的坐标")


class ImgQrCodeResponse(BaseResponse):
    """二维码/条码识别的响应数据.

    Attributes:
        code_results: 处理结果。
        img_size: 图片大小。
    """

    code_results: Optional[list[ImgQrCodeCodeResults]] = Field(
        None, description="处理结果"
    )
    img_size: Optional[ImgAiCropImgSize] = Field(None, description="图片大小")


class ImgSuperResolutionResponse(BaseResponse):
    """提高图片分辨率的响应数据.

    Attributes:
        media_id: 素材 ID。
    """

    media_id: Optional[str] = Field(None, description="media id")
