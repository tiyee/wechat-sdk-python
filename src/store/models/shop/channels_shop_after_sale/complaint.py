"""微信小店售后投诉的数据模型."""

from typing import List, Optional

from pydantic import Field

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse
from ._shared import (
    GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesPicture,
    GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesVideo,
    GetAfterSaleOrderAfterSaleOrderVirtualTelNumInfo,
)


class PictureFields(RequestFields, total=False):
    """图片凭证.

    Attributes:
        c2c_url: C2C 链接。
    """

    c2c_url: Optional[str]


class VideoFields(RequestFields, total=False):
    """视频信息.

    Attributes:
        c2c_url: C2C 链接。
    """

    c2c_url: Optional[str]


class MediaFilesFields(RequestFields, total=False):
    """售后凭证中的媒体文件.

    Attributes:
        type: 类型。
        picture: 图片。
        video: 视频内容。
        video_play_length: 视频播放时长。
    """

    type: Optional[JSONNumber]
    picture: Optional[PictureFields]
    video: Optional[VideoFields]
    video_play_length: Optional[JSONNumber]


class MmecApiSyncWorkOrderWorkOrderInfoItemsMediaListPictureFields(
    RequestFields, total=False
):
    """同步工单时提交的图片凭证.

    Attributes:
        tmp_media_id: 临时素材 ID。
    """

    tmp_media_id: Optional[str]


class MediaListFields(RequestFields, total=False):
    """工单的媒体附件.

    Attributes:
        type: 类型。
        picture: 图片。
    """

    type: Optional[JSONNumber]
    picture: Optional[MmecApiSyncWorkOrderWorkOrderInfoItemsMediaListPictureFields]


class ItemsFields(RequestFields, total=False):
    """工单处理条目.

    Attributes:
        status: 状态。
        desc: 说明。
        update_time: 更新时间。
        result_type: 结果类型。
        refund_amount: 退款金额。
        media_list: 素材列表。
    """

    status: Optional[JSONNumber]
    desc: Optional[str]
    update_time: Optional[JSONNumber]
    result_type: Optional[JSONNumber]
    refund_amount: Optional[JSONNumber]
    media_list: Optional[list[MediaListFields]]


class WorkOrderInfoFields(RequestFields, total=False):
    """工单信息.

    Attributes:
        version: 版本。
        items: 条目列表。
        work_order_id: 工单 ID。
    """

    version: Optional[JSONNumber]
    items: Optional[list[ItemsFields]]
    work_order_id: Optional[str]


class GetComplaintOrderHistoryMediaInfos(BaseResponse):
    """投诉历史记录中的媒体文件.

    Attributes:
        type: 媒体类型。1：图片；2：视频。
        picture: 图片信息，type 为 1 时有值。
        video: 视频信息，type 为 2 时有值。
        video_play_length: 视频播放时长。
    """

    type: Optional[int] = Field(None, description="媒体类型。1：图片；2：视频")
    picture: Optional[GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesPicture] = Field(
        None, description="图片信息，type 为 1 时有值"
    )
    video: Optional[GetAfterSaleOrderAfterSaleOrderDetailsMediaFilesVideo] = Field(
        None, description="视频信息，type 为 2 时有值"
    )
    video_play_length: Optional[int] = Field(None, description="视频播放时长")


class GetComplaintOrderHistory(BaseResponse):
    """纠纷历史条目.

    Attributes:
        item_type: 历史操作类型。
        time: 操作时间。
        content: 相关文本内容。
        media_id_list: 相关图片列表（旧字段，已废弃，请使用 INLINECODE_4）。
        after_sale_type: 售后类型。1：仅退款；2：退货退款。
        after_sale_reason: 售后原因，获取全量售后原因。
        media_infos: 相关多媒体信息列表，包含图片和视频（含 C2C 存储的多媒体），推荐使用。
    """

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
    """获取纠纷单的响应数据.

    Attributes:
        after_sale_order_id: 售后单号。
        order_id: 订单号。
        history: 纠纷历史。
        status: 纠纷单状态。
        virtual_tel_num_info: 虚拟号码。
    """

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
    """商家补充纠纷单留言的请求参数.

    Attributes:
        complaint_id: 纠纷单号。
        content: 留言内容，最多 500 字。
        media_id_list: 图片 media_id 列表（旧字段，推荐使用 INLINECODE_2），所有留言累计图片总数最多 20 张。
        media_files: 留言材料列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_4 不再生效。
    """

    complaint_id: str = Field(description="纠纷单号。")
    content: str = Field(max_length=500, description="留言内容，最多 500 字。")
    media_id_list: Optional[List[JSONValue]] = Field(
        None,
        max_length=20,
        description="图片 media_id 列表（旧字段，推荐使用 INLINECODE_2），所有留言累计图片总数最多 20 张。",
    )
    media_files: Optional[List[RequestObject[MediaFilesFields]]] = Field(
        None,
        description="留言材料列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_4 不再生效。",
    )


class AddComplaintProofRequest(BaseRequest):
    """为纠纷单提交商家举证材料的请求参数.

    Attributes:
        complaint_id: 纠纷单号。
        content: 举证文字内容，最多 500 字。
        media_id_list: 举证图片 media_id 列表（旧字段，推荐使用 INLINECODE_2）。
        media_files: 举证材料列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_4 不再生效。
    """

    complaint_id: str = Field(description="纠纷单号。")
    content: str = Field(max_length=500, description="举证文字内容，最多 500 字。")
    media_id_list: Optional[List[JSONValue]] = Field(
        None, description="举证图片 media_id 列表（旧字段，推荐使用 INLINECODE_2）。"
    )
    media_files: Optional[List[RequestObject[MediaFilesFields]]] = Field(
        None,
        description="举证材料列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_4 不再生效。",
    )


class GetComplaintOrderRequest(BaseRequest):
    """获取纠纷单的请求参数.

    Attributes:
        complaint_id: 纠纷单号。
    """

    complaint_id: str = Field(description="纠纷单号。")


class MmecApiSyncWorkOrderRequest(BaseRequest):
    """同步工单的请求参数.

    Attributes:
        complaint_id: 纠纷单号。
        work_order_info: 工单信息。
    """

    complaint_id: str = Field(description="纠纷单号。")
    work_order_info: RequestObject[WorkOrderInfoFields] = Field(
        description="工单信息。"
    )
