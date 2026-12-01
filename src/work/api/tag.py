from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.tag import (
    AddtagusersBody,
    CreateBody,
    CreateResponse,
    DeltagusersBody,
    GetResponse,
    ListResponse,
    TagUsersResponse,
    UpdateBody,
)


class TagAPI(WorkAPI):
    def addtagusers(self, **fields: Unpack[AddtagusersBody]) -> TagUsersResponse:
        """接口英文名：addtagusers

        该接口用于增加标签成员。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[AddtagusersBody]
        :returns: TagUsersResponse 对象，保留微信返回的业务字段。
        :rtype: TagUsersResponse

        https://developer.work.weixin.qq.com/document/path/90214
        """
        return self._request(
            "POST",
            "/cgi-bin/tag/addtagusers",
            json=self._checked_body(AddtagusersBody, fields),
            result_processor=response_parser(TagUsersResponse),
        )

    def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create

        该接口用于创建标签。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[CreateBody]
        :returns: CreateResponse 对象，保留微信返回的业务字段。
        :rtype: CreateResponse

        https://developer.work.weixin.qq.com/document/path/90210
        """
        return self._request(
            "POST",
            "/cgi-bin/tag/create",
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(CreateResponse),
        )

    def delete(self, *, tagid: int) -> StatusResponse:
        """接口英文名：delete

        该接口用于删除标签。

        :type tagid: int
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90212
        """
        return self._request(
            "GET",
            "/cgi-bin/tag/delete",
            params={"tagid": tagid},
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    def deltagusers(self, **fields: Unpack[DeltagusersBody]) -> TagUsersResponse:
        """接口英文名：deltagusers

        该接口用于删除标签成员。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[DeltagusersBody]
        :returns: TagUsersResponse 对象，保留微信返回的业务字段。
        :rtype: TagUsersResponse

        https://developer.work.weixin.qq.com/document/path/90215
        """
        return self._request(
            "POST",
            "/cgi-bin/tag/deltagusers",
            json=self._checked_body(DeltagusersBody, fields),
            result_processor=response_parser(TagUsersResponse),
        )

    def get(self, *, tagid: int) -> GetResponse:
        """接口英文名：get

        该接口用于获取标签成员。

        :type tagid: int
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/90213
        """
        return self._request(
            "GET",
            "/cgi-bin/tag/get",
            params={"tagid": tagid},
            result_processor=response_parser(GetResponse),
        )

    def list(self) -> ListResponse:
        """接口英文名：list

        该接口用于获取标签列表。

        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/90216
        """
        return self._request(
            "GET", "/cgi-bin/tag/list", result_processor=response_parser(ListResponse)
        )

    def update(self, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update

        该接口用于更新标签名字。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[UpdateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90211
        """
        return self._request(
            "POST",
            "/cgi-bin/tag/update",
            json=self._checked_body(UpdateBody, fields),
            result_processor=response_parser(StatusResponse),
        )
