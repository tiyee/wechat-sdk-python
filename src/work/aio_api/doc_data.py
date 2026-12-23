# Generated from src/work/api/doc_data.py by tools/generate_aio_api.py.
"""企业微信文档数据接口."""

from typing_extensions import Unpack

from ...core.models import JSONValue, validate_json_object
from ...core.responses import response_parser
from .._field_names import wire_body
from ..models.doc_data import (
    GetAuthInfoResponse,
    GetAuthUserListBody,
    GetAuthUserListResponse,
)
from . import WorkAPI


class DocDataAPI(WorkAPI):
    """企业微信文档数据接口."""

    async def get_auth_info(self, **fields: JSONValue) -> GetAuthInfoResponse:
        """接口英文名：get_auth_info.

        该接口用于获取文件内容存档授权信息。

        自建应用、代开发应用暂不支持此接口。

        Args:
            **fields (JSONValue): 按微信字段名传入 JSON 请求体，嵌套对象使用字典。

        Returns:
            GetAuthInfoResponse: 包含 status、auth_scope、begin_time、end_time 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101488
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/docdata/get_auth_info",
            json=validate_json_object(fields),
            unsupported=("self-built", "customized"),
            result_processor=response_parser(GetAuthInfoResponse),
        )

    async def get_auth_user_list(
        self, **fields: Unpack[GetAuthUserListBody]
    ) -> GetAuthUserListResponse:
        """接口英文名：get_auth_user_list.

        该接口用于获取文件内容存档授权成员列表。

        Args:
            **fields (Unpack[GetAuthUserListBody]): 按 GetAuthUserListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetAuthUserListResponse: 包含 auth_user_list、next_cursor、has_more。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101873
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/docdata/get_auth_user_list",
            json=wire_body(GetAuthUserListBody, fields),
            result_processor=response_parser(GetAuthUserListResponse),
        )


DocdataAPI = DocDataAPI
