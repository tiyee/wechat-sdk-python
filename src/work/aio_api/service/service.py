# Generated from src/work/api/service/service.py by tools/generate_aio_api.py.
from typing import Union

from typing_extensions import Unpack

from wechat_sdk.core.models import AccessTokenResponse, JSONValue, StatusResponse
from wechat_sdk.core.responses import media_response_parser, response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.aio_api.service.auth import AuthAPI
from wechat_sdk.work.aio_api.service.batch import BatchAPI
from wechat_sdk.work.aio_api.service.contact import ContactAPI
from wechat_sdk.work.aio_api.service.customer_acquisition import CustomerAcquisitionAPI
from wechat_sdk.work.aio_api.service.external_contact import ExternalContactAPI
from wechat_sdk.work.aio_api.service.media import MediaAPI
from wechat_sdk.work.aio_api.service.mini_program import MiniProgramAPI
from wechat_sdk.work.aio_api.service.school import SchoolAPI
from wechat_sdk.work.aio_api.service.v2 import V2API
from wechat_sdk.work.models.credentials import (
    ProviderTokenResponse,
    SuiteTokenResponse,
)
from wechat_sdk.work.models.service.service import (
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


class ServiceAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.auth = AuthAPI(client)
        self.batch = BatchAPI(client)
        self.contact = ContactAPI(client)
        self.customer_acquisition = CustomerAcquisitionAPI(client)
        self.external_contact = self.externalcontact = ExternalContactAPI(client)
        self.media = MediaAPI(client)
        self.mini_program = self.miniprogram = MiniProgramAPI(client)
        self.school = SchoolAPI(client)
        self.v2 = V2API(client)

    async def add_device(self, **fields: Unpack[AddDeviceBody]) -> AddDeviceResponse:
        """接口英文名：add_device

        该接口用于添加设备实例。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddDeviceBody]
        :returns: AddDeviceResponse 对象，保留微信返回的业务字段。
        :rtype: AddDeviceResponse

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
        """接口英文名：batch_auth

        该接口用于安装第三方应用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BatchAuthBody]
        :returns: BatchAuthResponse 对象，保留微信返回的业务字段。
        :rtype: BatchAuthResponse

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
        """接口英文名：corpid_to_opencorpid

        该接口用于corpid转换。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CorpIdToOpenCorpIdBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：del_contact_auth

        该接口用于取消授权通讯录应用。

        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92824
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/service/del_contact_auth",
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    async def del_device(self, **fields: Unpack[DelDeviceBody]) -> StatusResponse:
        """接口英文名：del_device

        该接口用于删除设备实例。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelDeviceBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：fetch_device_log

        该接口用于上传设备日志。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FetchDeviceLogBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：finish_openid_migration

        该接口用于代开发应用设置迁移完成。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FinishOpenIdMigrationBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：get_account_balance

        该接口用于充值账户余额查询。

        :returns: GetAccountBalanceResponse 对象，保留微信返回的业务字段。
        :rtype: GetAccountBalanceResponse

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
        """接口英文名：get_admin_list

        该接口用于获取应用的管理员列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetAdminListBody]
        :returns: GetAdminListResponse 对象，保留微信返回的业务字段。
        :rtype: GetAdminListResponse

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
        """接口英文名：get_app_qrcode

        该接口用于获取应用二维码。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetAppQrCodeBody]
        :returns: 返回二维码图片字节或含图片地址的 StatusResponse。
        :rtype: Union[bytes, StatusResponse]

        https://developer.work.weixin.qq.com/document/path/95430
        """
        self.client._require_role("third-party")
        if "suite_id" in fields:
            raise ValueError("Configure suite_id on the third-party client")
        return await self._arequest(
            "POST",
            "/cgi-bin/service/get_app_qrcode",
            json={
                "suite_id": self.client.suite_id,
                **wire_body(GetAppQrCodeBody, fields),
            },
            credential="suite",
            allow_binary=True,
            response_decoder=self.client.response_decoder.download,
            result_processor=self._downloads(
                media_response_parser(StatusResponse), "qrcode"
            ),
        )

    async def get_auth_info(self) -> GetAuthInfoResponse:
        """接口英文名：get_auth_info

        该接口用于查询授权企业的应用授权信息。

        :returns: GetAuthInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetAuthInfoResponse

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
        """接口英文名：get_corp_token

        该接口用于获取第三方应用在授权企业的调用凭据。

        :returns: AccessTokenResponse 对象，保留微信返回的业务字段。
        :rtype: AccessTokenResponse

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
        """接口英文名：get_customized_auth_url

        该接口用于获取带参授权链接。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetCustomizedAuthUrlBody]
        :returns: GetCustomizedAuthUrlResponse 对象，保留微信返回的业务字段。
        :rtype: GetCustomizedAuthUrlResponse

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
        """接口英文名：get_device_auth_info

        该接口用于查询设备绑定信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetDeviceAuthInfoBody]
        :returns: GetDeviceAuthInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetDeviceAuthInfoResponse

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
        """接口英文名：get_login_info

        该接口用于获取登录服务商网站的用户信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetLoginInfoBody]
        :returns: GetLoginInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetLoginInfoResponse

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
        """接口英文名：get_order

        该接口用于获取订单详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetOrderBody]
        :returns: GetOrderResponse 对象，保留微信返回的业务字段。
        :rtype: GetOrderResponse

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
        """接口英文名：get_order_list

        该接口用于获取订单列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetOrderListBody]
        :returns: GetOrderListResponse 对象，保留微信返回的业务字段。
        :rtype: GetOrderListResponse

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
        """接口英文名：get_permanent_code

        该接口用于获取企业永久授权码。

        :type auth_code: str
        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: GetPermanentCodeResponse 对象，保留微信返回的业务字段。
        :rtype: GetPermanentCodeResponse

        https://developer.work.weixin.qq.com/document/path/90603
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/get_permanent_code",
            json={"auth_code": auth_code, **fields},
            credential="suite",
            result_processor=response_parser(GetPermanentCodeResponse),
        )

    async def get_pre_auth_code(self) -> GetPreAuthCodeResponse:
        """接口英文名：get_pre_auth_code

        该接口用于获取预授权码。

        :returns: GetPreAuthCodeResponse 对象，保留微信返回的业务字段。
        :rtype: GetPreAuthCodeResponse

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
        """接口英文名：get_provider_token

        该接口用于获取服务商的接口调用凭据。

        :returns: ProviderTokenResponse 对象，保留微信返回的业务字段。
        :rtype: ProviderTokenResponse

        https://developer.work.weixin.qq.com/document/path/91200
        """
        self.client._require_role("provider")
        return await self._arequest(
            "POST",
            "/cgi-bin/service/get_provider_token",
            json={
                "corpid": self.client._require_credential("corp_id"),
                "provider_secret": self.client._require_credential("provider_secret"),
            },
            credential=None,
            result_processor=response_parser(ProviderTokenResponse),
        )

    async def get_register_code(
        self, **fields: Unpack[GetRegisterCodeBody]
    ) -> GetRegisterCodeResponse:
        """接口英文名：get_register_code

        该接口用于获取注册码。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetRegisterCodeBody]
        :returns: GetRegisterCodeResponse 对象，保留微信返回的业务字段。
        :rtype: GetRegisterCodeResponse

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
        """接口英文名：get_register_info

        该接口用于查询注册状态。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetRegisterInfoBody]
        :returns: GetRegisterInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetRegisterInfoResponse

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
        """接口英文名：get_suite_token

        该接口用于获取第三方应用或代开发模板的调用凭据。

        :returns: SuiteTokenResponse 对象，保留微信返回的业务字段。
        :rtype: SuiteTokenResponse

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
        """接口英文名：getuserinfo3rd

        该接口用于获取访问用户身份。

        :type code: str
        :returns: GetUserInfo3rdResponse 对象，保留微信返回的业务字段。
        :rtype: GetUserInfo3rdResponse

        https://developer.work.weixin.qq.com/document/path/91711
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/service/getuserinfo3rd",
            params={"code": code},
            credential="suite",
            allow_retry=False,
            result_processor=response_parser(GetUserInfo3rdResponse),
        )

    async def list_device(self, **fields: Unpack[ListDeviceBody]) -> ListDeviceResponse:
        """接口英文名：list_device

        该接口用于获取设备列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListDeviceBody]
        :returns: ListDeviceResponse 对象，保留微信返回的业务字段。
        :rtype: ListDeviceResponse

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
        """接口英文名：prolong_try

        该接口用于延长试用期。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ProlongTryBody]
        :returns: ProlongTryResponse 对象，保留微信返回的业务字段。
        :rtype: ProlongTryResponse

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
        """接口英文名：reset_secret_no

        该接口用于重置设备SecretNo。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ResetSecretNoBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：set_printer_support_state

        该接口用于设置打印机支持状态。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetPrinterSupportStateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：set_school_config

        该接口用于设置企业相关配置。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetSchoolConfigBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：set_session_info

        该接口用于设置授权配置。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetSessionInfoBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
