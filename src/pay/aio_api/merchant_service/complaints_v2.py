# Generated from src/pay/api/merchant_service/complaints_v2.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import parse_query, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import JSON, PayResource, segment
from wechat_sdk.pay.models.merchant_service.complaints_v2 import (
    CompleteRequest,
    EmptyResponse,
    GetComplaintResponse,
    GetComplaintsParams,
    GetComplaintsResponse,
    GetNegotiationHistoryParams,
    GetNegotiationHistoryResponse,
    RespondImmediateServiceRequest,
    RespondImmediateServiceResponse,
    RespondRequest,
    UpdateRefundProgressRequest,
)


class ComplaintsV2API(PayResource):
    @renamed_keywords(complainted_mchid="complainted_mch_id")
    @validate_request
    async def get_complaints(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        begin_date: str,
        end_date: str,
        complainted_mch_id: Optional[str] = None,
    ) -> GetComplaintsResponse:
        """接口英文名：GET /v3/merchant-service/complaints-v2

        该接口用于查询投诉单列表。

        :param limit: 分页大小。
        :type limit: Optional[int]
        :param offset: 分页开始位置。
        :type offset: Optional[int]
        :param begin_date: 开始日期。
        :type begin_date: str
        :param end_date: 结束日期。
        :type end_date: str
        :param complainted_mch_id: 被诉商户号。
        :type complainted_mch_id: Optional[str]
        :returns: GetComplaintsResponse 对象，包含 data、limit、offset、total_count。
        :rtype: GetComplaintsResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012533431.md
        """
        return await self._arequest(
            "GET",
            "/v3/merchant-service/complaints-v2",
            params=parse_query(
                GetComplaintsParams,
                {
                    "limit": limit,
                    "offset": offset,
                    "begin_date": begin_date,
                    "end_date": end_date,
                    "complainted_mchid": complainted_mch_id,
                },
            ),
            result_processor=response_parser(GetComplaintsResponse),
        )

    @validate_request
    async def get_complaint(self, *, complaint_id: str) -> GetComplaintResponse:
        """接口英文名：GET /v3/merchant-service/complaints-v2/{complaint_id}

        该接口用于查询投诉单详情。

        :param complaint_id: 投诉单号。
        :type complaint_id: str
        :returns: GetComplaintResponse 对象，包含 complaint_id、complaint_time、complaint_detail、complaint_state 等字段。
        :rtype: GetComplaintResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012533436.md
        """
        return await self._arequest(
            "GET",
            f"/v3/merchant-service/complaints-v2/{segment(complaint_id)}",
            result_processor=response_parser(GetComplaintResponse),
        )

    @validate_request
    async def get_negotiation_history(
        self,
        *,
        complaint_id: str,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> GetNegotiationHistoryResponse:
        """接口英文名：GET /v3/merchant-service/complaints-v2/{complaint_id}/negotiation-historys

        该接口用于查询投诉单协商历史。

        :param complaint_id: 投诉单号。
        :type complaint_id: str
        :param limit: 分页大小。
        :type limit: Optional[int]
        :param offset: 分页开始位置。
        :type offset: Optional[int]
        :returns: GetNegotiationHistoryResponse 对象，包含 data、limit、offset、total_count。
        :rtype: GetNegotiationHistoryResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012533439.md
        """
        return await self._arequest(
            "GET",
            f"/v3/merchant-service/complaints-v2/{segment(complaint_id)}/negotiation-historys",
            params=parse_query(
                GetNegotiationHistoryParams, {"limit": limit, "offset": offset}
            ),
            result_processor=response_parser(GetNegotiationHistoryResponse),
        )

    @renamed_keywords(complainted_mchid="complainted_mch_id")
    @validate_request
    async def respond(
        self,
        *,
        complaint_id: str,
        complainted_mch_id: str,
        response_content: str,
        response_images: Optional[list] = None,
        jump_url: Optional[str] = None,
        jump_url_text: Optional[str] = None,
        mini_program_jump_info: Optional[JSON] = None,
    ) -> EmptyResponse:
        """接口英文名：POST /v3/merchant-service/complaints-v2/{complaint_id}/response

        该接口用于回复用户。

        :param complaint_id: 投诉单号。
        :type complaint_id: str
        :param complainted_mch_id: 被诉商户号。
        :type complainted_mch_id: str
        :param response_content: 回复内容。
        :type response_content: str
        :param response_images: 回复图片。
        :type response_images: Optional[list]
        :param jump_url: 跳转链接。
        :type jump_url: Optional[str]
        :param jump_url_text: 跳转链接文案。
        :type jump_url_text: Optional[str]
        :param mini_program_jump_info: 跳转小程序信息。

            - appid（str，跳转小程序APPID）
            - path（str，跳转小程序页面PATH）
            - text（str，跳转小程序页面名称）

        :type mini_program_jump_info: Optional[JSON]
        :returns: EmptyResponse 对象。微信支付成功响应没有包体。
        :rtype: EmptyResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012467254.md
        """
        return await self._arequest(
            "POST",
            f"/v3/merchant-service/complaints-v2/{segment(complaint_id)}/response",
            json=RespondRequest(
                complainted_mchid=complainted_mch_id,
                response_content=response_content,
                response_images=response_images,
                jump_url=jump_url,
                jump_url_text=jump_url_text,
                mini_program_jump_info=mini_program_jump_info,
            ).to_payload(),
            result_processor=response_parser(EmptyResponse),
        )

    @renamed_keywords(complainted_mchid="complainted_mch_id")
    @validate_request
    async def complete(
        self, *, complaint_id: str, complainted_mch_id: str
    ) -> EmptyResponse:
        """接口英文名：POST /v3/merchant-service/complaints-v2/{complaint_id}/complete

        该接口用于反馈处理完成。

        :param complaint_id: 投诉单号。
        :type complaint_id: str
        :param complainted_mch_id: 被诉商户号。
        :type complainted_mch_id: str
        :returns: EmptyResponse 对象。微信支付成功响应没有包体。
        :rtype: EmptyResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012467255.md
        """
        return await self._arequest(
            "POST",
            f"/v3/merchant-service/complaints-v2/{segment(complaint_id)}/complete",
            json=CompleteRequest(complainted_mchid=complainted_mch_id).to_payload(),
            result_processor=response_parser(EmptyResponse),
        )

    @validate_request
    async def update_refund_progress(
        self,
        *,
        complaint_id: str,
        action: str,
        launch_refund_day: Optional[int] = None,
        reject_reason: Optional[str] = None,
        reject_media_list: Optional[list] = None,
        remark: Optional[str] = None,
    ) -> EmptyResponse:
        """接口英文名：POST /v3/merchant-service/complaints-v2/{complaint_id}/update-refund-progress

        该接口用于更新退款审批结果。

        :param complaint_id: 投诉单号。
        :type complaint_id: str
        :param action: 审批动作。
        :type action: str
        :param launch_refund_day: 预计发起退款时间。
        :type launch_refund_day: Optional[int]
        :param reject_reason: 拒绝退款原因。
        :type reject_reason: Optional[str]
        :param reject_media_list: 拒绝退款的举证图片列表。
        :type reject_media_list: Optional[list]
        :param remark: 备注。
        :type remark: Optional[str]
        :returns: EmptyResponse 对象。微信支付成功响应没有包体。
        :rtype: EmptyResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012467256.md
        """
        return await self._arequest(
            "POST",
            f"/v3/merchant-service/complaints-v2/{segment(complaint_id)}/update-refund-progress",
            json=UpdateRefundProgressRequest(
                action=action,
                launch_refund_day=launch_refund_day,
                reject_reason=reject_reason,
                reject_media_list=reject_media_list,
                remark=remark,
            ).to_payload(),
            result_processor=response_parser(EmptyResponse),
        )

    @renamed_keywords(complainted_mchid="complainted_mch_id")
    @validate_request
    async def respond_immediate_service(
        self,
        *,
        complaint_id: str,
        complainted_mch_id: str,
        message: JSON,
        idempotent_id: str,
    ) -> RespondImmediateServiceResponse:
        """接口英文名：POST /v3/merchant-service/complaints-v2/{complaint_id}/response-immediate-service

        该接口用于回复需要即时服务的投诉单。

        :param complaint_id: 投诉单号。
        :type complaint_id: str
        :param complainted_mch_id: 被诉商户号。
        :type complainted_mch_id: str
        :param message: 消息内容。

            - blocks（对象列表，消息内容）
            - sender_identity（str，发送者身份类别）
            - custom_data（str，自定义透传信息）

        :type message: JSON
        :param idempotent_id: 幂等ID。
        :type idempotent_id: str
        :returns: RespondImmediateServiceResponse 对象中的 log_id 表示操作流水号。
        :rtype: RespondImmediateServiceResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4017151596.md
        """
        return await self._arequest(
            "POST",
            f"/v3/merchant-service/complaints-v2/{segment(complaint_id)}/response-immediate-service",
            json=RespondImmediateServiceRequest(
                complainted_mchid=complainted_mch_id,
                message=message,
                idempotent_id=idempotent_id,
            ).to_payload(),
            result_processor=response_parser(RespondImmediateServiceResponse),
        )
