# Generated from src/work/api/open_hw/model.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.open_hw.model import (
    RegisterSnBody,
    RegisterSnResponse,
    UnregisterSnBody,
)


class ModelAPI(WorkAPI):
    async def register_sn(self, **fields: Unpack[RegisterSnBody]) -> RegisterSnResponse:
        """接口英文名：register_sn

        该接口用于录入设备。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[RegisterSnBody]
        :returns: RegisterSnResponse 对象，保留微信返回的业务字段。
        :rtype: RegisterSnResponse

        https://developer.work.weixin.qq.com/document/path/95980
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/model/register_sn",
            json=self._checked_body(RegisterSnBody, fields),
            credential="model",
            result_processor=response_parser(RegisterSnResponse),
        )

    async def unregister_sn(self, **fields: Unpack[UnregisterSnBody]) -> StatusResponse:
        """接口英文名：unregister_sn

        该接口用于删除设备。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UnregisterSnBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/95981
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/model/unregister_sn",
            json=self._checked_body(UnregisterSnBody, fields),
            credential="model",
            result_processor=response_parser(StatusResponse),
        )
