from typing import Any, List, Optional

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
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
    @validate_request
    def busiappeal(
        self,
        complaintOrderId: int,
        *,
        content: Optional[str] = None,
        mediaIdList: Optional[List[Any]] = None,
    ) -> StatusResponse:
        """接口英文名：busiAppeal

        该接口用于商家申诉。

        :param complaintOrderId: 单号。
        :type complaintOrderId: int
        :param content: 回应的内容（图片数组mediaIdList跟内容content二选一）。
        :type content: Optional[str]
        :param mediaIdList: 图片 id 列表，可参考这 新增素材（图片数组mediaIdList跟内容content二选一）。
        :type mediaIdList: Optional[List[Any]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/complaint/api_busiappeal.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/complaint/api_busiappeal.md
        """
        return self._request(
            "POST",
            "/wxaapi/minishop/busiAppeal",
            json=BusiAppealRequest(
                content=content,
                complaintOrderId=complaintOrderId,
                mediaIdList=mediaIdList,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getorderdetail(
        self, complaintOrderId: str
    ) -> AccountResponse[GetOrderDetailResponse]:
        """接口英文名：getOrderDetail

        该接口用于查询投诉单详情。

        :param complaintOrderId: 订单id。
        :type complaintOrderId: str
        :returns: GetOrderDetailResponse 对象，包含 complaintOrder、item、returnBill。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetOrderDetailResponse]

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/complaint/api_getorderdetail.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/complaint/api_getorderdetail.md
        """
        return self._request(
            "GET",
            "/wxaapi/minishop/complaintOrderDetail",
            params=parse_query(
                GetOrderDetailParams, {"complaintOrderId": complaintOrderId}
            ),
            result_processor=account_response_parser(GetOrderDetailResponse),
        )

    @validate_request
    def respondcomplaint(
        self,
        complaintOrderId: int,
        bussiHandle: int,
        *,
        content: Optional[str] = None,
        mediaIdList: Optional[List[Any]] = None,
    ) -> StatusResponse:
        """接口英文名：respondComplaint

        该接口用于商家回应投诉。

        :param complaintOrderId: 单号。
        :type complaintOrderId: int
        :param bussiHandle: 操作：1是同意和解，2是拒绝和解。
        :type bussiHandle: int
        :param content: 回应的内容（图片数组mediaIdList跟内容content二选一）。
        :type content: Optional[str]
        :param mediaIdList: 图片 id 列表，可参考新增素材（图片数组mediaIdList跟内容content二选一）。
        :type mediaIdList: Optional[List[Any]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/complaint/api_respondcomplaint.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/complaint/api_respondcomplaint.md
        """
        return self._request(
            "POST",
            "/wxaapi/minishop/bussiRespondComplaint",
            json=RespondComplaintRequest(
                content=content,
                complaintOrderId=complaintOrderId,
                mediaIdList=mediaIdList,
                bussiHandle=bussiHandle,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def submitrefund(
        self,
        complaintOrderId: int,
        acceptReturn: int,
        returnId: int,
        *,
        content: Optional[str] = None,
        mediaIdList: Optional[List[Any]] = None,
    ) -> StatusResponse:
        """接口英文名：submitRefund

        该接口用于商家提交退款凭证。

        :param complaintOrderId: 单号。
        :type complaintOrderId: int
        :param acceptReturn: 确认是否收货（退货状态下必填）。
        :type acceptReturn: int
        :param returnId: 退货单号，需要通过查询投诉单详情接口获取（退货状态下必填）。
        :type returnId: int
        :param content: 回应的内容（图片数组mediaIdList跟内容content二选一）。
        :type content: Optional[str]
        :param mediaIdList: 图片的id list 图片 id 列表，可参考新增素材（图片数组mediaIdList跟内容content二选一）。
        :type mediaIdList: Optional[List[Any]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/complaint/api_submitrefund.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/complaint/api_submitrefund.md
        """
        return self._request(
            "POST",
            "/wxaapi/minishop/bussiSupplyRefund",
            json=SubmitRefundRequest(
                content=content,
                complaintOrderId=complaintOrderId,
                mediaIdList=mediaIdList,
                acceptReturn=acceptReturn,
                returnId=returnId,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def supplyproof(
        self,
        complaintOrderId: int,
        *,
        content: Optional[str] = None,
        mediaIdList: Optional[List[Any]] = None,
    ) -> StatusResponse:
        """接口英文名：supplyProof

        该接口用于商家补充凭证。

        :param complaintOrderId: 单号。
        :type complaintOrderId: int
        :param content: 回应的内容（图片数组mediaIdList跟内容content二选一）。
        :type content: Optional[str]
        :param mediaIdList: 图片 id 列表，可参考这 新增素材（图片数组mediaIdList跟内容content二选一）。
        :type mediaIdList: Optional[List[Any]]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/complaint/api_supplyproof.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/transaction-guarantee/complaint/api_supplyproof.md
        """
        return self._request(
            "POST",
            "/wxaapi/minishop/bussiSupplyProof",
            json=SupplyProofRequest(
                content=content,
                complaintOrderId=complaintOrderId,
                mediaIdList=mediaIdList,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
