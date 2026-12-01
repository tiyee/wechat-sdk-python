from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.security.member_oper_log import ListBody, ListResponse


class MemberOperLogAPI(WorkAPI):
    def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list

        该接口用于获取成员操作记录。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[ListBody]
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/100178
        """
        return self._request(
            "POST",
            "/cgi-bin/security/member_oper_log/list",
            json=self._checked_body(ListBody, fields),
            result_processor=response_parser(ListResponse),
        )
