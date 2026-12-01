from typing import List

from typing_extensions import Unpack

from wechat_sdk.core.models import JSONValue, StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.user import (
    CheckMemberAuthBody,
    CheckMemberAuthResponse,
    ConvertToOpenidResponse,
    ConvertToUseridResponse,
    CreateBody,
    CreateResponse,
    GetResponse,
    GetuseridBody,
    GetUseridByEmailBody,
    GetUseridByEmailResponse,
    GetuseridResponse,
    GetuserinfoResponse,
    ListIdBody,
    ListIdResponse,
    ListMemberAuthBody,
    ListMemberAuthResponse,
    ListResponse,
    ListSelectedTicketUserBody,
    ListSelectedTicketUserResponse,
    SimplelistResponse,
    TfaSuccBody,
    UpdateBody,
)


class UserAPI(WorkAPI):
    def authsucc(self, *, userid: str) -> StatusResponse:
        """接口英文名：authsucc

        该接口用于登录二次验证。

        :type userid: str
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90203
        """
        return self._request(
            "GET",
            "/cgi-bin/user/authsucc",
            params={"userid": userid},
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    def batchdelete(
        self, *, useridlist: List[str], **fields: JSONValue
    ) -> StatusResponse:
        """接口英文名：batchdelete

        该接口用于批量删除成员。

        :type useridlist: List[str]
        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90199
        """
        return self._request(
            "POST",
            "/cgi-bin/user/batchdelete",
            json={"useridlist": useridlist, **fields},
            result_processor=response_parser(StatusResponse),
        )

    def check_member_auth(
        self, **fields: Unpack[CheckMemberAuthBody]
    ) -> CheckMemberAuthResponse:
        """接口英文名：check_member_auth

        该接口用于查询成员用户是否已授权。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[CheckMemberAuthBody]
        :returns: CheckMemberAuthResponse 对象，保留微信返回的业务字段。
        :rtype: CheckMemberAuthResponse

        https://developer.work.weixin.qq.com/document/path/94514
        """
        return self._request(
            "POST",
            "/cgi-bin/user/check_member_auth",
            json=fields,
            result_processor=response_parser(CheckMemberAuthResponse),
        )

    def convert_to_openid(
        self, *, userid: str, **fields: JSONValue
    ) -> ConvertToOpenidResponse:
        """接口英文名：convert_to_openid

        该接口用于userid转openid。

        :type userid: str
        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: ConvertToOpenidResponse 对象，保留微信返回的业务字段。
        :rtype: ConvertToOpenidResponse

        https://developer.work.weixin.qq.com/document/path/90202
        """
        return self._request(
            "POST",
            "/cgi-bin/user/convert_to_openid",
            json={"userid": userid, **fields},
            result_processor=response_parser(ConvertToOpenidResponse),
        )

    def convert_to_userid(
        self, *, openid: str, **fields: JSONValue
    ) -> ConvertToUseridResponse:
        """接口英文名：convert_to_userid

        该接口用于openid转userid。

        :type openid: str
        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: ConvertToUseridResponse 对象，保留微信返回的业务字段。
        :rtype: ConvertToUseridResponse

        https://developer.work.weixin.qq.com/document/path/90202
        """
        return self._request(
            "POST",
            "/cgi-bin/user/convert_to_userid",
            json={"openid": openid, **fields},
            result_processor=response_parser(ConvertToUseridResponse),
        )

    def create(
        self, *, userid: str, name: str, **fields: Unpack[CreateBody]
    ) -> CreateResponse:
        """接口英文名：create

        该接口用于创建成员。

        :type userid: str
        :type name: str
        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[CreateBody]
        :returns: CreateResponse 对象，保留微信返回的业务字段。
        :rtype: CreateResponse

        https://developer.work.weixin.qq.com/document/path/90195
        """
        return self._request(
            "POST",
            "/cgi-bin/user/create",
            json={"userid": userid, "name": name, **fields},
            result_processor=response_parser(CreateResponse),
        )

    def delete(self, *, userid: str) -> StatusResponse:
        """接口英文名：delete

        该接口用于删除成员。

        :type userid: str
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90198
        """
        return self._request(
            "GET",
            "/cgi-bin/user/delete",
            params={"userid": userid},
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    def get(self, *, userid: str) -> GetResponse:
        """接口英文名：get

        该接口用于读取成员。

        :type userid: str
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/90196
        """
        return self._request(
            "GET",
            "/cgi-bin/user/get",
            params={"userid": userid},
            result_processor=response_parser(GetResponse),
        )

    def get_userid_by_email(
        self, **fields: Unpack[GetUseridByEmailBody]
    ) -> GetUseridByEmailResponse:
        """接口英文名：get_userid_by_email

        该接口用于邮箱获取userid。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[GetUseridByEmailBody]
        :returns: GetUseridByEmailResponse 对象，保留微信返回的业务字段。
        :rtype: GetUseridByEmailResponse

        https://developer.work.weixin.qq.com/document/path/95895
        """
        return self._request(
            "POST",
            "/cgi-bin/user/get_userid_by_email",
            json=self._checked_body(GetUseridByEmailBody, fields),
            result_processor=response_parser(GetUseridByEmailResponse),
        )

    def getuserid(self, **fields: Unpack[GetuseridBody]) -> GetuseridResponse:
        """接口英文名：getuserid

        该接口用于手机号获取userid。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[GetuseridBody]
        :returns: GetuseridResponse 对象，保留微信返回的业务字段。
        :rtype: GetuseridResponse

        https://developer.work.weixin.qq.com/document/path/95402
        """
        return self._request(
            "POST",
            "/cgi-bin/user/getuserid",
            json=self._checked_body(GetuseridBody, fields),
            result_processor=response_parser(GetuseridResponse),
        )

    def getuserinfo(self, *, code: str) -> GetuserinfoResponse:
        """接口英文名：getuserinfo

        该接口用于通过授权码获取企业成员身份。

        :type code: str
        :returns: GetuserinfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetuserinfoResponse

        https://developer.work.weixin.qq.com/document/path/91193
        """
        return self._request(
            "GET",
            "/cgi-bin/user/getuserinfo",
            params={"code": code},
            allow_retry=False,
            result_processor=response_parser(GetuserinfoResponse),
        )

    def list(self, *, department_id: int) -> ListResponse:
        """接口英文名：list

        该接口用于获取部门成员详情。

        :type department_id: int
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/90201
        """
        return self._request(
            "GET",
            "/cgi-bin/user/list",
            params={"department_id": department_id},
            result_processor=response_parser(ListResponse),
        )

    def list_id(self, **fields: Unpack[ListIdBody]) -> ListIdResponse:
        """接口英文名：list_id

        该接口用于获取成员ID列表。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[ListIdBody]
        :returns: ListIdResponse 对象，保留微信返回的业务字段。
        :rtype: ListIdResponse

        https://developer.work.weixin.qq.com/document/path/96021
        """
        return self._request(
            "POST",
            "/cgi-bin/user/list_id",
            json=fields,
            result_processor=response_parser(ListIdResponse),
        )

    def list_member_auth(
        self, **fields: Unpack[ListMemberAuthBody]
    ) -> ListMemberAuthResponse:
        """接口英文名：list_member_auth

        该接口用于获取成员授权列表。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[ListMemberAuthBody]
        :returns: ListMemberAuthResponse 对象，保留微信返回的业务字段。
        :rtype: ListMemberAuthResponse

        https://developer.work.weixin.qq.com/document/path/94513
        """
        return self._request(
            "POST",
            "/cgi-bin/user/list_member_auth",
            json=fields,
            result_processor=response_parser(ListMemberAuthResponse),
        )

    def list_selected_ticket_user(
        self, **fields: Unpack[ListSelectedTicketUserBody]
    ) -> ListSelectedTicketUserResponse:
        """接口英文名：list_selected_ticket_user

        该接口用于获取选人ticket对应的用户。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[ListSelectedTicketUserBody]
        :returns: ListSelectedTicketUserResponse 对象，保留微信返回的业务字段。
        :rtype: ListSelectedTicketUserResponse

        https://developer.work.weixin.qq.com/document/path/94894
        """
        return self._request(
            "POST",
            "/cgi-bin/user/list_selected_ticket_user",
            json=self._checked_body(ListSelectedTicketUserBody, fields),
            result_processor=response_parser(ListSelectedTicketUserResponse),
        )

    def simplelist(self, *, department_id: int) -> SimplelistResponse:
        """接口英文名：simplelist

        该接口用于获取部门成员。

        :type department_id: int
        :returns: SimplelistResponse 对象，保留微信返回的业务字段。
        :rtype: SimplelistResponse

        https://developer.work.weixin.qq.com/document/path/90200
        """
        return self._request(
            "GET",
            "/cgi-bin/user/simplelist",
            params={"department_id": department_id},
            result_processor=response_parser(SimplelistResponse),
        )

    def tfa_succ(self, **fields: Unpack[TfaSuccBody]) -> StatusResponse:
        """接口英文名：tfa_succ

        该接口用于使用二次验证。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[TfaSuccBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/99500
        """
        return self._request(
            "POST",
            "/cgi-bin/user/tfa_succ",
            json=self._checked_body(TfaSuccBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    def update(self, *, userid: str, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update

        该接口用于更新成员。

        :type userid: str
        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[UpdateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90197
        """
        return self._request(
            "POST",
            "/cgi-bin/user/update",
            json={"userid": userid, **fields},
            result_processor=response_parser(StatusResponse),
        )
