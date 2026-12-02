# Generated from src/work/api/security/trust_device.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.security.trust_device import (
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


class TrustDeviceAPI(WorkAPI):
    async def approve(self, **fields: Unpack[ApproveBody]) -> ApproveResponse:
        """接口英文名：approve

        该接口用于确认为可信设备。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ApproveBody]
        :returns: ApproveResponse 对象，保留微信返回的业务字段。
        :rtype: ApproveResponse

        https://developer.work.weixin.qq.com/document/path/98920
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/security/trustdevice/approve",
            json=self._checked_body(ApproveBody, fields),
            result_processor=response_parser(ApproveResponse),
        )

    async def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete

        该接口用于删除设备信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/98920
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/security/trustdevice/delete",
            json=self._checked_body(DeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_by_user(self, **fields: Unpack[GetByUserBody]) -> GetByUserResponse:
        """接口英文名：get_by_user

        该接口用于获取成员使用设备。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetByUserBody]
        :returns: GetByUserResponse 对象，保留微信返回的业务字段。
        :rtype: GetByUserResponse

        https://developer.work.weixin.qq.com/document/path/98920
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/security/trustdevice/get_by_user",
            json=self._checked_body(GetByUserBody, fields),
            result_processor=response_parser(GetByUserResponse),
        )

    async def import_(self, **fields: Unpack[ImportBody]) -> ImportResponse:
        """接口英文名：import

        该接口用于导入可信企业设备。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ImportBody]
        :returns: ImportResponse 对象，保留微信返回的业务字段。
        :rtype: ImportResponse

        https://developer.work.weixin.qq.com/document/path/98920
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/security/trustdevice/import",
            json=self._checked_body(ImportBody, fields),
            result_processor=response_parser(ImportResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list

        该接口用于获取设备信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListBody]
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/98920
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/security/trustdevice/list",
            json=self._checked_body(ListBody, fields),
            result_processor=response_parser(ListResponse),
        )

    async def reject(self, **fields: Unpack[RejectBody]) -> RejectResponse:
        """接口英文名：reject

        该接口用于驳回可信设备申请。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[RejectBody]
        :returns: RejectResponse 对象，保留微信返回的业务字段。
        :rtype: RejectResponse

        https://developer.work.weixin.qq.com/document/path/98920
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/security/trustdevice/reject",
            json=self._checked_body(RejectBody, fields),
            result_processor=response_parser(RejectResponse),
        )


TrustdeviceAPI = TrustDeviceAPI
