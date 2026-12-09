# Generated from src/work/api/kf/servicer.py by tools/generate_aio_api.py.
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
    async def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add

        该接口用于添加接待人员。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddBody]
        :returns: AddResponse 对象，保留微信返回的业务字段。
        :rtype: AddResponse

        https://developer.work.weixin.qq.com/document/path/94646
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/kf/servicer/add",
            json=self._checked_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    async def del_(self, **fields: Unpack[DelBody]) -> DelResponse:
        """接口英文名：del

        该接口用于删除接待人员。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelBody]
        :returns: DelResponse 对象，保留微信返回的业务字段。
        :rtype: DelResponse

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
        """接口英文名：list

        该接口用于获取接待人员列表。

        :param open_kf_id: 要查询接待人员的微信客服账号 ID。
        :type open_kf_id: str
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/94645
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/kf/servicer/list",
            params=OpenKfIdParams(open_kf_id=open_kf_id).to_payload(),
            result_processor=response_parser(ListResponse),
        )
