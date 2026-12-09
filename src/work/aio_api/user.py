# Generated from src/work/api/user.py by tools/generate_aio_api.py.
from typing import List

from typing_extensions import Unpack

from ...core.models import JSONValue, StatusResponse
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from .._field_names import wire_body
from ..models.query import CodeParams, MemberDepartmentParams, UserIdParams
from ..models.user import (
    BatchDeleteRequestBody,
    CheckMemberAuthBody,
    CheckMemberAuthResponse,
    ConvertToOpenIdRequestBody,
    ConvertToOpenIdResponse,
    ConvertToUserIdRequestBody,
    ConvertToUserIdResponse,
    CreateBody,
    CreateRequestBody,
    CreateResponse,
    GetResponse,
    GetUserIdBody,
    GetUserIdByEmailBody,
    GetUserIdByEmailResponse,
    GetUserIdResponse,
    GetUserInfoResponse,
    ListIdBody,
    ListIdResponse,
    ListMemberAuthBody,
    ListMemberAuthResponse,
    ListResponse,
    ListSelectedTicketUserBody,
    ListSelectedTicketUserResponse,
    SimpleListResponse,
    TfaSuccBody,
    UpdateBody,
    UpdateRequestBody,
)
from . import WorkAPI


class UserAPI(WorkAPI):
    @renamed_keywords(userid="user_id")
    async def auth_succ(self, *, user_id: str) -> StatusResponse:
        """接口英文名：authsucc

        该接口用于登录二次验证。

        :param user_id: 企业通讯录中的成员 UserID。
        :type user_id: str
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90203
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/user/authsucc",
            params=UserIdParams(user_id=user_id).to_payload(),
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(useridlist="user_id_list")
    async def batch_delete(
        self, *, user_id_list: List[str], **fields: JSONValue
    ) -> StatusResponse:
        """接口英文名：batchdelete

        该接口用于批量删除成员。

        :param user_id_list: 要从企业通讯录中删除的成员 UserID 列表。
        :type user_id_list: List[str]
        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90199
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/user/batchdelete",
            json=self._checked_body(
                BatchDeleteRequestBody, {"user_id_list": user_id_list, **fields}
            ),
            result_processor=response_parser(StatusResponse),
        )

    async def check_member_auth(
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
        return await self._arequest(
            "POST",
            "/cgi-bin/user/check_member_auth",
            json=wire_body(CheckMemberAuthBody, fields),
            result_processor=response_parser(CheckMemberAuthResponse),
        )

    @renamed_keywords(userid="user_id")
    async def convert_to_open_id(
        self, *, user_id: str, **fields: JSONValue
    ) -> ConvertToOpenIdResponse:
        """接口英文名：convert_to_openid

        该接口用于userid转openid。

        :param user_id: 企业通讯录中的成员 UserID。
        :type user_id: str
        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: ConvertToOpenIdResponse 对象，保留微信返回的业务字段。
        :rtype: ConvertToOpenIdResponse

        https://developer.work.weixin.qq.com/document/path/90202
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/user/convert_to_openid",
            json=self._checked_body(
                ConvertToOpenIdRequestBody, {"user_id": user_id, **fields}
            ),
            result_processor=response_parser(ConvertToOpenIdResponse),
        )

    @renamed_keywords(openid="open_id")
    async def convert_to_user_id(
        self, *, open_id: str, **fields: JSONValue
    ) -> ConvertToUserIdResponse:
        """接口英文名：convert_to_userid

        该接口用于openid转userid。

        :param open_id: 要转换为企业成员 UserID 的 OpenID。
        :type open_id: str
        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: ConvertToUserIdResponse 对象，保留微信返回的业务字段。
        :rtype: ConvertToUserIdResponse

        https://developer.work.weixin.qq.com/document/path/90202
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/user/convert_to_userid",
            json=self._checked_body(
                ConvertToUserIdRequestBody, {"open_id": open_id, **fields}
            ),
            result_processor=response_parser(ConvertToUserIdResponse),
        )

    @renamed_keywords(userid="user_id")
    async def create(
        self, *, user_id: str, name: str, **fields: Unpack[CreateBody]
    ) -> CreateResponse:
        """接口英文名：create

        该接口用于创建成员。

        :param user_id: 企业通讯录中的成员 UserID。
        :type user_id: str
        :param name: 成员姓名。
        :type name: str
        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateBody]
        :returns: CreateResponse 对象，保留微信返回的业务字段。
        :rtype: CreateResponse

        https://developer.work.weixin.qq.com/document/path/90195
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/user/create",
            json=self._checked_body(
                CreateRequestBody, {"user_id": user_id, "name": name, **fields}
            ),
            result_processor=response_parser(CreateResponse),
        )

    @renamed_keywords(userid="user_id")
    async def delete(self, *, user_id: str) -> StatusResponse:
        """接口英文名：delete

        该接口用于删除成员。

        :param user_id: 企业通讯录中的成员 UserID。
        :type user_id: str
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90198
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/user/delete",
            params=UserIdParams(user_id=user_id).to_payload(),
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(userid="user_id")
    async def get(self, *, user_id: str) -> GetResponse:
        """接口英文名：get

        该接口用于读取成员。

        :param user_id: 企业通讯录中的成员 UserID。
        :type user_id: str
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/90196
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/user/get",
            params=UserIdParams(user_id=user_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    async def get_user_id_by_email(
        self, **fields: Unpack[GetUserIdByEmailBody]
    ) -> GetUserIdByEmailResponse:
        """接口英文名：get_userid_by_email

        该接口用于邮箱获取userid。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetUserIdByEmailBody]
        :returns: GetUserIdByEmailResponse 对象，保留微信返回的业务字段。
        :rtype: GetUserIdByEmailResponse

        https://developer.work.weixin.qq.com/document/path/95895
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/user/get_userid_by_email",
            json=self._checked_body(GetUserIdByEmailBody, fields),
            result_processor=response_parser(GetUserIdByEmailResponse),
        )

    async def get_user_id(self, **fields: Unpack[GetUserIdBody]) -> GetUserIdResponse:
        """接口英文名：getuserid

        该接口用于手机号获取userid。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetUserIdBody]
        :returns: GetUserIdResponse 对象，保留微信返回的业务字段。
        :rtype: GetUserIdResponse

        https://developer.work.weixin.qq.com/document/path/95402
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/user/getuserid",
            json=self._checked_body(GetUserIdBody, fields),
            result_processor=response_parser(GetUserIdResponse),
        )

    async def get_user_info(self, *, code: str) -> GetUserInfoResponse:
        """接口英文名：getuserinfo

        该接口用于通过授权码获取企业成员身份。

        :param code: 用户完成网页授权后取得的临时授权码。
        :type code: str
        :returns: GetUserInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetUserInfoResponse

        https://developer.work.weixin.qq.com/document/path/91193
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/user/getuserinfo",
            params=CodeParams(code=code).to_payload(),
            allow_retry=False,
            result_processor=response_parser(GetUserInfoResponse),
        )

    async def list(self, *, department_id: int) -> ListResponse:
        """接口英文名：list

        该接口用于获取部门成员详情。

        :param department_id: 用于限定查询范围的部门 ID。
        :type department_id: int
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/90201
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/user/list",
            params=MemberDepartmentParams(department_id=department_id).to_payload(),
            result_processor=response_parser(ListResponse),
        )

    async def list_id(self, **fields: Unpack[ListIdBody]) -> ListIdResponse:
        """接口英文名：list_id

        该接口用于获取成员ID列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListIdBody]
        :returns: ListIdResponse 对象，保留微信返回的业务字段。
        :rtype: ListIdResponse

        https://developer.work.weixin.qq.com/document/path/96021
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/user/list_id",
            json=wire_body(ListIdBody, fields),
            result_processor=response_parser(ListIdResponse),
        )

    async def list_member_auth(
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
        return await self._arequest(
            "POST",
            "/cgi-bin/user/list_member_auth",
            json=wire_body(ListMemberAuthBody, fields),
            result_processor=response_parser(ListMemberAuthResponse),
        )

    async def list_selected_ticket_user(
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
        return await self._arequest(
            "POST",
            "/cgi-bin/user/list_selected_ticket_user",
            json=self._checked_body(ListSelectedTicketUserBody, fields),
            result_processor=response_parser(ListSelectedTicketUserResponse),
        )

    async def simple_list(self, *, department_id: int) -> SimpleListResponse:
        """接口英文名：simplelist

        该接口用于获取部门成员。

        :param department_id: 用于限定查询范围的部门 ID。
        :type department_id: int
        :returns: SimpleListResponse 对象，保留微信返回的业务字段。
        :rtype: SimpleListResponse

        https://developer.work.weixin.qq.com/document/path/90200
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/user/simplelist",
            params=MemberDepartmentParams(department_id=department_id).to_payload(),
            result_processor=response_parser(SimpleListResponse),
        )

    async def tfa_succ(self, **fields: Unpack[TfaSuccBody]) -> StatusResponse:
        """接口英文名：tfa_succ

        该接口用于使用二次验证。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[TfaSuccBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/99500
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/user/tfa_succ",
            json=self._checked_body(TfaSuccBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(userid="user_id")
    async def update(
        self, *, user_id: str, **fields: Unpack[UpdateBody]
    ) -> StatusResponse:
        """接口英文名：update

        该接口用于更新成员。

        :param user_id: 企业通讯录中的成员 UserID。
        :type user_id: str
        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/90197
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/user/update",
            json=self._checked_body(UpdateRequestBody, {"user_id": user_id, **fields}),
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
