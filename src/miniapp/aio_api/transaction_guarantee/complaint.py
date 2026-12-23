# Generated from src/miniapp/api/transaction_guarantee/complaint.py by tools/generate_aio_api.py.
"""小程序交易保障投诉接口."""

from typing import Any, List, Optional

from ....core.request import (
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ...models.transaction_guarantee.complaint import (
    BusiAppealRequest,
    GetOrderDetailParams,
    GetOrderDetailResponse,
    RespondComplaintRequest,
    StatusResponse,
    SubmitRefundRequest,
    SupplyProofRequest,
)
from .._base import MiniAppAPI


class ComplaintAPI(MiniAppAPI):
    """小程序交易保障投诉接口."""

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
        """接口英文名：busiAppeal.

        该接口用于商家申诉。

        Args:
            complaint_order_id (int): 单号。
            content (Optional[str]): 回应的内容（图片数组mediaIdList跟内容content二选一）。
            media_id_list (Optional[List[Any]]): 图片 id 列表，可参考这 新增素材（图片数组mediaIdList跟内容content二选一）。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：getOrderDetail.

        该接口用于查询投诉单详情。

        Args:
            complaint_order_id (str): 订单id。

        Returns:
            GetOrderDetailResponse: 包含 complaint_order、item、return_bill。

        Notes:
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
        """接口英文名：respondComplaint.

        该接口用于商家回应投诉。

        Args:
            complaint_order_id (int): 单号。
            bussi_handle (int): 操作：1是同意和解，2是拒绝和解。
            content (Optional[str]): 回应的内容（图片数组mediaIdList跟内容content二选一）。
            media_id_list (Optional[List[Any]]): 图片 id 列表，可参考新增素材（图片数组mediaIdList跟内容content二选一）。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：submitRefund.

        该接口用于商家提交退款凭证。

        Args:
            complaint_order_id (int): 单号。
            accept_return (int): 退货状态下表示是否已收货。SDK 在所有状态均要求显式传入。
            return_id (int): 退货状态下使用从投诉单详情获取的退货单号。SDK 在所有状态均要求显式传入。
            content (Optional[str]): 回应的内容（图片数组mediaIdList跟内容content二选一）。
            media_id_list (Optional[List[Any]]): 图片的id list 图片 id 列表，可参考新增素材（图片数组mediaIdList跟内容content二选一）。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：supplyProof.

        该接口用于商家补充凭证。

        Args:
            complaint_order_id (int): 单号。
            content (Optional[str]): 回应的内容（图片数组mediaIdList跟内容content二选一）。
            media_id_list (Optional[List[Any]]): 图片 id 列表，可参考这 新增素材（图片数组mediaIdList跟内容content二选一）。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
