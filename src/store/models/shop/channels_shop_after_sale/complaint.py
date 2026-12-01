from typing import List, Optional

from pydantic import Field

from wechat_sdk.core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONObject,
    JSONValue,
)
from wechat_sdk.core.models import StatusResponse as StatusResponse
from wechat_sdk.store.models.shop.channels_shop_after_sale._shared import (
    GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesPicture,
    GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesVideo,
    GetAfterSaleOrderAfterSaleOrderVirtualTelNumInfo,
)


class GetComplaintOrderHistoryMediaInfos(BaseResponse):
    type: Optional[int] = Field(None, description="媒体类型。1：图片；2：视频")
    picture: Optional[GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesPicture] = Field(
        None, description="图片信息，type 为 1 时有值"
    )
    video: Optional[GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesVideo] = Field(
        None, description="视频信息，type 为 2 时有值"
    )
    video_play_length: Optional[int] = Field(None, description="视频播放时长")


class GetComplaintOrderHistory(BaseResponse):
    item_type: Optional[int] = Field(None, description="历史操作类型")
    time: Optional[int] = Field(None, description="操作时间")
    content: Optional[str] = Field(None, description="相关文本内容")
    media_id_list: Optional[list[JSONValue]] = Field(
        None, description="相关图片列表（旧字段，已废弃，请使用 INLINECODE_4）"
    )
    after_sale_type: Optional[int] = Field(
        None, description="售后类型。1：仅退款；2：退货退款"
    )
    after_sale_reason: Optional[JSONNumber] = Field(
        None, description="售后原因，获取全量售后原因"
    )
    media_infos: Optional[list[GetComplaintOrderHistoryMediaInfos]] = Field(
        None,
        description="相关多媒体信息列表，包含图片和视频（含 C2C 存储的多媒体），推荐使用",
    )


class GetComplaintOrderResponse(BaseResponse):
    after_sale_order_id: Optional[str] = Field(None, description="售后单号")
    order_id: Optional[str] = Field(None, description="订单号")
    history: Optional[list[GetComplaintOrderHistory]] = Field(
        None, description="纠纷历史"
    )
    status: Optional[int] = Field(None, description="纠纷单状态")
    virtual_tel_num_info: Optional[GetAfterSaleOrderAfterSaleOrderVirtualTelNumInfo] = (
        Field(None, description="虚拟号码")
    )


class AddComplaintMaterialRequest(BaseRequest):
    complaint_id: str = Field(description="纠纷单号。")
    content: str = Field(max_length=500, description="留言内容，最多 500 字。")
    media_id_list: Optional[List[JSONValue]] = Field(
        None,
        max_length=20,
        description="图片 media_id 列表（旧字段，推荐使用 INLINECODE_2），所有留言累计图片总数最多 20 张。",
    )
    media_files: Optional[List[JSONObject]] = Field(
        None,
        description="留言材料列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_4 不再生效。",
    )


class AddComplaintProofRequest(BaseRequest):
    complaint_id: str = Field(description="纠纷单号。")
    content: str = Field(max_length=500, description="举证文字内容，最多 500 字。")
    media_id_list: Optional[List[JSONValue]] = Field(
        None, description="举证图片 media_id 列表（旧字段，推荐使用 INLINECODE_2）。"
    )
    media_files: Optional[List[JSONObject]] = Field(
        None,
        description="举证材料列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_4 不再生效。",
    )


class GetComplaintOrderRequest(BaseRequest):
    complaint_id: str = Field(description="纠纷单号。")


class MmecApiSyncWorkOrderRequest(BaseRequest):
    complaint_id: str = Field(description="纠纷单号。")
    work_order_info: JSONObject = Field(description="工单信息。")
