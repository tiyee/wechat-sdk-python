from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse
from wechat_sdk.core.models.account import ImageUrlParams as ImageUrlParams
from wechat_sdk.miniapp.models.img_ocr._shared import (
    ImgAiCropImgSize,
    ImgQrCodeCodeResultsPos,
)


class ImgAiCropResults(BaseResponse):
    crop_left: Optional[JSONNumber] = Field(None, description="左上角x")
    crop_top: Optional[JSONNumber] = Field(None, description="左上角y")
    crop_right: Optional[JSONNumber] = Field(None, description="右下角x")
    crop_bottom: Optional[JSONNumber] = Field(None, description="右下角y")


class ImgAiCropResponse(BaseResponse):
    results: Optional[list[ImgAiCropResults]] = Field(None, description="智能裁剪结果")
    img_size: Optional[ImgAiCropImgSize] = Field(None, description="图片大小")


class ImgQrCodeCodeResults(BaseResponse):
    type_name: Optional[str] = Field(None, description="码的类型")
    data: Optional[str] = Field(None, description="码的信息")
    pos: Optional[ImgQrCodeCodeResultsPos] = Field(None, description="码的坐标")


class ImgQrCodeResponse(BaseResponse):
    code_results: Optional[list[ImgQrCodeCodeResults]] = Field(
        None, description="处理结果"
    )
    img_size: Optional[ImgAiCropImgSize] = Field(None, description="图片大小")


class ImgSuperResolutionResponse(BaseResponse):
    media_id: Optional[str] = Field(None, description="media id")
