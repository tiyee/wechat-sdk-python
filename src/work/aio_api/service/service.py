# Generated from src/work/api/service/service.py by tools/generate_aio_api.py.
"""企业微信服务商接口."""

from typing import Union

from typing_extensions import Unpack

from ....core.models import AccessTokenResponse, JSONValue, StatusResponse
from ....core.responses import media_response_parser, response_parser
from ..._field_names import wire_body
from ...models.credentials import (
    ProviderTokenRequest,
    ProviderTokenResponse,
    SuiteTokenResponse,
)
from ...models.query import CodeParams
from ...models.service.service import (
    AddDeviceBody,
    AddDeviceResponse,
    BatchAuthBody,
    BatchAuthResponse,
    CorpIdToOpenCorpIdBody,
    DelDeviceBody,
    FetchDeviceLogBody,
    FinishOpenIdMigrationBody,
    GetAccountBalanceResponse,
    GetAdminListBody,
    GetAdminListResponse,
    GetAppQrCodeBody,
    GetAppQrCodeRequestBody,
    GetAuthInfoResponse,
    GetCustomizedAuthUrlBody,
    GetCustomizedAuthUrlResponse,
    GetDeviceAuthInfoBody,
    GetDeviceAuthInfoResponse,
    GetLoginInfoBody,
    GetLoginInfoResponse,
    GetOrderBody,
    GetOrderListBody,
    GetOrderListResponse,
    GetOrderResponse,
    GetPermanentCodeRequestBody,
    GetPermanentCodeResponse,
    GetPreAuthCodeResponse,
    GetRegisterCodeBody,
    GetRegisterCodeResponse,
    GetRegisterInfoBody,
    GetRegisterInfoResponse,
    GetUserInfo3rdResponse,
    ListDeviceBody,
    ListDeviceResponse,
    ProlongTryBody,
    ProlongTryResponse,
    ResetSecretNoBody,
    SetPrinterSupportStateBody,
    SetSchoolConfigBody,
    SetSessionInfoBody,
)
from .. import WorkAPI


class ServiceAPI(WorkAPI):
    """企业微信服务商接口."""

    async def add_device(self, **fields: Unpack[AddDeviceBody]) -> AddDeviceResponse:
        """接口英文名：add_device.

        该接口用于添加设备实例。

        Args:
            **fields (Unpack[AddDeviceBody]): 必填参数为 model_id、device_sn。按 AddDeviceBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddDeviceResponse: 包含 device_info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90626
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/add_device",
            json=self._checked_body(AddDeviceBody, fields),
            credential="provider",
            result_processor=response_parser(AddDeviceResponse),
        )

    async def batch_auth(self, **fields: Unpack[BatchAuthBody]) -> BatchAuthResponse:
        """接口英文名：batch_auth.

        该接口用于安装第三方应用。

        Args:
            **fields (Unpack[BatchAuthBody]): 必填参数为 auth_app。按 BatchAuthBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BatchAuthResponse: 包含 result。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92823
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/batch_auth",
            json=self._checked_body(BatchAuthBody, fields),
            result_processor=response_parser(BatchAuthResponse),
        )

    async def corp_id_to_open_corp_id(
        self, **fields: Unpack[CorpIdToOpenCorpIdBody]
    ) -> StatusResponse:
        """接口英文名：corpid_to_opencorpid.

        该接口用于corpid转换。

        Args:
            **fields (Unpack[CorpIdToOpenCorpIdBody]): 必填参数为 corp_id。按 CorpIdToOpenCorpIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96516
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/corpid_to_opencorpid",
            json=self._checked_body(CorpIdToOpenCorpIdBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    async def del_contact_auth(self) -> StatusResponse:
        """接口英文名：del_contact_auth.

        该接口用于取消授权通讯录应用。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92824
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/service/del_contact_auth",
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    async def del_device(self, **fields: Unpack[DelDeviceBody]) -> StatusResponse:
        """接口英文名：del_device.

        该接口用于删除设备实例。

        Args:
            **fields (Unpack[DelDeviceBody]): 必填参数为 device_sn。按 DelDeviceBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92770
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/del_device",
            json=self._checked_body(DelDeviceBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    async def fetch_device_log(
        self, **fields: Unpack[FetchDeviceLogBody]
    ) -> StatusResponse:
        """接口英文名：fetch_device_log.

        该接口用于上传设备日志。

        Args:
            **fields (Unpack[FetchDeviceLogBody]): 必填参数为 device_sn。按 FetchDeviceLogBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91475
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/fetch_device_log",
            json=self._checked_body(FetchDeviceLogBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    async def finish_open_id_migration(
        self, **fields: Unpack[FinishOpenIdMigrationBody]
    ) -> StatusResponse:
        """接口英文名：finish_openid_migration.

        该接口用于代开发应用设置迁移完成。

        Args:
            **fields (Unpack[FinishOpenIdMigrationBody]): 必填参数为 corp_id、open_id_type。按 FinishOpenIdMigrationBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96518
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/finish_openid_migration",
            json=self._checked_body(FinishOpenIdMigrationBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    async def get_account_balance(self) -> GetAccountBalanceResponse:
        """接口英文名：get_account_balance.

        该接口用于充值账户余额查询。

        Returns:
            GetAccountBalanceResponse: 包含 balance。

        Notes:
            https://developer.work.weixin.qq.com/document/path/100137
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/service/get_account_balance",
            credential="provider",
            result_processor=response_parser(GetAccountBalanceResponse),
        )

    async def get_admin_list(
        self, **fields: Unpack[GetAdminListBody]
    ) -> GetAdminListResponse:
        """接口英文名：get_admin_list.

        该接口用于获取应用的管理员列表。

        Args:
            **fields (Unpack[GetAdminListBody]): 必填参数为 auth_corp_id、agent_id。按 GetAdminListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetAdminListResponse: 包含 admin。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90791
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/get_admin_list",
            json=self._checked_body(GetAdminListBody, fields),
            credential="suite",
            result_processor=response_parser(GetAdminListResponse),
        )

    async def get_app_qr_code(
        self, **fields: Unpack[GetAppQrCodeBody]
    ) -> Union[bytes, StatusResponse]:
        """接口英文名：get_app_qrcode.

        该接口用于获取应用二维码。

        Args:
            **fields (Unpack[GetAppQrCodeBody]): 按 GetAppQrCodeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            Union[bytes, StatusResponse]: 返回二维码图片字节或含图片地址的 StatusResponse。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95430
        """
        self.client._require_role("third-party")
        if "suite_id" in fields:
            raise ValueError("Configure suite_id on the third-party client")
        return await self._arequest(
            "POST",
            "/cgi-bin/service/get_app_qrcode",
            json=self._checked_body(
                GetAppQrCodeRequestBody,
                {"suite_id": self.client._require_credential("suite_id"), **fields},
            ),
            credential="suite",
            allow_binary=True,
            response_decoder=self.client.response_decoder.download,
            result_processor=self._downloads(
                media_response_parser(StatusResponse), "qrcode"
            ),
        )

    async def get_auth_info(self) -> GetAuthInfoResponse:
        """接口英文名：get_auth_info.

        该接口用于查询授权企业的应用授权信息。

        Returns:
            GetAuthInfoResponse: 包含 dealer_corp_info、auth_corp_info、auth_info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90604
        """
        self.client._require_role("third-party")
        return await self._arequest(
            "POST",
            "/cgi-bin/service/get_auth_info",
            json=self.client._corp_authorization(),
            credential="suite",
            result_processor=response_parser(GetAuthInfoResponse),
        )

    async def get_corp_token(self) -> AccessTokenResponse:
        """接口英文名：get_corp_token.

        该接口用于获取第三方应用在授权企业的调用凭据。

        Returns:
            AccessTokenResponse: 保留微信返回的业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90605
        """
        self.client._require_role("third-party")
        return await self._arequest(
            "POST",
            "/cgi-bin/service/get_corp_token",
            json=self.client._corp_authorization(),
            credential="suite",
            result_processor=response_parser(AccessTokenResponse),
        )

    async def get_customized_auth_url(
        self, **fields: Unpack[GetCustomizedAuthUrlBody]
    ) -> GetCustomizedAuthUrlResponse:
        """接口英文名：get_customized_auth_url.

        该接口用于获取带参授权链接。

        Args:
            **fields (Unpack[GetCustomizedAuthUrlBody]): 必填参数为 state、template_id_list。按 GetCustomizedAuthUrlBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetCustomizedAuthUrlResponse: 包含 qr_code_url、expires_in。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98744
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/get_customized_auth_url",
            json=self._checked_body(GetCustomizedAuthUrlBody, fields),
            credential="provider",
            result_processor=response_parser(GetCustomizedAuthUrlResponse),
        )

    async def get_device_auth_info(
        self, **fields: Unpack[GetDeviceAuthInfoBody]
    ) -> GetDeviceAuthInfoResponse:
        """接口英文名：get_device_auth_info.

        该接口用于查询设备绑定信息。

        Args:
            **fields (Unpack[GetDeviceAuthInfoBody]): 必填参数为 device_sn。按 GetDeviceAuthInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetDeviceAuthInfoResponse: 包含 auth_corp_info、device_info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90753
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/get_device_auth_info",
            json=self._checked_body(GetDeviceAuthInfoBody, fields),
            credential="provider",
            result_processor=response_parser(GetDeviceAuthInfoResponse),
        )

    async def get_login_info(
        self, **fields: Unpack[GetLoginInfoBody]
    ) -> GetLoginInfoResponse:
        """接口英文名：get_login_info.

        该接口用于获取登录服务商网站的用户信息。

        Args:
            **fields (Unpack[GetLoginInfoBody]): 必填参数为 auth_code。按 GetLoginInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetLoginInfoResponse: 包含 user_type、user_info、corp_info、agent 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91125
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/get_login_info",
            json=self._checked_body(GetLoginInfoBody, fields),
            credential="provider",
            token_param="access_token",
            result_processor=response_parser(GetLoginInfoResponse),
        )

    async def get_order(self, **fields: Unpack[GetOrderBody]) -> GetOrderResponse:
        """接口英文名：get_order.

        该接口用于获取订单详情。

        Args:
            **fields (Unpack[GetOrderBody]): 必填参数为 order_id。按 GetOrderBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetOrderResponse: 包含 order_id、order_status、order_type、paid_corp_id 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91909
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/get_order",
            json=self._checked_body(GetOrderBody, fields),
            credential="suite",
            result_processor=response_parser(GetOrderResponse),
        )

    async def get_order_list(
        self, **fields: Unpack[GetOrderListBody]
    ) -> GetOrderListResponse:
        """接口英文名：get_order_list.

        该接口用于获取订单列表。

        Args:
            **fields (Unpack[GetOrderListBody]): 必填参数为 start_time、end_time。按 GetOrderListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetOrderListResponse: 包含 order_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91910
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/get_order_list",
            json=self._checked_body(GetOrderListBody, fields),
            credential="suite",
            result_processor=response_parser(GetOrderListResponse),
        )

    async def get_permanent_code(
        self, *, auth_code: str, **fields: JSONValue
    ) -> GetPermanentCodeResponse:
        """接口英文名：get_permanent_code.

        该接口用于获取企业永久授权码。

        Args:
            auth_code (str): 企业完成授权后供服务商换取永久授权码的临时授权码。
            **fields (JSONValue): 按微信字段名传入 JSON 请求体，嵌套对象使用字典。

        Returns:
            GetPermanentCodeResponse: 包含 access_token、expires_in、permanent_code、dealer_corp_info 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90603
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/get_permanent_code",
            json=self._checked_body(
                GetPermanentCodeRequestBody, {"auth_code": auth_code, **fields}
            ),
            credential="suite",
            result_processor=response_parser(GetPermanentCodeResponse),
        )

    async def get_pre_auth_code(self) -> GetPreAuthCodeResponse:
        """接口英文名：get_pre_auth_code.

        该接口用于获取预授权码。

        Returns:
            GetPreAuthCodeResponse: 包含 pre_auth_code、expires_in。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90601
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/service/get_pre_auth_code",
            credential="suite",
            allow_retry=False,
            result_processor=response_parser(GetPreAuthCodeResponse),
        )

    async def get_provider_token(self) -> ProviderTokenResponse:
        """接口英文名：get_provider_token.

        该接口用于获取服务商的接口调用凭据。

        Returns:
            ProviderTokenResponse: 保留微信返回的业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91200
        """
        self.client._require_role("provider")
        return await self._arequest(
            "POST",
            "/cgi-bin/service/get_provider_token",
            json=ProviderTokenRequest(
                corp_id=self.client._require_credential("corp_id"),
                provider_secret=self.client._require_credential("provider_secret"),
            ).to_payload(),
            credential=None,
            result_processor=response_parser(ProviderTokenResponse),
        )

    async def get_register_code(
        self, **fields: Unpack[GetRegisterCodeBody]
    ) -> GetRegisterCodeResponse:
        """接口英文名：get_register_code.

        该接口用于获取注册码。

        Args:
            **fields (Unpack[GetRegisterCodeBody]): 必填参数为 template_id。按 GetRegisterCodeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetRegisterCodeResponse: 包含 register_code、expires_in。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90581
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/get_register_code",
            json=self._checked_body(GetRegisterCodeBody, fields),
            credential="provider",
            result_processor=response_parser(GetRegisterCodeResponse),
        )

    async def get_register_info(
        self, **fields: Unpack[GetRegisterInfoBody]
    ) -> GetRegisterInfoResponse:
        """接口英文名：get_register_info.

        该接口用于查询注册状态。

        Args:
            **fields (Unpack[GetRegisterInfoBody]): 必填参数为 register_code。按 GetRegisterInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetRegisterInfoResponse: 包含 corp_id、contact_sync、auth_user_info、state 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90582
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/get_register_info",
            json=self._checked_body(GetRegisterInfoBody, fields),
            credential="provider",
            result_processor=response_parser(GetRegisterInfoResponse),
        )

    async def get_suite_token(self) -> SuiteTokenResponse:
        """接口英文名：get_suite_token.

        该接口用于获取第三方应用或代开发模板的调用凭据。

        Returns:
            SuiteTokenResponse: 保留微信返回的业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90600
        """
        self.client._require_role("third-party")
        return await self._arequest(
            "POST",
            "/cgi-bin/service/get_suite_token",
            json=self.client._suite_credentials(),
            credential=None,
            result_processor=response_parser(SuiteTokenResponse),
        )

    async def get_user_info_3rd(self, *, code: str) -> GetUserInfo3rdResponse:
        """接口英文名：getuserinfo3rd.

        该接口用于获取访问用户身份。

        Args:
            code (str): 用户完成网页授权后取得的临时授权码。

        Returns:
            GetUserInfo3rdResponse: 包含 corp_id、user_id、device_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91711
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/service/getuserinfo3rd",
            params=CodeParams(code=code).to_payload(),
            credential="suite",
            allow_retry=False,
            result_processor=response_parser(GetUserInfo3rdResponse),
        )

    async def list_device(self, **fields: Unpack[ListDeviceBody]) -> ListDeviceResponse:
        """接口英文名：list_device.

        该接口用于获取设备列表。

        Args:
            **fields (Unpack[ListDeviceBody]): 按 ListDeviceBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListDeviceResponse: 包含 device_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91346
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/list_device",
            json=wire_body(ListDeviceBody, fields),
            credential="provider",
            result_processor=response_parser(ListDeviceResponse),
        )

    async def prolong_try(self, **fields: Unpack[ProlongTryBody]) -> ProlongTryResponse:
        """接口英文名：prolong_try.

        该接口用于延长试用期。

        Args:
            **fields (Unpack[ProlongTryBody]): 必填参数为 buyer_corp_id、prolong_days。按 ProlongTryBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ProlongTryResponse: 包含 try_end_time。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91913
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/prolong_try",
            json=self._checked_body(ProlongTryBody, fields),
            credential="suite",
            result_processor=response_parser(ProlongTryResponse),
        )

    async def reset_secret_no(
        self, **fields: Unpack[ResetSecretNoBody]
    ) -> StatusResponse:
        """接口英文名：reset_secret_no.

        该接口用于重置设备SecretNo。

        Args:
            **fields (Unpack[ResetSecretNoBody]): 必填参数为 device_sn。按 ResetSecretNoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90631
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/reset_secret_no",
            json=self._checked_body(ResetSecretNoBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    async def set_printer_support_state(
        self, **fields: Unpack[SetPrinterSupportStateBody]
    ) -> StatusResponse:
        """接口英文名：set_printer_support_state.

        该接口用于设置打印机支持状态。

        Args:
            **fields (Unpack[SetPrinterSupportStateBody]): 必填参数为 device_sn、not_supported_printer。按 SetPrinterSupportStateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92782
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/set_printer_support_state",
            json=self._checked_body(SetPrinterSupportStateBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    async def set_school_config(
        self, **fields: Unpack[SetSchoolConfigBody]
    ) -> StatusResponse:
        """接口英文名：set_school_config.

        该接口用于设置企业相关配置。

        Args:
            **fields (Unpack[SetSchoolConfigBody]): 按 SetSchoolConfigBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92821
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/set_school_config",
            json=wire_body(SetSchoolConfigBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def set_session_info(
        self, **fields: Unpack[SetSessionInfoBody]
    ) -> StatusResponse:
        """接口英文名：set_session_info.

        该接口用于设置授权配置。

        Args:
            **fields (Unpack[SetSessionInfoBody]): 必填参数为 pre_auth_code、session_info。按 SetSessionInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90602
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/set_session_info",
            json=self._checked_body(SetSessionInfoBody, fields),
            credential="suite",
            result_processor=response_parser(StatusResponse),
        )

    corpid_to_opencorpid = corp_id_to_open_corp_id
    finish_openid_migration = finish_open_id_migration
    get_app_qrcode = get_app_qr_code
    getuserinfo3rd = get_user_info_3rd
