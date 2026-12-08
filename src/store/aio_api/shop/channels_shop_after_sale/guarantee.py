# Generated from src/store/api/shop/channels_shop_after_sale/guarantee.py by tools/generate_aio_api.py.
from typing import Any, List, Optional

from .....core.request import JSON, renamed_keywords, validate_request
from .....core.responses import response_parser
from ....models.shop.channels_shop_after_sale.guarantee import (
    GetGuaranteeOrderRequest,
    GetGuaranteeOrderResponse,
    MerchantAcceptGuaranteeRequest,
    MerchantModifyGuaranteeRequest,
    MerchantProofGuaranteeRequest,
    MerchantRefuseGuaranteeRequest,
    SearchGuaranteeOrderRequest,
    SearchGuaranteeOrderResponse,
    StatusResponse,
)
from ..._api import StoreAPI


class GuaranteeAPI(StoreAPI):
    @validate_request
    async def get_guarantee_order(
        self, *, guarantee_order_id: int
    ) -> GetGuaranteeOrderResponse:
        """接口英文名：getguaranteeorder

        该接口用于获取保障单详情。

        :param guarantee_order_id: 保障单号。
        :type guarantee_order_id: int
        :returns: GetGuaranteeOrderResponse 对象中的 guarantee_order 表示保障单详情。
        :rtype: GetGuaranteeOrderResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/guarantee/api_getguaranteeorder.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/aftersale/getguaranteeorder",
            json=GetGuaranteeOrderRequest(
                guarantee_order_id=guarantee_order_id
            ).to_payload(),
            result_processor=response_parser(GetGuaranteeOrderResponse),
        )

    @validate_request
    async def merchant_accept_guarantee(
        self, *, guarantee_order_id: int
    ) -> StatusResponse:
        """接口英文名：merchantacceptguarantee

        该接口用于商家同意保障单申请。

        :param guarantee_order_id: 保障单号。
        :type guarantee_order_id: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/guarantee/api_merchantacceptguarantee.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/aftersale/merchantacceptguarantee",
            json=MerchantAcceptGuaranteeRequest(
                guarantee_order_id=guarantee_order_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def merchant_modify_guarantee(
        self,
        *,
        guarantee_order_id: int,
        bad_level: int,
        merchant_remark: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：merchantmodifyguarantee

        该接口用于商家协商保障单。

        :param guarantee_order_id: 保障单号。
        :type guarantee_order_id: int
        :param bad_level: 商家修改坏损比例，可填10/30/50/80/100。
        :type bad_level: int
        :param merchant_remark: 商家备注。
        :type merchant_remark: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/guarantee/api_merchantmodifyguarantee.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/aftersale/merchantmodifyguarantee",
            json=MerchantModifyGuaranteeRequest(
                guarantee_order_id=guarantee_order_id,
                bad_level=bad_level,
                merchant_remark=merchant_remark,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def merchant_proof_guarantee(
        self,
        *,
        guarantee_order_id: int,
        content: str,
        pic_list: Optional[List[Any]] = None,
        media_files: Optional[List[JSON]] = None,
    ) -> StatusResponse:
        """接口英文名：merchantproofguarantee

        该接口用于商家举证保障单。

        :param guarantee_order_id: 保障单号。
        :type guarantee_order_id: int
        :param content: 商家举证文字内容。
        :type content: str
        :param pic_list: 举证 media_id 列表（旧字段，推荐使用 INLINECODE_2）。
        :type pic_list: Optional[List[Any]]
        :param media_files: 举证材料列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_4 不再生效。
            每个元素使用以下字段。

            - type（数值，媒体类型）
            - picture（对象，图片信息，type 为 1 时必填）
            - video（对象，视频信息，type 为 2 时必填）
            - video_play_length（数值）

        :type media_files: Optional[List[JSON]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/guarantee/api_merchantproofguarantee.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/aftersale/merchantproofguarantee",
            json=MerchantProofGuaranteeRequest(
                guarantee_order_id=guarantee_order_id,
                content=content,
                pic_list=pic_list,
                media_files=media_files,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def merchant_refuse_guarantee(
        self,
        *,
        guarantee_order_id: int,
        reason: str,
        pic_list: Optional[List[Any]] = None,
        media_files: Optional[List[JSON]] = None,
    ) -> StatusResponse:
        """接口英文名：merchantrefuseguarantee

        该接口用于商家拒绝保障单申请。

        :param guarantee_order_id: 保障单号。
        :type guarantee_order_id: int
        :param reason: 商家拒绝原因。
        :type reason: str
        :param pic_list: 拒绝凭证 media_id 列表（旧字段，推荐使用 INLINECODE_2）。
        :type pic_list: Optional[List[Any]]
        :param media_files: 拒绝凭证列表，支持图片和视频，每项通过 C2C 链接提交，填写后 INLINECODE_4 不再生效。
            每个元素使用以下字段。

            - type（数值，媒体类型）
            - picture（对象，图片信息，type 为 1 时必填）
            - video（对象，视频信息，type 为 2 时必填）
            - video_play_length（数值）

        :type media_files: Optional[List[JSON]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/guarantee/api_merchantrefuseguarantee.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/aftersale/merchantrefuseguarantee",
            json=MerchantRefuseGuaranteeRequest(
                guarantee_order_id=guarantee_order_id,
                reason=reason,
                pic_list=pic_list,
                media_files=media_files,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(type="guarantee_type")
    @validate_request
    async def search_guarantee_order(
        self,
        *,
        limit: int,
        guarantee_order_id_list: Optional[List[int]] = None,
        order_id_list: Optional[List[int]] = None,
        guarantee_type: Optional[int] = None,
        begin_time: Optional[int] = None,
        end_time: Optional[int] = None,
        status_list: Optional[str] = None,
        offset: Optional[int] = 0,
    ) -> SearchGuaranteeOrderResponse:
        """接口英文名：searchguaranteeorder

        该接口用于商家获取保障单列表。

        :param limit: 需要的保障单列表条数。
        :type limit: int
        :param guarantee_order_id_list: 保障单号。
        :type guarantee_order_id_list: Optional[List[int]]
        :param order_id_list: 订单号。
        :type order_id_list: Optional[List[int]]
        :param guarantee_type: 想要获取的保障单类型；0-全部类型，1-假一赔三，2-坏损包退。
        :type guarantee_type: Optional[int]
        :param begin_time: 保障单申请的开始时间戳。
        :type begin_time: Optional[int]
        :param end_time: 保障单申请的结束时间戳。
        :type end_time: Optional[int]
        :param status_list: 保障单当前状态筛选。
        :type status_list: Optional[str]
        :param offset: 列表起始下标，默认从0开始。
        :type offset: Optional[int]
        :returns: SearchGuaranteeOrderResponse 对象，包含 guarantee_order_list、total_num。
        :rtype: SearchGuaranteeOrderResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/guarantee/api_searchguaranteeorder.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/aftersale/searchguaranteeorder",
            json=SearchGuaranteeOrderRequest(
                guarantee_order_id_list=guarantee_order_id_list,
                order_id_list=order_id_list,
                type=guarantee_type,
                begin_time=begin_time,
                end_time=end_time,
                status_list=status_list,
                offset=offset,
                limit=limit,
            ).to_payload(),
            result_processor=response_parser(SearchGuaranteeOrderResponse),
        )
