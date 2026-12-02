# Generated from src/work/api/we_drive/vip.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.we_drive.vip import (
    BatchAddBody,
    BatchAddResponse,
    BatchDelBody,
    BatchDelResponse,
    ListBody,
    ListResponse,
)


class VipAPI(WorkAPI):
    async def batch_add(self, **fields: Unpack[BatchAddBody]) -> BatchAddResponse:
        """接口英文名：batch_add

        该接口用于分配高级功能账号。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BatchAddBody]
        :returns: BatchAddResponse 对象，保留微信返回的业务字段。
        :rtype: BatchAddResponse

        https://developer.work.weixin.qq.com/document/path/99512
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/vip/batch_add",
            json=self._checked_body(BatchAddBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(BatchAddResponse),
        )

    async def batch_del(self, **fields: Unpack[BatchDelBody]) -> BatchDelResponse:
        """接口英文名：batch_del

        该接口用于取消高级功能账号。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BatchDelBody]
        :returns: BatchDelResponse 对象，保留微信返回的业务字段。
        :rtype: BatchDelResponse

        https://developer.work.weixin.qq.com/document/path/99513
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/vip/batch_del",
            json=self._checked_body(BatchDelBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(BatchDelResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list

        该接口用于获取高级功能账号列表。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListBody]
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/99514
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/vip/list",
            json=wire_body(ListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListResponse),
        )
