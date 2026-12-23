# Generated from src/work/api/kf/servicer.py by tools/generate_aio_api.py.
"""企业微信客服接待人员接口."""

from typing_extensions import Unpack

from ....core.request import renamed_keywords
from ....core.responses import response_parser
from ...models.kf.servicer import (
    AddBody,
    AddResponse,
    DelBody,
    DelResponse,
    ListResponse,
)
from ...models.query import OpenKfIdParams
from .. import WorkAPI


class ServicerAPI(WorkAPI):
    """企业微信客服接待人员接口."""

    async def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add.

        该接口用于添加接待人员。

        Args:
            **fields (Unpack[AddBody]): 必填参数为 open_kf_id。按 AddBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddResponse: 包含 result_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94646
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/servicer/add",
            json=self._checked_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    async def del_(self, **fields: Unpack[DelBody]) -> DelResponse:
        """接口英文名：del.

        该接口用于删除接待人员。

        Args:
            **fields (Unpack[DelBody]): 必填参数为 open_kf_id。按 DelBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            DelResponse: 包含 result_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94647
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/servicer/del",
            json=self._checked_body(DelBody, fields),
            result_processor=response_parser(DelResponse),
        )

    @renamed_keywords(open_kfid="open_kf_id")
    async def list(self, *, open_kf_id: str) -> ListResponse:
        """接口英文名：list.

        该接口用于获取接待人员列表。

        Args:
            open_kf_id (str): 要查询接待人员的微信客服账号 ID。

        Returns:
            ListResponse: 包含 servicer_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94645
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/kf/servicer/list",
            params=OpenKfIdParams(open_kf_id=open_kf_id).to_payload(),
            result_processor=response_parser(ListResponse),
        )
