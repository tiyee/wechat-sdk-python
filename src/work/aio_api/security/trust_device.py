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
            **fields (Unpack[ApproveBody]): ApproveBody 定义的关键字参数。
                device_code_list: 必填。设备编码列表。

        Returns:
            ApproveResponse: 包含 success_list、fail_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[DeleteBody]): DeleteBody 定义的关键字参数。
                type: 必填。查询设备类型，1-可信企业设备 2-未知设备 3-可信个人设备。
                device_code_list: 必填。设备编码列表。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetByUserBody]): GetByUserBody 定义的关键字参数。
                last_login_user_id: 必填。最后登录的成员userid，协议字段 last_login_userid。
                type: 必填。查询设备类型，1-可信企业设备 2-未知设备 3-可信个人设备。

        Returns:
            GetByUserResponse: 包含 device_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[ImportBody]): ImportBody 定义的关键字参数。
                device_list: 必填。可信设备列表。每项须含 system。

        Returns:
            ImportResponse: 包含 result。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[ListBody]): ListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                type: 必填。查询设备类型，1-可信企业设备 2-未知设备 3-可信个人设备。
                cursor: 分页cursor,用于获取分页数据。
                limit: 查询返回的最大记录数，最高不超过100，默认为100。

        Returns:
            ListResponse: 包含 device_list、next_cursor。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[RejectBody]): RejectBody 定义的关键字参数。
                device_code_list: 必填。设备编码列表。

        Returns:
            RejectResponse: 包含 success_list、fail_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
