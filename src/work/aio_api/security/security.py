# Generated from src/work/api/security/security.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.aio_api.security.admin_oper_log import AdminOperLogAPI
from wechat_sdk.work.aio_api.security.member_oper_log import MemberOperLogAPI
from wechat_sdk.work.aio_api.security.trust_device import TrustDeviceAPI
from wechat_sdk.work.aio_api.security.vip import VipAPI
from wechat_sdk.work.models.security.security import (
    GetFileOperRecordBody,
    GetFileOperRecordResponse,
    GetScreenOperRecordBody,
    GetScreenOperRecordResponse,
    GetServerDomainIpResponse,
)


class SecurityAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.admin_oper_log = AdminOperLogAPI(client)
        self.member_oper_log = MemberOperLogAPI(client)
        self.trust_device = self.trustdevice = TrustDeviceAPI(client)
        self.vip = VipAPI(client)

    async def get_file_oper_record(
        self, **fields: Unpack[GetFileOperRecordBody]
    ) -> GetFileOperRecordResponse:
        """接口英文名：get_file_oper_record

        该接口用于查询成员的文件操作记录。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetFileOperRecordBody]
        :returns: GetFileOperRecordResponse 对象，保留微信返回的业务字段。
        :rtype: GetFileOperRecordResponse

        https://developer.work.weixin.qq.com/document/path/98079
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/security/get_file_oper_record",
            json=self._checked_body(GetFileOperRecordBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetFileOperRecordResponse),
        )

    async def get_screen_oper_record(
        self, **fields: Unpack[GetScreenOperRecordBody]
    ) -> GetScreenOperRecordResponse:
        """接口英文名：get_screen_oper_record

        该接口用于查询成员的截屏及录屏操作记录。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetScreenOperRecordBody]
        :returns: GetScreenOperRecordResponse 对象，保留微信返回的业务字段。
        :rtype: GetScreenOperRecordResponse

        https://developer.work.weixin.qq.com/document/path/100128
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/security/get_screen_oper_record",
            json=self._checked_body(GetScreenOperRecordBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetScreenOperRecordResponse),
        )

    async def get_server_domain_ip(self) -> GetServerDomainIpResponse:
        """接口英文名：get_server_domain_ip

        该接口用于获取企业微信域名IP信息。

        :returns: GetServerDomainIpResponse 对象，保留微信返回的业务字段。
        :rtype: GetServerDomainIpResponse

        https://developer.work.weixin.qq.com/document/path/100079
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/security/get_server_domain_ip",
            result_processor=response_parser(GetServerDomainIpResponse),
        )
