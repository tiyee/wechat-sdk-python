from typing import List

from typing_extensions import Unpack

from wechat_sdk.core.models import JSONValue, StatusResponse
from wechat_sdk.core.request import renamed_keywords
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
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
    @renamed_keywords(userid="user_id")
    def auth_succ(self, *, user_id: str) -> StatusResponse:
        """接口英文名：authsucc

        该接口用于登录二次验证。

        :type user_id: str
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90203
        """
        return self._request(
            "GET",
            "/cgi-bin/user/authsucc",
            params={"userid": user_id},
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(useridlist="user_id_list")
    def batch_delete(
        self, *, user_id_list: List[str], **fields: JSONValue
    ) -> StatusResponse:
        """接口英文名：batchdelete

        该接口用于批量删除成员。

        :type user_id_list: List[str]
        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90199
        """
        return self._request(
            "POST",
            "/cgi-bin/user/batchdelete",
            json={"useridlist": user_id_list, **fields},
            result_processor=response_parser(StatusResponse),
        )

    def check_member_auth(
        self, **fields: Unpack[CheckMemberAuthBody]
    ) -> CheckMemberAuthResponse:
        """接口英文名：check_member_auth

        该接口用于查询成员用户是否已授权。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CheckMemberAuthBody]
        :returns: CheckMemberAuthResponse 对象，保留微信返回的业务字段。
        :rtype: CheckMemberAuthResponse

        https://developer.work.weixin.qq.com/document/path/94514
        """
        return self._request(
            "POST",
            "/cgi-bin/user/check_member_auth",
            json=wire_body(CheckMemberAuthBody, fields),
            result_processor=response_parser(CheckMemberAuthResponse),
        )

    @renamed_keywords(userid="user_id")
    def convert_to_open_id(
        self, *, user_id: str, **fields: JSONValue
    ) -> ConvertToOpenidResponse:
        """接口英文名：convert_to_openid

        该接口用于userid转openid。

        :type user_id: str
        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: ConvertToOpenidResponse 对象，保留微信返回的业务字段。
        :rtype: ConvertToOpenidResponse

        https://developer.work.weixin.qq.com/document/path/90202
        """
        return self._request(
            "POST",
            "/cgi-bin/user/convert_to_openid",
            json={"userid": user_id, **fields},
            result_processor=response_parser(ConvertToOpenidResponse),
        )

    @renamed_keywords(openid="open_id")
    def convert_to_user_id(
        self, *, open_id: str, **fields: JSONValue
    ) -> ConvertToUseridResponse:
        """接口英文名：convert_to_userid

        该接口用于openid转userid。

        :type open_id: str
        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: ConvertToUseridResponse 对象，保留微信返回的业务字段。
        :rtype: ConvertToUseridResponse

        https://developer.work.weixin.qq.com/document/path/90202
        """
        return self._request(
            "POST",
            "/cgi-bin/user/convert_to_userid",
            json={"openid": open_id, **fields},
            result_processor=response_parser(ConvertToUseridResponse),
        )

    @renamed_keywords(userid="user_id")
    def create(
        self, *, user_id: str, name: str, **fields: Unpack[CreateBody]
    ) -> CreateResponse:
        """接口英文名：create

        该接口用于创建成员。

        :type user_id: str
        :type name: str
        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateBody]
        :returns: CreateResponse 对象，保留微信返回的业务字段。
        :rtype: CreateResponse

        https://developer.work.weixin.qq.com/document/path/90195
        """
        return self._request(
            "POST",
            "/cgi-bin/user/create",
            json={"userid": user_id, "name": name, **wire_body(CreateBody, fields)},
            result_processor=response_parser(CreateResponse),
        )

    @renamed_keywords(userid="user_id")
    def delete(self, *, user_id: str) -> StatusResponse:
        """接口英文名：delete

        该接口用于删除成员。

        :type user_id: str
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90198
        """
        return self._request(
            "GET",
            "/cgi-bin/user/delete",
            params={"userid": user_id},
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(userid="user_id")
    def get(self, *, user_id: str) -> GetResponse:
        """接口英文名：get

        该接口用于读取成员。

        :type user_id: str
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/90196
        """
        return self._request(
            "GET",
            "/cgi-bin/user/get",
            params={"userid": user_id},
            result_processor=response_parser(GetResponse),
        )

    def get_user_id_by_email(
        self, **fields: Unpack[GetUseridByEmailBody]
    ) -> GetUseridByEmailResponse:
        """接口英文名：get_userid_by_email

        该接口用于邮箱获取userid。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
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

    def get_user_id(self, **fields: Unpack[GetuseridBody]) -> GetuseridResponse:
        """接口英文名：getuserid

        该接口用于手机号获取userid。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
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

    def get_user_info(self, *, code: str) -> GetuserinfoResponse:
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

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListIdBody]
        :returns: ListIdResponse 对象，保留微信返回的业务字段。
        :rtype: ListIdResponse

        https://developer.work.weixin.qq.com/document/path/96021
        """
        return self._request(
            "POST",
            "/cgi-bin/user/list_id",
            json=wire_body(ListIdBody, fields),
            result_processor=response_parser(ListIdResponse),
        )

    def list_member_auth(
        self, **fields: Unpack[ListMemberAuthBody]
    ) -> ListMemberAuthResponse:
        """接口英文名：list_member_auth

        该接口用于获取成员授权列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListMemberAuthBody]
        :returns: ListMemberAuthResponse 对象，保留微信返回的业务字段。
        :rtype: ListMemberAuthResponse

        https://developer.work.weixin.qq.com/document/path/94513
        """
        return self._request(
            "POST",
            "/cgi-bin/user/list_member_auth",
            json=wire_body(ListMemberAuthBody, fields),
            result_processor=response_parser(ListMemberAuthResponse),
        )

    def list_selected_ticket_user(
        self, **fields: Unpack[ListSelectedTicketUserBody]
    ) -> ListSelectedTicketUserResponse:
        """接口英文名：list_selected_ticket_user

        该接口用于获取选人ticket对应的用户。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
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

    def simple_list(self, *, department_id: int) -> SimplelistResponse:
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

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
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

    @renamed_keywords(userid="user_id")
    def update(self, *, user_id: str, **fields: Unpack[UpdateBody]) -> StatusResponse:
        """接口英文名：update

        该接口用于更新成员。

        :type user_id: str
        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90197
        """
        return self._request(
            "POST",
            "/cgi-bin/user/update",
            json={"userid": user_id, **wire_body(UpdateBody, fields)},
            result_processor=response_parser(StatusResponse),
        )

    authsucc = auth_succ
    batchdelete = batch_delete
    convert_to_openid = convert_to_open_id
    convert_to_userid = convert_to_user_id
    get_userid_by_email = get_user_id_by_email
    getuserid = get_user_id
    getuserinfo = get_user_info
    simplelist = simple_list
