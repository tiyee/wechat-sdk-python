# Generated from src/work/api/dial.py by tools/generate_aio_api.py.
"""企业微信通话接口."""

from typing_extensions import Unpack

from ...core.responses import response_parser
from .._field_names import wire_body
from ..models.dial import GetDialRecordBody, GetDialRecordResponse
from . import WorkAPI


class DialAPI(WorkAPI):
    """企业微信通话接口."""

    async def get_dial_record(
        self, **fields: Unpack[GetDialRecordBody]
    ) -> GetDialRecordResponse:
        """接口英文名：get_dial_record.

        该接口用于获取公费电话拨打记录。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[GetDialRecordBody]): 按 GetDialRecordBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetDialRecordResponse: 包含 record。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93662
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/dial/get_dial_record",
            json=wire_body(GetDialRecordBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetDialRecordResponse),
        )
