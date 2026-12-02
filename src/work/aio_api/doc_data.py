# Generated from src/work/api/doc_data.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import JSONValue
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.doc_data import (
    GetAuthInfoResponse,
    GetAuthUserListBody,
    GetAuthUserListResponse,
)


class DocDataAPI(WorkAPI):
    async def get_auth_info(self, **fields: JSONValue) -> GetAuthInfoResponse:
        """接口英文名：get_auth_info

        该接口用于获取文件内容存档授权信息。

        自建应用、代开发应用暂不支持此接口。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: GetAuthInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetAuthInfoResponse

        https://developer.work.weixin.qq.com/document/path/101488
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/docdata/get_auth_info",
            json=fields,
            unsupported=("self-built", "customized"),
            result_processor=response_parser(GetAuthInfoResponse),
        )

    async def get_auth_user_list(
        self, **fields: Unpack[GetAuthUserListBody]
    ) -> GetAuthUserListResponse:
        """接口英文名：get_auth_user_list

        该接口用于获取文件内容存档授权成员列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetAuthUserListBody]
        :returns: GetAuthUserListResponse 对象，保留微信返回的业务字段。
        :rtype: GetAuthUserListResponse

        https://developer.work.weixin.qq.com/document/path/101873
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/docdata/get_auth_user_list",
            json=wire_body(GetAuthUserListBody, fields),
            result_processor=response_parser(GetAuthUserListResponse),
        )


DocdataAPI = DocDataAPI
