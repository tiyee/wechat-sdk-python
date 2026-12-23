# Generated from src/work/api/license.py by tools/generate_aio_api.py.
"""企业微信许可接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from .._field_names import wire_body
from ..models.license import (
    ActiveAccountBody,
    ActiveAccountByTypeBody,
    BatchActiveAccountBody,
    BatchActiveAccountResponse,
    BatchGetActiveInfoByCodeBody,
    BatchGetActiveInfoByCodeResponse,
    BatchShareActiveCodeBody,
    BatchShareActiveCodeResponse,
    BatchTransferLicenseBody,
    BatchTransferLicenseResponse,
    CancelOrderBody,
    CreateNewOrderBody,
    CreateNewOrderJobBody,
    CreateNewOrderJobResponse,
    CreateNewOrderResponse,
    CreateRenewOrderJobBody,
    CreateRenewOrderJobResponse,
    GetActiveInfoByCodeBody,
    GetActiveInfoByCodeResponse,
    GetActiveInfoByUserBody,
    GetActiveInfoByUserResponse,
    GetAppLicenseInfoBody,
    GetAppLicenseInfoResponse,
    GetAutoActiveStatusBody,
    GetAutoActiveStatusResponse,
    GetOrderBody,
    GetOrderResponse,
    GetUnionOrderBody,
    GetUnionOrderResponse,
    ListActivedAccountBody,
    ListActivedAccountResponse,
    ListOrderAccountBody,
    ListOrderAccountResponse,
    ListOrderBody,
    ListOrderResponse,
    NewOrderJobResultBody,
    NewOrderJobResultResponse,
    PayJobResultBody,
    PayJobResultResponse,
    SetAutoActiveStatusBody,
    SubmitNewOrderJobBody,
    SubmitOrderJobBody,
    SubmitOrderJobResponse,
    SubmitPayJobBody,
    SubmitPayJobResponse,
    SupportPolicyQueryBody,
    SupportPolicyQueryResponse,
)
from . import WorkAPI


class LicenseAPI(WorkAPI):
    """企业微信许可接口."""

    async def active_account(
        self, **fields: Unpack[ActiveAccountBody]
    ) -> StatusResponse:
        """接口英文名：active_account.

        该接口用于激活账号。

        Args:
            **fields (Unpack[ActiveAccountBody]): 必填参数为 active_code、corp_id、user_id。按 ActiveAccountBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95553
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/active_account",
            json=self._checked_body(ActiveAccountBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    async def active_account_by_type(
        self, **fields: Unpack[ActiveAccountByTypeBody]
    ) -> StatusResponse:
        """接口英文名：active_account_by_type.

        该接口用于指定账号类型激活。

        Args:
            **fields (Unpack[ActiveAccountByTypeBody]): 必填参数为 type、corp_id、user_id。按 ActiveAccountByTypeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95553
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/active_account_by_type",
            json=self._checked_body(ActiveAccountByTypeBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    async def batch_active_account(
        self, **fields: Unpack[BatchActiveAccountBody]
    ) -> BatchActiveAccountResponse:
        """接口英文名：batch_active_account.

        该接口用于批量激活账号。

        Args:
            **fields (Unpack[BatchActiveAccountBody]): 必填参数为 corp_id、active_list。按 BatchActiveAccountBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BatchActiveAccountResponse: 包含 active_result。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95553
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/batch_active_account",
            json=self._checked_body(BatchActiveAccountBody, fields),
            credential="provider",
            result_processor=response_parser(BatchActiveAccountResponse),
        )

    async def batch_get_active_info_by_code(
        self, **fields: Unpack[BatchGetActiveInfoByCodeBody]
    ) -> BatchGetActiveInfoByCodeResponse:
        """接口英文名：batch_get_active_info_by_code.

        该接口用于批量获取激活码详情。

        Args:
            **fields (Unpack[BatchGetActiveInfoByCodeBody]): 必填参数为 corp_id、active_code_list。按 BatchGetActiveInfoByCodeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BatchGetActiveInfoByCodeResponse: 包含 active_info_list、invalid_active_code_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95552
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/batch_get_active_info_by_code",
            json=self._checked_body(BatchGetActiveInfoByCodeBody, fields),
            credential="provider",
            result_processor=response_parser(BatchGetActiveInfoByCodeResponse),
        )

    async def batch_share_active_code(
        self, **fields: Unpack[BatchShareActiveCodeBody]
    ) -> BatchShareActiveCodeResponse:
        """接口英文名：batch_share_active_code.

        该接口用于分配激活码给下游/下级企业。

        Args:
            **fields (Unpack[BatchShareActiveCodeBody]): 必填参数为 from_corp_id、to_corp_id、share_list。按 BatchShareActiveCodeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BatchShareActiveCodeResponse: 包含 share_result。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96059
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/batch_share_active_code",
            json=self._checked_body(BatchShareActiveCodeBody, fields),
            credential="provider",
            result_processor=response_parser(BatchShareActiveCodeResponse),
        )

    async def batch_transfer_license(
        self, **fields: Unpack[BatchTransferLicenseBody]
    ) -> BatchTransferLicenseResponse:
        """接口英文名：batch_transfer_license.

        该接口用于账号继承。

        Args:
            **fields (Unpack[BatchTransferLicenseBody]): 必填参数为 corp_id、transfer_list。按 BatchTransferLicenseBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BatchTransferLicenseResponse: 包含 transfer_result。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95673
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/batch_transfer_license",
            json=self._checked_body(BatchTransferLicenseBody, fields),
            credential="provider",
            result_processor=response_parser(BatchTransferLicenseResponse),
        )

    async def cancel_order(self, **fields: Unpack[CancelOrderBody]) -> StatusResponse:
        """接口英文名：cancel_order.

        该接口用于取消订单。

        Args:
            **fields (Unpack[CancelOrderBody]): 必填参数为 order_id。按 CancelOrderBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96106
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/cancel_order",
            json=self._checked_body(CancelOrderBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    async def create_new_order(
        self, **fields: Unpack[CreateNewOrderBody]
    ) -> CreateNewOrderResponse:
        """接口英文名：create_new_order.

        该接口用于下单购买账号。

        Args:
            **fields (Unpack[CreateNewOrderBody]): 必填参数为 corp_id、buyer_user_id、account_count、account_duration。按 CreateNewOrderBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CreateNewOrderResponse: 包含 order_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95644
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/create_new_order",
            json=self._checked_body(CreateNewOrderBody, fields),
            credential="provider",
            result_processor=response_parser(CreateNewOrderResponse),
        )

    async def create_new_order_job(
        self, **fields: Unpack[CreateNewOrderJobBody]
    ) -> CreateNewOrderJobResponse:
        """接口英文名：create_new_order_job.

        该接口用于创建多企业新购任务。

        Args:
            **fields (Unpack[CreateNewOrderJobBody]): 必填参数为 buy_list。按 CreateNewOrderJobBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CreateNewOrderJobResponse: 包含 job_id、invalid_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98892
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/create_new_order_job",
            json=self._checked_body(CreateNewOrderJobBody, fields),
            credential="provider",
            result_processor=response_parser(CreateNewOrderJobResponse),
        )

    async def create_renew_order_job(
        self, **fields: Unpack[CreateRenewOrderJobBody]
    ) -> CreateRenewOrderJobResponse:
        """接口英文名：create_renew_order_job.

        该接口用于创建续期任务。

        Args:
            **fields (Unpack[CreateRenewOrderJobBody]): 必填参数为 corp_id、account_list。按 CreateRenewOrderJobBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CreateRenewOrderJobResponse: 包含 job_id、invalid_account_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95646
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/create_renew_order_job",
            json=self._checked_body(CreateRenewOrderJobBody, fields),
            credential="provider",
            result_processor=response_parser(CreateRenewOrderJobResponse),
        )

    async def get_active_info_by_code(
        self, **fields: Unpack[GetActiveInfoByCodeBody]
    ) -> GetActiveInfoByCodeResponse:
        """接口英文名：get_active_info_by_code.

        该接口用于获取激活码详情。

        Args:
            **fields (Unpack[GetActiveInfoByCodeBody]): 必填参数为 corp_id、active_code。按 GetActiveInfoByCodeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetActiveInfoByCodeResponse: 包含 active_info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95552
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/get_active_info_by_code",
            json=self._checked_body(GetActiveInfoByCodeBody, fields),
            credential="provider",
            result_processor=response_parser(GetActiveInfoByCodeResponse),
        )

    async def get_active_info_by_user(
        self, **fields: Unpack[GetActiveInfoByUserBody]
    ) -> GetActiveInfoByUserResponse:
        """接口英文名：get_active_info_by_user.

        该接口用于获取成员的激活详情。

        Args:
            **fields (Unpack[GetActiveInfoByUserBody]): 必填参数为 corp_id、user_id。按 GetActiveInfoByUserBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetActiveInfoByUserResponse: 包含 active_status、active_info_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95555
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/get_active_info_by_user",
            json=self._checked_body(GetActiveInfoByUserBody, fields),
            credential="provider",
            result_processor=response_parser(GetActiveInfoByUserResponse),
        )

    async def get_app_license_info(
        self, **fields: Unpack[GetAppLicenseInfoBody]
    ) -> GetAppLicenseInfoResponse:
        """接口英文名：get_app_license_info.

        该接口用于获取应用的接口许可状态。

        Args:
            **fields (Unpack[GetAppLicenseInfoBody]): 必填参数为 corp_id、suite_id。按 GetAppLicenseInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetAppLicenseInfoResponse: 包含 license_status、trail_info、license_check_time。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95844
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/get_app_license_info",
            json=self._checked_body(GetAppLicenseInfoBody, fields),
            credential="provider",
            result_processor=response_parser(GetAppLicenseInfoResponse),
        )

    async def get_auto_active_status(
        self, **fields: Unpack[GetAutoActiveStatusBody]
    ) -> GetAutoActiveStatusResponse:
        """接口英文名：get_auto_active_status.

        该接口用于查询企业的许可自动激活状态。

        Args:
            **fields (Unpack[GetAutoActiveStatusBody]): 必填参数为 corp_id。按 GetAutoActiveStatusBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetAutoActiveStatusResponse: 包含 auto_active_status。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95874
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/get_auto_active_status",
            json=self._checked_body(GetAutoActiveStatusBody, fields),
            credential="provider",
            result_processor=response_parser(GetAutoActiveStatusResponse),
        )

    async def get_order(self, **fields: Unpack[GetOrderBody]) -> GetOrderResponse:
        """接口英文名：get_order.

        该接口用于获取订单详情。

        Args:
            **fields (Unpack[GetOrderBody]): 必填参数为 order_id。按 GetOrderBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetOrderResponse: 包含 order。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95648
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/get_order",
            json=self._checked_body(GetOrderBody, fields),
            credential="provider",
            result_processor=response_parser(GetOrderResponse),
        )

    async def get_union_order(
        self, **fields: Unpack[GetUnionOrderBody]
    ) -> GetUnionOrderResponse:
        """接口英文名：get_union_order.

        该接口用于获取多企业订单详情。

        Args:
            **fields (Unpack[GetUnionOrderBody]): 必填参数为 order_id。按 GetUnionOrderBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetUnionOrderResponse: 包含 order、has_more、next_cursor、buy_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98893
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/get_union_order",
            json=self._checked_body(GetUnionOrderBody, fields),
            credential="provider",
            result_processor=response_parser(GetUnionOrderResponse),
        )

    async def list_actived_account(
        self, **fields: Unpack[ListActivedAccountBody]
    ) -> ListActivedAccountResponse:
        """接口英文名：list_actived_account.

        该接口用于获取企业的账号列表。

        Args:
            **fields (Unpack[ListActivedAccountBody]): 必填参数为 corp_id。按 ListActivedAccountBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListActivedAccountResponse: 包含 next_cursor、has_more、account_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95544
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/list_actived_account",
            json=self._checked_body(ListActivedAccountBody, fields),
            credential="provider",
            result_processor=response_parser(ListActivedAccountResponse),
        )

    async def list_order(self, **fields: Unpack[ListOrderBody]) -> ListOrderResponse:
        """接口英文名：list_order.

        该接口用于获取订单列表。

        Args:
            **fields (Unpack[ListOrderBody]): 按 ListOrderBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListOrderResponse: 包含 next_cursor、has_more、order_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95647
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/list_order",
            json=wire_body(ListOrderBody, fields),
            credential="provider",
            result_processor=response_parser(ListOrderResponse),
        )

    async def list_order_account(
        self, **fields: Unpack[ListOrderAccountBody]
    ) -> ListOrderAccountResponse:
        """接口英文名：list_order_account.

        该接口用于获取订单中的账号列表。

        Args:
            **fields (Unpack[ListOrderAccountBody]): 必填参数为 order_id。按 ListOrderAccountBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListOrderAccountResponse: 包含 next_cursor、has_more、account_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95649
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/list_order_account",
            json=self._checked_body(ListOrderAccountBody, fields),
            credential="provider",
            result_processor=response_parser(ListOrderAccountResponse),
        )

    async def new_order_job_result(
        self, **fields: Unpack[NewOrderJobResultBody]
    ) -> NewOrderJobResultResponse:
        """接口英文名：new_order_job_result.

        该接口用于获取多企业新购订单提交结果。

        Args:
            **fields (Unpack[NewOrderJobResultBody]): 必填参数为 job_id。按 NewOrderJobResultBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            NewOrderJobResultResponse: 包含 status、order_id、fail_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98892
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/new_order_job_result",
            json=self._checked_body(NewOrderJobResultBody, fields),
            credential="provider",
            result_processor=response_parser(NewOrderJobResultResponse),
        )

    async def pay_job_result(
        self, **fields: Unpack[PayJobResultBody]
    ) -> PayJobResultResponse:
        """接口英文名：pay_job_result.

        该接口用于获取订单支付结果。

        Args:
            **fields (Unpack[PayJobResultBody]): 必填参数为 job_id。按 PayJobResultBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            PayJobResultResponse: 包含 status、pay_job_result。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99415
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/pay_job_result",
            json=self._checked_body(PayJobResultBody, fields),
            credential="provider",
            result_processor=response_parser(PayJobResultResponse),
        )

    async def set_auto_active_status(
        self, **fields: Unpack[SetAutoActiveStatusBody]
    ) -> StatusResponse:
        """接口英文名：set_auto_active_status.

        该接口用于设置企业的许可自动激活状态。

        Args:
            **fields (Unpack[SetAutoActiveStatusBody]): 必填参数为 corp_id、auto_active_status。按 SetAutoActiveStatusBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95873
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/set_auto_active_status",
            json=self._checked_body(SetAutoActiveStatusBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    async def submit_new_order_job(
        self, **fields: Unpack[SubmitNewOrderJobBody]
    ) -> StatusResponse:
        """接口英文名：submit_new_order_job.

        该接口用于提交多企业新购订单。

        Args:
            **fields (Unpack[SubmitNewOrderJobBody]): 必填参数为 job_id、buyer_user_id。按 SubmitNewOrderJobBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98892
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/submit_new_order_job",
            json=self._checked_body(SubmitNewOrderJobBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    async def submit_order_job(
        self, **fields: Unpack[SubmitOrderJobBody]
    ) -> SubmitOrderJobResponse:
        """接口英文名：submit_order_job.

        该接口用于提交续期订单。

        Args:
            **fields (Unpack[SubmitOrderJobBody]): 必填参数为 job_id、buyer_user_id、account_duration。按 SubmitOrderJobBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            SubmitOrderJobResponse: 包含 order_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95646
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/submit_order_job",
            json=self._checked_body(SubmitOrderJobBody, fields),
            credential="provider",
            result_processor=response_parser(SubmitOrderJobResponse),
        )

    async def submit_pay_job(
        self, **fields: Unpack[SubmitPayJobBody]
    ) -> SubmitPayJobResponse:
        """接口英文名：submit_pay_job.

        该接口用于提交余额支付订单任务。

        Args:
            **fields (Unpack[SubmitPayJobBody]): 必填参数为 payer_user_id、order_id。按 SubmitPayJobBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            SubmitPayJobResponse: 包含 job_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99415
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/submit_pay_job",
            json=self._checked_body(SubmitPayJobBody, fields),
            credential="provider",
            result_processor=response_parser(SubmitPayJobResponse),
        )

    async def support_policy_query(
        self, **fields: Unpack[SupportPolicyQueryBody]
    ) -> SupportPolicyQueryResponse:
        """接口英文名：support_policy_query.

        该接口用于民生优惠条件查询。

        Args:
            **fields (Unpack[SupportPolicyQueryBody]): 必填参数为 corp_id。按 SupportPolicyQueryBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            SupportPolicyQueryResponse: 包含 query_result、unsatisfied_reason。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96515
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/support_policy_query",
            json=self._checked_body(SupportPolicyQueryBody, fields),
            credential="provider",
            result_processor=response_parser(SupportPolicyQueryResponse),
        )
