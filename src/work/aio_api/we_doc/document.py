# Generated from src/work/api/we_doc/document.py by tools/generate_aio_api.py.
"""企业微信微文档接口."""

from typing import Optional

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ...models.we_doc.document import (
    BatchUpdateBody,
    GetBody,
    GetResponse,
)
from .. import WorkAPI


class DocumentAPI(WorkAPI):
    """企业微信微文档接口."""

    async def batch_update(
        self, *, verison: Optional[int] = None, **fields: Unpack[BatchUpdateBody]
    ) -> StatusResponse:
        """接口英文名：batch_update.

        该接口用于编辑文档内容。

        Args:
            verison (Optional[int]): 兼容旧版 SDK 的文档版本参数，等同于 version。
            **fields (Unpack[BatchUpdateBody]): 必填参数为 doc_id、requests。按 BatchUpdateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：get.

        该接口用于获取文档数据。

        Args:
            **fields (Unpack[GetBody]): 必填参数为 doc_id。按 GetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetResponse: 包含 version、document。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101161
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/document/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )
