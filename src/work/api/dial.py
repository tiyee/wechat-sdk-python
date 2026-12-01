from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.dial import GetDialRecordBody, GetDialRecordResponse


class DialAPI(WorkAPI):
    def get_dial_record(
        self, **fields: Unpack[GetDialRecordBody]
    ) -> GetDialRecordResponse:
        """接口英文名：get_dial_record

        该接口用于获取公费电话拨打记录。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[GetDialRecordBody]
        :returns: GetDialRecordResponse 对象，保留微信返回的业务字段。
        :rtype: GetDialRecordResponse

        https://developer.work.weixin.qq.com/document/path/93662
        """
        return self._request(
            "POST",
            "/cgi-bin/dial/get_dial_record",
            json=fields,
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetDialRecordResponse),
        )
