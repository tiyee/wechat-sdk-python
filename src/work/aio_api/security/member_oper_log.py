# Generated from src/work/api/security/member_oper_log.py by tools/generate_aio_api.py.
"""企业微信安全成员操作日志接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ...models.security.member_oper_log import (
    ListBody,
    ListResponse,
)
from .. import WorkAPI


class MemberOperLogAPI(WorkAPI):
    """企业微信安全成员操作日志接口."""

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取成员操作记录。

        Args:
            **fields (Unpack[ListBody]): 必填参数为 start_time、end_time。按 ListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListResponse: 包含 has_more、next_cursor、record_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/100178
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/security/member_oper_log/list",
            json=self._checked_body(ListBody, fields),
            result_processor=response_parser(ListResponse),
        )
