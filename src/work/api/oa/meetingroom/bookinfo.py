from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.oa.meetingroom.bookinfo import GetBody, GetResponse


class BookinfoAPI(WorkAPI):
    def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get

        该接口用于根据会议室预定ID查询预定详情。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[GetBody]
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/93620
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/meetingroom/bookinfo/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )
