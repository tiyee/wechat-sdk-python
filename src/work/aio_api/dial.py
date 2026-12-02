# Generated from src/work/api/dial.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.dial import GetDialRecordBody, GetDialRecordResponse


class DialAPI(WorkAPI):
    async def get_dial_record(
        self, **fields: Unpack[GetDialRecordBody]
    ) -> GetDialRecordResponse:
        """接口英文名：get_dial_record

        该接口用于获取公费电话拨打记录。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetDialRecordBody]
        :returns: GetDialRecordResponse 对象，保留微信返回的业务字段。
        :rtype: GetDialRecordResponse

        https://developer.work.weixin.qq.com/document/path/93662
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/dial/get_dial_record",
            json=wire_body(GetDialRecordBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetDialRecordResponse),
        )
