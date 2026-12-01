from typing import List, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONObject
from wechat_sdk.core.models import StatusResponse as StatusResponse


class QueryPublishGoodsPublishItem(BaseResponse):
    id: Optional[str] = Field(None, description="道具id")
    publish_status: Optional[int] = Field(
        None, description="0-上传中 1-id已经存在 2-发布成功 3-发布失败"
    )
    err_msg: Optional[str] = Field(None, alias="errmsg", description="发布失败的原因")


class QueryPublishGoodsResponse(BaseResponse):
    publish_item: Optional[list[QueryPublishGoodsPublishItem]] = Field(
        None, description="发布的道具列表"
    )
    status: Optional[int] = Field(None, description="发布状态")


class QueryUploadGoodsUploadItem(BaseResponse):
    id: Optional[str] = Field(None, description="道具id")
    name: Optional[str] = Field(None, description="道具名称")
    price: Optional[int] = Field(None, description="道具单价，单位分")
    remark: Optional[str] = Field(None, description="道具备注")
    item_url: Optional[str] = Field(None, description="道具图片的url地址（微信转存后）")
    upload_status: Optional[int] = Field(
        None, description="0-上传中 1-id已经存在 2-上传成功 3-上传失败"
    )
    err_msg: Optional[str] = Field(None, alias="errmsg", description="上传失败的原因")


class QueryUploadGoodsResponse(BaseResponse):
    upload_item: Optional[list[QueryUploadGoodsUploadItem]] = Field(
        None, description="上传的道具列表"
    )
    status: Optional[int] = Field(
        None,
        description="0-无任务在运行 1-任务运行中 2-上传失败或部分失败（上传任务已经完成） 3-上传成功",
    )


class QueryPublishGoodsRequest(BaseRequest):
    env: int = Field(description="0-正式环境 1-沙箱环境。")


class QueryUploadGoodsRequest(BaseRequest):
    env: int = Field(description="0-正式环境 1-沙箱环境。")


class StartPublishGoodsRequest(BaseRequest):
    publish_item: List[JSONObject] = Field(description="发布的商品列表。")
    env: int = Field(description="0-正式环境 1-沙箱环境。")


class StartUploadGoodsRequest(BaseRequest):
    upload_item: List[JSONObject] = Field(description="上传的商品列表。")
    env: int = Field(description="0-正式环境 1-沙箱环境。")
