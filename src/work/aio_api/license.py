# Generated from src/work/api/license.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.license import (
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


class LicenseAPI(WorkAPI):
    async def active_account(
        self, **fields: Unpack[ActiveAccountBody]
    ) -> StatusResponse:
        """接口英文名：active_account

        该接口用于激活账号。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ActiveAccountBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：active_account_by_type

        该接口用于指定账号类型激活。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ActiveAccountByTypeBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：batch_active_account

        该接口用于批量激活账号。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BatchActiveAccountBody]
        :returns: BatchActiveAccountResponse 对象，保留微信返回的业务字段。
        :rtype: BatchActiveAccountResponse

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
        """接口英文名：batch_get_active_info_by_code

        该接口用于批量获取激活码详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BatchGetActiveInfoByCodeBody]
        :returns: BatchGetActiveInfoByCodeResponse 对象，保留微信返回的业务字段。
        :rtype: BatchGetActiveInfoByCodeResponse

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
        """接口英文名：batch_share_active_code

        该接口用于分配激活码给下游/下级企业。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BatchShareActiveCodeBody]
        :returns: BatchShareActiveCodeResponse 对象，保留微信返回的业务字段。
        :rtype: BatchShareActiveCodeResponse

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
        """接口英文名：batch_transfer_license

        该接口用于账号继承。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BatchTransferLicenseBody]
        :returns: BatchTransferLicenseResponse 对象，保留微信返回的业务字段。
        :rtype: BatchTransferLicenseResponse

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
        """接口英文名：cancel_order

        该接口用于取消订单。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CancelOrderBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：create_new_order

        该接口用于下单购买账号。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateNewOrderBody]
        :returns: CreateNewOrderResponse 对象，保留微信返回的业务字段。
        :rtype: CreateNewOrderResponse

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
        """接口英文名：create_new_order_job

        该接口用于创建多企业新购任务。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateNewOrderJobBody]
        :returns: CreateNewOrderJobResponse 对象，保留微信返回的业务字段。
        :rtype: CreateNewOrderJobResponse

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
        """接口英文名：create_renew_order_job

        该接口用于创建续期任务。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateRenewOrderJobBody]
        :returns: CreateRenewOrderJobResponse 对象，保留微信返回的业务字段。
        :rtype: CreateRenewOrderJobResponse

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
        """接口英文名：get_active_info_by_code

        该接口用于获取激活码详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetActiveInfoByCodeBody]
        :returns: GetActiveInfoByCodeResponse 对象，保留微信返回的业务字段。
        :rtype: GetActiveInfoByCodeResponse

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
        """接口英文名：get_active_info_by_user

        该接口用于获取成员的激活详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetActiveInfoByUserBody]
        :returns: GetActiveInfoByUserResponse 对象，保留微信返回的业务字段。
        :rtype: GetActiveInfoByUserResponse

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
        """接口英文名：get_app_license_info

        该接口用于获取应用的接口许可状态。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetAppLicenseInfoBody]
        :returns: GetAppLicenseInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetAppLicenseInfoResponse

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
        """接口英文名：get_auto_active_status

        该接口用于查询企业的许可自动激活状态。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetAutoActiveStatusBody]
        :returns: GetAutoActiveStatusResponse 对象，保留微信返回的业务字段。
        :rtype: GetAutoActiveStatusResponse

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
        """接口英文名：get_order

        该接口用于获取订单详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetOrderBody]
        :returns: GetOrderResponse 对象，保留微信返回的业务字段。
        :rtype: GetOrderResponse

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
        """接口英文名：get_union_order

        该接口用于获取多企业订单详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetUnionOrderBody]
        :returns: GetUnionOrderResponse 对象，保留微信返回的业务字段。
        :rtype: GetUnionOrderResponse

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
        """接口英文名：list_actived_account

        该接口用于获取企业的账号列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListActivedAccountBody]
        :returns: ListActivedAccountResponse 对象，保留微信返回的业务字段。
        :rtype: ListActivedAccountResponse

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
        """接口英文名：list_order

        该接口用于获取订单列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListOrderBody]
        :returns: ListOrderResponse 对象，保留微信返回的业务字段。
        :rtype: ListOrderResponse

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
        """接口英文名：list_order_account

        该接口用于获取订单中的账号列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListOrderAccountBody]
        :returns: ListOrderAccountResponse 对象，保留微信返回的业务字段。
        :rtype: ListOrderAccountResponse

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
        """接口英文名：new_order_job_result

        该接口用于获取多企业新购订单提交结果。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[NewOrderJobResultBody]
        :returns: NewOrderJobResultResponse 对象，保留微信返回的业务字段。
        :rtype: NewOrderJobResultResponse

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
        """接口英文名：pay_job_result

        该接口用于获取订单支付结果。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[PayJobResultBody]
        :returns: PayJobResultResponse 对象，保留微信返回的业务字段。
        :rtype: PayJobResultResponse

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
        """接口英文名：set_auto_active_status

        该接口用于设置企业的许可自动激活状态。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetAutoActiveStatusBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：submit_new_order_job

        该接口用于提交多企业新购订单。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SubmitNewOrderJobBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：submit_order_job

        该接口用于提交续期订单。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SubmitOrderJobBody]
        :returns: SubmitOrderJobResponse 对象，保留微信返回的业务字段。
        :rtype: SubmitOrderJobResponse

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
        """接口英文名：submit_pay_job

        该接口用于提交余额支付订单任务。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SubmitPayJobBody]
        :returns: SubmitPayJobResponse 对象，保留微信返回的业务字段。
        :rtype: SubmitPayJobResponse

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
        """接口英文名：support_policy_query

        该接口用于民生优惠条件查询。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SupportPolicyQueryBody]
        :returns: SupportPolicyQueryResponse 对象，保留微信返回的业务字段。
        :rtype: SupportPolicyQueryResponse

        https://developer.work.weixin.qq.com/document/path/96515
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/license/support_policy_query",
            json=self._checked_body(SupportPolicyQueryBody, fields),
            credential="provider",
            result_processor=response_parser(SupportPolicyQueryResponse),
        )
