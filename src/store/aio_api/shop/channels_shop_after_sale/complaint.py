# Generated from src/store/api/shop/channels_shop_after_sale/complaint.py by tools/generate_aio_api.py.
from typing import Any, List, Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.store.aio_api._api import StoreAPI
from wechat_sdk.store.models.shop.channels_shop_after_sale.complaint import (
    AddComplaintMaterialRequest,
    AddComplaintProofRequest,
    GetComplaintOrderRequest,
    GetComplaintOrderResponse,
    MmecApiSyncWorkOrderRequest,
    StatusResponse,
)


class ComplaintAPI(StoreAPI):
    @validate_request
    async def add_complaint_material(
        self,
        *,
        complaint_id: str,
        content: str,
        media_id_list: Optional[List[Any]] = None,
        media_files: Optional[List[JSON]] = None,
    ) -> StatusResponse:
        """接口英文名：addcomplaintmaterial

        该接口用于商家补充纠纷单留言。

        :param complaint_id: 纠纷单号。
        :type complaint_id: str
        :param content: 留言内容，最多 500 字。
        :type content: str
        :param media_id_list: 图片 media_id 列表（旧字段，推荐使用 INLINECODE_2），所有留言累计图片总数最多 20 张。
        :type media_id_list: Optional[List[Any]]
        :param media_files: 留言材料列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_4 不再生效。
            每个元素使用以下字段。

            - type（数值，媒体类型）
            - picture（对象，图片信息，type 为 1 时必填）
            - video（对象，视频信息，type 为 2 时必填）
            - video_play_length（数值）

        :type media_files: Optional[List[JSON]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/complaint/api_addcomplaintmaterial.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/aftersale/addcomplaintmaterial",
            json=AddComplaintMaterialRequest(
                complaint_id=complaint_id,
                content=content,
                media_id_list=media_id_list,
                media_files=media_files,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def add_complaint_proof(
        self,
        *,
        complaint_id: str,
        content: str,
        media_id_list: Optional[List[Any]] = None,
        media_files: Optional[List[JSON]] = None,
    ) -> StatusResponse:
        """接口英文名：addcomplaintproof

        该接口用于为纠纷单提交商家举证材料。

        :param complaint_id: 纠纷单号。
        :type complaint_id: str
        :param content: 举证文字内容，最多 500 字。
        :type content: str
        :param media_id_list: 举证图片 media_id 列表（旧字段，推荐使用 INLINECODE_2）。
        :type media_id_list: Optional[List[Any]]
        :param media_files: 举证材料列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_4 不再生效。
            每个元素使用以下字段。

            - type（数值，媒体类型）
            - picture（对象，图片信息，type 为 1 时必填）
            - video（对象，视频信息，type 为 2 时必填）
            - video_play_length（数值）

        :type media_files: Optional[List[JSON]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/complaint/api_addcomplaintproof.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/aftersale/addcomplaintproof",
            json=AddComplaintProofRequest(
                complaint_id=complaint_id,
                content=content,
                media_id_list=media_id_list,
                media_files=media_files,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_complaint_order(
        self, *, complaint_id: str
    ) -> GetComplaintOrderResponse:
        """接口英文名：getcomplaintorder

        该接口用于获取纠纷单。

        :param complaint_id: 纠纷单号。
        :type complaint_id: str
        :returns: GetComplaintOrderResponse 对象，包含 after_sale_order_id、order_id、history、status 等字段。
        :rtype: GetComplaintOrderResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/complaint/api_getcomplaintorder.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/aftersale/getcomplaintorder",
            json=GetComplaintOrderRequest(complaint_id=complaint_id).to_payload(),
            result_processor=response_parser(GetComplaintOrderResponse),
        )

    @validate_request
    async def mmec_api_sync_work_order(
        self, *, complaint_id: str, work_order_info: JSON
    ) -> StatusResponse:
        """接口英文名：mmecapi_syncworkorder

        该接口用于同步工单。

        :param complaint_id: 纠纷单号。
        :type complaint_id: str
        :param work_order_info: 工单信息。

            - version（数值，递增版本号（每次全量同步递增））
            - items（对象列表，工单列表（全量替换））
            - work_order_id（str，工单ID）

        :type work_order_info: JSON
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/complaint/api_mmecapi_syncworkorder.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/aftersale/syncworkorder",
            json=MmecApiSyncWorkOrderRequest(
                complaint_id=complaint_id, work_order_info=work_order_info
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
