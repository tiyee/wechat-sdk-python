# Generated from src/pay/api/merchant_service/complaints_v2.py by tools/generate_aio_api.py.
"""微信支付商户服务消费者投诉接口."""

from typing import Optional

from ....core.request import (
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ..._resource import JSON, PayResource, segment
from ...models.merchant_service.complaints_v2 import (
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
    """微信支付商户服务消费者投诉接口."""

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
        """接口英文名：GET /v3/merchant-service/complaints-v2.

        该接口用于查询投诉单列表。

        Args:
            limit (Optional[int]): 分页大小。
            offset (Optional[int]): 分页开始位置。
            begin_date (str): 开始日期。
            end_date (str): 结束日期。
            complainted_mch_id (Optional[str]): 被诉商户号。

        Returns:
            GetComplaintsResponse: 包含 data、limit、offset、total_count。

        Notes:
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
        """接口英文名：GET /v3/merchant-service/complaints-v2/{complaint_id}.

        该接口用于查询投诉单详情。

        Args:
            complaint_id (str): 投诉单号。

        Returns:
            GetComplaintResponse: 包含 complaint_id、complaint_time、complaint_detail、complaint_state 等字段。

        Notes:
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
        """接口英文名：GET /v3/merchant-service/complaints-v2/{complaint_id}/negotiation-historys.

        该接口用于查询投诉单协商历史。

        Args:
            complaint_id (str): 投诉单号。
            limit (Optional[int]): 分页大小。
            offset (Optional[int]): 分页开始位置。

        Returns:
            GetNegotiationHistoryResponse: 包含 data、limit、offset、total_count。

        Notes:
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
        """接口英文名：POST /v3/merchant-service/complaints-v2/{complaint_id}/response.

        该接口用于回复用户。

        Args:
            complaint_id (str): 投诉单号。
            complainted_mch_id (str): 被诉商户号。
            response_content (str): 回复内容。
            response_images (Optional[list]): 回复图片。
            jump_url (Optional[str]): 跳转链接。
            jump_url_text (Optional[str]): 跳转链接文案。
            mini_program_jump_info (Optional[JSON]): 跳转小程序信息。

                - appid（str，跳转小程序APPID）
                - path（str，跳转小程序页面PATH）
                - text（str，跳转小程序页面名称）

        Returns:
            EmptyResponse: 微信支付成功响应没有包体。

        Notes:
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
        """接口英文名：POST /v3/merchant-service/complaints-v2/{complaint_id}/complete.

        该接口用于反馈处理完成。

        Args:
            complaint_id (str): 投诉单号。
            complainted_mch_id (str): 被诉商户号。

        Returns:
            EmptyResponse: 微信支付成功响应没有包体。

        Notes:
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
        """接口英文名：POST /v3/merchant-service/complaints-v2/{complaint_id}/update-refund-progress.

        该接口用于更新退款审批结果。

        Args:
            complaint_id (str): 投诉单号。
            action (str): 审批动作。
            launch_refund_day (Optional[int]): 预计发起退款时间。
            reject_reason (Optional[str]): 拒绝退款原因。
            reject_media_list (Optional[list]): 拒绝退款的举证图片列表。
            remark (Optional[str]): 备注。

        Returns:
            EmptyResponse: 微信支付成功响应没有包体。

        Notes:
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
        """接口英文名：POST /v3/merchant-service/complaints-v2/{complaint_id}/response-immediate-service.

        该接口用于回复需要即时服务的投诉单。

        Args:
            complaint_id (str): 投诉单号。
            complainted_mch_id (str): 被诉商户号。
            message (JSON): 消息内容。

                - blocks（对象列表，消息内容）
                - sender_identity（str，发送者身份类别）
                - custom_data（str，自定义透传信息）
            idempotent_id (str): 幂等ID。

        Returns:
            RespondImmediateServiceResponse: log_id 表示操作流水号。

        Notes:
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
