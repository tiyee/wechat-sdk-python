# Generated from src/miniapp/api/transaction_guarantee/complaint.py by tools/generate_aio_api.py.
from typing import Any, List, Optional

from wechat_sdk.core.request import parse_query, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.transaction_guarantee.complaint import (
    BusiAppealRequest,
    GetOrderDetailParams,
    GetOrderDetailResponse,
    RespondComplaintRequest,
    StatusResponse,
    SubmitRefundRequest,
    SupplyProofRequest,
)


class ComplaintAPI(MiniAppAPI):
    @renamed_keywords(
        complaintOrderId="complaint_order_id", mediaIdList="media_id_list"
    )
    @validate_request
    async def busi_appeal(
        self,
        complaint_order_id: int,
        *,
        content: Optional[str] = None,
        media_id_list: Optional[List[Any]] = None,
    ) -> StatusResponse:
        """接口英文名：busiAppeal

        该接口用于商家申诉。

        :param complaint_order_id: 单号。
        :type complaint_order_id: int
        :param content: 回应的内容（图片数组mediaIdList跟内容content二选一）。
        :type content: Optional[str]
        :param media_id_list: 图片 id 列表，可参考这 新增素材（图片数组mediaIdList跟内容content二选一）。
        :type media_id_list: Optional[List[Any]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/complaint/api_busiappeal.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/complaint/api_busiappeal.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/minishop/busiAppeal",
            json=BusiAppealRequest(
                content=content,
                complaintOrderId=complaint_order_id,
                mediaIdList=media_id_list,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(complaintOrderId="complaint_order_id")
    @validate_request
    async def get_order_detail(self, complaint_order_id: str) -> GetOrderDetailResponse:
        """接口英文名：getOrderDetail

        该接口用于查询投诉单详情。

        :param complaint_order_id: 订单id。
        :type complaint_order_id: str
        :returns: GetOrderDetailResponse 对象，包含 complaint_order、item、return_bill。
        :rtype: GetOrderDetailResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/complaint/api_getorderdetail.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/complaint/api_getorderdetail.md
        """
        return await self._arequest(
            "GET",
            "/wxaapi/minishop/complaintOrderDetail",
            params=parse_query(
                GetOrderDetailParams, {"complaintOrderId": complaint_order_id}
            ),
            result_processor=response_parser(GetOrderDetailResponse),
        )

    @renamed_keywords(
        complaintOrderId="complaint_order_id",
        bussiHandle="bussi_handle",
        mediaIdList="media_id_list",
    )
    @validate_request
    async def respond_complaint(
        self,
        complaint_order_id: int,
        bussi_handle: int,
        *,
        content: Optional[str] = None,
        media_id_list: Optional[List[Any]] = None,
    ) -> StatusResponse:
        """接口英文名：respondComplaint

        该接口用于商家回应投诉。

        :param complaint_order_id: 单号。
        :type complaint_order_id: int
        :param bussi_handle: 操作：1是同意和解，2是拒绝和解。
        :type bussi_handle: int
        :param content: 回应的内容（图片数组mediaIdList跟内容content二选一）。
        :type content: Optional[str]
        :param media_id_list: 图片 id 列表，可参考新增素材（图片数组mediaIdList跟内容content二选一）。
        :type media_id_list: Optional[List[Any]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/complaint/api_respondcomplaint.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/complaint/api_respondcomplaint.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/minishop/bussiRespondComplaint",
            json=RespondComplaintRequest(
                content=content,
                complaintOrderId=complaint_order_id,
                mediaIdList=media_id_list,
                bussiHandle=bussi_handle,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(
        complaintOrderId="complaint_order_id",
        acceptReturn="accept_return",
        returnId="return_id",
        mediaIdList="media_id_list",
    )
    @validate_request
    async def submit_refund(
        self,
        complaint_order_id: int,
        accept_return: int,
        return_id: int,
        *,
        content: Optional[str] = None,
        media_id_list: Optional[List[Any]] = None,
    ) -> StatusResponse:
        """接口英文名：submitRefund

        该接口用于商家提交退款凭证。

        :param complaint_order_id: 单号。
        :type complaint_order_id: int
        :param accept_return: 确认是否收货（退货状态下必填）。
        :type accept_return: int
        :param return_id: 退货单号，需要通过查询投诉单详情接口获取（退货状态下必填）。
        :type return_id: int
        :param content: 回应的内容（图片数组mediaIdList跟内容content二选一）。
        :type content: Optional[str]
        :param media_id_list: 图片的id list 图片 id 列表，可参考新增素材（图片数组mediaIdList跟内容content二选一）。
        :type media_id_list: Optional[List[Any]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/complaint/api_submitrefund.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/complaint/api_submitrefund.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/minishop/bussiSupplyRefund",
            json=SubmitRefundRequest(
                content=content,
                complaintOrderId=complaint_order_id,
                mediaIdList=media_id_list,
                acceptReturn=accept_return,
                returnId=return_id,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(
        complaintOrderId="complaint_order_id", mediaIdList="media_id_list"
    )
    @validate_request
    async def supply_proof(
        self,
        complaint_order_id: int,
        *,
        content: Optional[str] = None,
        media_id_list: Optional[List[Any]] = None,
    ) -> StatusResponse:
        """接口英文名：supplyProof

        该接口用于商家补充凭证。

        :param complaint_order_id: 单号。
        :type complaint_order_id: int
        :param content: 回应的内容（图片数组mediaIdList跟内容content二选一）。
        :type content: Optional[str]
        :param media_id_list: 图片 id 列表，可参考这 新增素材（图片数组mediaIdList跟内容content二选一）。
        :type media_id_list: Optional[List[Any]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/complaint/api_supplyproof.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/complaint/api_supplyproof.md
        """
        return await self._arequest(
            "POST",
            "/wxaapi/minishop/bussiSupplyProof",
            json=SupplyProofRequest(
                content=content,
                complaintOrderId=complaint_order_id,
                mediaIdList=media_id_list,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
