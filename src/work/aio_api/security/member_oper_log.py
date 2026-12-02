# Generated from src/work/api/security/member_oper_log.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.security.member_oper_log import ListBody, ListResponse


class MemberOperLogAPI(WorkAPI):
    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list

        该接口用于获取成员操作记录。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListBody]
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/100178
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/security/member_oper_log/list",
            json=self._checked_body(ListBody, fields),
            result_processor=response_parser(ListResponse),
        )
