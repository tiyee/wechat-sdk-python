# Generated from src/work/api/security/trust_device.py by tools/generate_aio_api.py.
"""企业微信安全可信设备接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ...models.security.trust_device import (
    ApproveBody,
    ApproveResponse,
    DeleteBody,
    GetByUserBody,
    GetByUserResponse,
    ImportBody,
    ImportResponse,
    ListBody,
    ListResponse,
    RejectBody,
    RejectResponse,
)
from .. import WorkAPI


class TrustDeviceAPI(WorkAPI):
    """企业微信安全可信设备接口."""

    async def approve(self, **fields: Unpack[ApproveBody]) -> ApproveResponse:
        """接口英文名：approve.

        该接口用于确认为可信设备。

        Args:
            **fields (Unpack[ApproveBody]): 必填参数为 device_code_list。按 ApproveBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ApproveResponse: 包含 success_list、fail_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98920
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/security/trustdevice/approve",
            json=self._checked_body(ApproveBody, fields),
            result_processor=response_parser(ApproveResponse),
        )

    async def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete.

        该接口用于删除设备信息。

        Args:
            **fields (Unpack[DeleteBody]): 必填参数为 type、device_code_list。按 DeleteBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98920
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/security/trustdevice/delete",
            json=self._checked_body(DeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_by_user(self, **fields: Unpack[GetByUserBody]) -> GetByUserResponse:
        """接口英文名：get_by_user.

        该接口用于获取成员使用设备。

        Args:
            **fields (Unpack[GetByUserBody]): 必填参数为 last_login_user_id、type。按 GetByUserBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetByUserResponse: 包含 device_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98920
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/security/trustdevice/get_by_user",
            json=self._checked_body(GetByUserBody, fields),
            result_processor=response_parser(GetByUserResponse),
        )

    async def import_(self, **fields: Unpack[ImportBody]) -> ImportResponse:
        """接口英文名：import.

        该接口用于导入可信企业设备。

        Args:
            **fields (Unpack[ImportBody]): 必填参数为 device_list。按 ImportBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ImportResponse: 包含 result。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98920
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/security/trustdevice/import",
            json=self._checked_body(ImportBody, fields),
            result_processor=response_parser(ImportResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取设备信息。

        Args:
            **fields (Unpack[ListBody]): 必填参数为 type。按 ListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListResponse: 包含 device_list、next_cursor。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98920
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/security/trustdevice/list",
            json=self._checked_body(ListBody, fields),
            result_processor=response_parser(ListResponse),
        )

    async def reject(self, **fields: Unpack[RejectBody]) -> RejectResponse:
        """接口英文名：reject.

        该接口用于驳回可信设备申请。

        Args:
            **fields (Unpack[RejectBody]): 必填参数为 device_code_list。按 RejectBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            RejectResponse: 包含 success_list、fail_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98920
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/security/trustdevice/reject",
            json=self._checked_body(RejectBody, fields),
            result_processor=response_parser(RejectResponse),
        )


TrustdeviceAPI = TrustDeviceAPI
