# Generated from src/work/api/open_hw/model.py by tools/generate_aio_api.py.
"""企业微信硬件开放平台设备型号接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ...models.open_hw.model import (
    RegisterSnBody,
    RegisterSnResponse,
    UnregisterSnBody,
)
from .. import WorkAPI


class ModelAPI(WorkAPI):
    """企业微信硬件开放平台设备型号接口."""

    async def register_sn(self, **fields: Unpack[RegisterSnBody]) -> RegisterSnResponse:
        """接口英文名：register_sn.

        该接口用于录入设备。

        Args:
            **fields (Unpack[RegisterSnBody]): 必填参数为 device_sn。按 RegisterSnBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            RegisterSnResponse: 包含 qr_code。

        Notes:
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
        """接口英文名：unregister_sn.

        该接口用于删除设备。

        Args:
            **fields (Unpack[UnregisterSnBody]): 必填参数为 device_sn。按 UnregisterSnBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95981
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/openhw/model/unregister_sn",
            json=self._checked_body(UnregisterSnBody, fields),
            credential="model",
            result_processor=response_parser(StatusResponse),
        )
