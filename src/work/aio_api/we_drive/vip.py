# Generated from src/work/api/we_drive/vip.py by tools/generate_aio_api.py.
"""企业微信微盘高级功能账号接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ..._field_names import wire_body
from ...models.we_drive.vip import (
    BatchAddBody,
    BatchAddResponse,
    BatchDelBody,
    BatchDelResponse,
    ListBody,
    ListResponse,
)
from .. import WorkAPI


class VipAPI(WorkAPI):
    """企业微信微盘高级功能账号接口."""

    async def batch_add(self, **fields: Unpack[BatchAddBody]) -> BatchAddResponse:
        """接口英文名：batch_add.

        该接口用于分配高级功能账号。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[BatchAddBody]): 必填参数为 user_id_list。按 BatchAddBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BatchAddResponse: 包含 succ_user_id_list、fail_user_id_list。

        Notes:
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
        """接口英文名：batch_del.

        该接口用于取消高级功能账号。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[BatchDelBody]): 必填参数为 user_id_list。按 BatchDelBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BatchDelResponse: 包含 succ_user_id_list、fail_user_id_list。

        Notes:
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
        """接口英文名：list.

        该接口用于获取高级功能账号列表。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[ListBody]): 按 ListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListResponse: 包含 has_more、next_cursor、user_id_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99514
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/vip/list",
            json=wire_body(ListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListResponse),
        )
