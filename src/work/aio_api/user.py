# Generated from src/work/api/user.py by tools/generate_aio_api.py.
"""企业微信用户接口."""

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
    """企业微信用户接口."""

    @renamed_keywords(userid="user_id")
    async def auth_succ(self, *, user_id: str) -> StatusResponse:
        """接口英文名：authsucc.

        该接口用于登录二次验证。

        Args:
            user_id (str): 企业通讯录中的成员 UserID。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：batchdelete.

        该接口用于批量删除成员。

        Args:
            user_id_list (List[str]): 要从企业通讯录中删除的成员 UserID 列表。
            **fields (JSONValue): 按微信字段名传入 JSON 请求体，嵌套对象使用字典。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：check_member_auth.

        该接口用于查询成员用户是否已授权。

        Args:
            **fields (Unpack[CheckMemberAuthBody]): 按 CheckMemberAuthBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CheckMemberAuthResponse: 包含 is_member_auth。

        Notes:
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
        """接口英文名：convert_to_openid.

        该接口用于userid转openid。

        Args:
            user_id (str): 企业通讯录中的成员 UserID。
            **fields (JSONValue): 按微信字段名传入 JSON 请求体，嵌套对象使用字典。

        Returns:
            ConvertToOpenIdResponse: 包含 open_id。

        Notes:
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
        """接口英文名：convert_to_userid.

        该接口用于openid转userid。

        Args:
            open_id (str): 要转换为企业成员 UserID 的 OpenID。
            **fields (JSONValue): 按微信字段名传入 JSON 请求体，嵌套对象使用字典。

        Returns:
            ConvertToUserIdResponse: 包含 user_id。

        Notes:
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
        """接口英文名：create.

        该接口用于创建成员。

        Args:
            user_id (str): 企业通讯录中的成员 UserID。
            name (str): 成员姓名。
            **fields (Unpack[CreateBody]): 按 CreateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CreateResponse: 包含 created_department_list。

        Notes:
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
        """接口英文名：delete.

        该接口用于删除成员。

        Args:
            user_id (str): 企业通讯录中的成员 UserID。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：get.

        该接口用于读取成员。

        Args:
            user_id (str): 企业通讯录中的成员 UserID。

        Returns:
            GetResponse: 包含 user_id、name、department、order 等业务字段。

        Notes:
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
        """接口英文名：get_userid_by_email.

        该接口用于邮箱获取userid。

        Args:
            **fields (Unpack[GetUserIdByEmailBody]): 必填参数为 email。按 GetUserIdByEmailBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetUserIdByEmailResponse: 包含 user_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95895
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/user/get_userid_by_email",
            json=self._checked_body(GetUserIdByEmailBody, fields),
            result_processor=response_parser(GetUserIdByEmailResponse),
        )

    async def get_user_id(self, **fields: Unpack[GetUserIdBody]) -> GetUserIdResponse:
        """接口英文名：getuserid.

        该接口用于手机号获取userid。

        Args:
            **fields (Unpack[GetUserIdBody]): 必填参数为 mobile。按 GetUserIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetUserIdResponse: 包含 user_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95402
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/user/getuserid",
            json=self._checked_body(GetUserIdBody, fields),
            result_processor=response_parser(GetUserIdResponse),
        )

    async def get_user_info(self, *, code: str) -> GetUserInfoResponse:
        """接口英文名：getuserinfo.

        该接口用于通过授权码获取企业成员身份。

        Args:
            code (str): 用户完成网页授权后取得的临时授权码。

        Returns:
            GetUserInfoResponse: 包含 user_id。

        Notes:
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
        """接口英文名：list.

        该接口用于获取部门成员详情。

        Args:
            department_id (int): 用于限定查询范围的部门 ID。

        Returns:
            ListResponse: 包含 user_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90201
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/user/list",
            params=MemberDepartmentParams(department_id=department_id).to_payload(),
            result_processor=response_parser(ListResponse),
        )

    async def list_id(self, **fields: Unpack[ListIdBody]) -> ListIdResponse:
        """接口英文名：list_id.

        该接口用于获取成员ID列表。

        Args:
            **fields (Unpack[ListIdBody]): 按 ListIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListIdResponse: 包含 next_cursor、dept_user。

        Notes:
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
        """接口英文名：list_member_auth.

        该接口用于获取成员授权列表。

        Args:
            **fields (Unpack[ListMemberAuthBody]): 按 ListMemberAuthBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListMemberAuthResponse: 包含 next_cursor、member_auth_list。

        Notes:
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
        """接口英文名：list_selected_ticket_user.

        该接口用于获取选人ticket对应的用户。

        Args:
            **fields (Unpack[ListSelectedTicketUserBody]): 必填参数为 selected_ticket。按 ListSelectedTicketUserBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListSelectedTicketUserResponse: 包含 operator_open_user_id、open_user_id_list、unauth_open_user_id_list、total。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94894
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/user/list_selected_ticket_user",
            json=self._checked_body(ListSelectedTicketUserBody, fields),
            result_processor=response_parser(ListSelectedTicketUserResponse),
        )

    async def simple_list(self, *, department_id: int) -> SimpleListResponse:
        """接口英文名：simplelist.

        该接口用于获取部门成员。

        Args:
            department_id (int): 用于限定查询范围的部门 ID。

        Returns:
            SimpleListResponse: 包含 user_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90200
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/user/simplelist",
            params=MemberDepartmentParams(department_id=department_id).to_payload(),
            result_processor=response_parser(SimpleListResponse),
        )

    async def tfa_succ(self, **fields: Unpack[TfaSuccBody]) -> StatusResponse:
        """接口英文名：tfa_succ.

        该接口用于使用二次验证。

        Args:
            **fields (Unpack[TfaSuccBody]): 必填参数为 user_id、tfa_code。按 TfaSuccBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：update.

        该接口用于更新成员。

        Args:
            user_id (str): 企业通讯录中的成员 UserID。
            **fields (Unpack[UpdateBody]): 按 UpdateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
