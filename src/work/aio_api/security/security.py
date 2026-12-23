# Generated from src/work/api/security/security.py by tools/generate_aio_api.py.
"""企业微信安全接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ...models.security.security import (
    GetFileOperRecordBody,
    GetFileOperRecordResponse,
    GetScreenOperRecordBody,
    GetScreenOperRecordResponse,
    GetServerDomainIpResponse,
)
from .. import WorkAPI


class SecurityAPI(WorkAPI):
    """企业微信安全接口."""

    async def get_file_oper_record(
        self, **fields: Unpack[GetFileOperRecordBody]
    ) -> GetFileOperRecordResponse:
        """接口英文名：get_file_oper_record.

        该接口用于查询成员的文件操作记录。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[GetFileOperRecordBody]): 必填参数为 start_time、end_time。按 GetFileOperRecordBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetFileOperRecordResponse: 包含 has_more、next_cursor、record_list。

        Notes:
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
        """接口英文名：get_screen_oper_record.

        该接口用于查询成员的截屏及录屏操作记录。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[GetScreenOperRecordBody]): 必填参数为 start_time、end_time。按 GetScreenOperRecordBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetScreenOperRecordResponse: 包含 has_more、next_cursor、record_list。

        Notes:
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
        """接口英文名：get_server_domain_ip.

        该接口用于获取企业微信域名IP信息。

        Returns:
            GetServerDomainIpResponse: 包含 domain_list、ip_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/100079
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/security/get_server_domain_ip",
            result_processor=response_parser(GetServerDomainIpResponse),
        )
