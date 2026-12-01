from typing import Optional

from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.exmail.group import (
    CreateBody,
    DeleteBody,
    GetResponse,
    SearchResponse,
    UpdateBody,
)


class GroupAPI(WorkAPI):
    def create(self, **fields: Unpack[CreateBody]) -> StatusResponse:
        """接口英文名：create

        该接口用于创建邮件群组。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[CreateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/95510
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/group/create",
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def delete(self, **fields: Unpack[DeleteBody]) -> StatusResponse:
        """接口英文名：delete

        该接口用于删除邮件群组。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[DeleteBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/97996
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/group/delete",
            json=self._checked_body(DeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def get(self, *, groupid: str) -> GetResponse:
        """接口英文名：get

        该接口用于获取邮件群组详情。

        :type groupid: str
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/97997
        """
        return self._request(
            "GET",
            "/cgi-bin/exmail/group/get",
            params={"groupid": groupid},
            result_processor=response_parser(GetResponse),
        )

    def search(self, *, fuzzy: int, groupid: Optional[str] = None) -> SearchResponse:
        """接口英文名：search

        该接口用于模糊搜索邮件群组。

        :type fuzzy: int
        :type groupid: Optional[str]
        :returns: SearchResponse 对象，保留微信返回的业务字段。
        :rtype: SearchResponse

        https://developer.work.weixin.qq.com/document/path/97998
        """
        return self._request(
            "GET",
            "/cgi-bin/exmail/group/search",
            params={"fuzzy": fuzzy, "groupid": groupid},
            result_processor=response_parser(SearchResponse),
        )

    def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update

        该接口用于更新邮件群组。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[UpdateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/97995
        """
        return self._request(
            "POST",
            "/cgi-bin/exmail/group/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
