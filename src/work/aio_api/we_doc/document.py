# Generated from src/work/api/we_doc/document.py by tools/generate_aio_api.py.
from typing import Optional

from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.we_doc.document import BatchUpdateBody, GetBody, GetResponse


class DocumentAPI(WorkAPI):
    async def batch_update(
        self, *, verison: Optional[int] = None, **fields: Unpack[BatchUpdateBody]
    ) -> StatusResponse:
        """接口英文名：batch_update

        该接口用于编辑文档内容。

        :param verison: 兼容旧版 SDK 的文档版本参数，等同于 version。
        :type verison: Optional[int]
        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BatchUpdateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/97626
        """
        if verison is not None:
            if "version" in fields and fields["version"] != verison:
                raise ValueError(
                    "version and verison must match when both are supplied"
                )
            fields["version"] = verison
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/document/batch_update",
            json=self._checked_body(BatchUpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get

        该接口用于获取文档数据。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetBody]
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/101161
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/document/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )
