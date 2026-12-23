# Generated from src/work/api/school/user.py by tools/generate_aio_api.py.
"""企业微信学校用户接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.request import renamed_keywords
from ....core.responses import response_parser
from ...models.query import MemberDepartmentParams, UserIdParams
from ...models.school.user import (
    BatchCreateParentBody,
    BatchCreateParentResponse,
    BatchCreateStudentBody,
    BatchCreateStudentResponse,
    BatchDeleteParentBody,
    BatchDeleteParentResponse,
    BatchDeleteStudentBody,
    BatchDeleteStudentResponse,
    BatchUpdateParentBody,
    BatchUpdateParentResponse,
    BatchUpdateStudentBody,
    BatchUpdateStudentResponse,
    CreateParentBody,
    CreateStudentBody,
    GetHealthQrCodeBody,
    GetHealthQrCodeResponse,
    GetResponse,
    GetTeacherCustomizeHealthInfoBody,
    GetTeacherCustomizeHealthInfoResponse,
    ListParentResponse,
    ListResponse,
    UpdateParentBody,
    UpdateStudentBody,
)
from .. import WorkAPI


class UserAPI(WorkAPI):
    """企业微信学校用户接口."""

    async def batch_create_parent(
        self, **fields: Unpack[BatchCreateParentBody]
    ) -> BatchCreateParentResponse:
        """接口英文名：batch_create_parent.

        该接口用于批量创建家长。

        Args:
            **fields (Unpack[BatchCreateParentBody]): BatchCreateParentBody 定义的关键字参数。
                parents: 必填。家长列表，每次最多100个。每项须含 parent_userid。

        Returns:
            BatchCreateParentResponse: 包含 result_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92334
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/user/batch_create_parent",
            json=self._checked_body(BatchCreateParentBody, fields),
            result_processor=response_parser(BatchCreateParentResponse),
        )

    async def batch_create_student(
        self, **fields: Unpack[BatchCreateStudentBody]
    ) -> BatchCreateStudentResponse:
        """接口英文名：batch_create_student.

        该接口用于批量创建学生。

        Args:
            **fields (Unpack[BatchCreateStudentBody]): BatchCreateStudentBody 定义的关键字参数。
                students: 必填。学生列表，每次最多100个学生。每项须含 student_userid。

        Returns:
            BatchCreateStudentResponse: 包含 result_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92328
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/user/batch_create_student",
            json=self._checked_body(BatchCreateStudentBody, fields),
            result_processor=response_parser(BatchCreateStudentResponse),
        )

    async def batch_delete_parent(
        self, **fields: Unpack[BatchDeleteParentBody]
    ) -> BatchDeleteParentResponse:
        """接口英文名：batch_delete_parent.

        该接口用于批量删除家长。

        Args:
            **fields (Unpack[BatchDeleteParentBody]): BatchDeleteParentBody 定义的关键字参数。
                user_id_list: 必填。家长的userid列表，每次最多100个，协议字段 useridlist。

        Returns:
            BatchDeleteParentResponse: 包含 result_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92335
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/user/batch_delete_parent",
            json=self._checked_body(BatchDeleteParentBody, fields),
            result_processor=response_parser(BatchDeleteParentResponse),
        )

    async def batch_delete_student(
        self, **fields: Unpack[BatchDeleteStudentBody]
    ) -> BatchDeleteStudentResponse:
        """接口英文名：batch_delete_student.

        该接口用于批量删除学生。

        Args:
            **fields (Unpack[BatchDeleteStudentBody]): BatchDeleteStudentBody 定义的关键字参数。
                user_id_list: 必填。学生的userid列表，每次最多100个，协议字段 useridlist。

        Returns:
            BatchDeleteStudentResponse: 包含 result_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92329
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/user/batch_delete_student",
            json=self._checked_body(BatchDeleteStudentBody, fields),
            result_processor=response_parser(BatchDeleteStudentResponse),
        )

    async def batch_update_parent(
        self, **fields: Unpack[BatchUpdateParentBody]
    ) -> BatchUpdateParentResponse:
        """接口英文名：batch_update_parent.

        该接口用于批量更新家长。

        Args:
            **fields (Unpack[BatchUpdateParentBody]): BatchUpdateParentBody 定义的关键字参数。
                parents: 必填。家长列表，每次最多100个。每项须含 parent_userid。

        Returns:
            BatchUpdateParentResponse: 包含 result_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92336
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/user/batch_update_parent",
            json=self._checked_body(BatchUpdateParentBody, fields),
            result_processor=response_parser(BatchUpdateParentResponse),
        )

    async def batch_update_student(
        self, **fields: Unpack[BatchUpdateStudentBody]
    ) -> BatchUpdateStudentResponse:
        """接口英文名：batch_update_student.

        该接口用于批量更新学生。

        Args:
            **fields (Unpack[BatchUpdateStudentBody]): BatchUpdateStudentBody 定义的关键字参数。
                students: 必填。学生列表，每次最多100个。每项须含 student_userid。

        Returns:
            BatchUpdateStudentResponse: 包含 result_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92330
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/user/batch_update_student",
            json=self._checked_body(BatchUpdateStudentBody, fields),
            result_processor=response_parser(BatchUpdateStudentResponse),
        )

    async def create_parent(self, **fields: Unpack[CreateParentBody]) -> StatusResponse:
        """接口英文名：create_parent.

        该接口用于创建家长。

        Args:
            **fields (Unpack[CreateParentBody]): CreateParentBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                parent_user_id: 必填。家长UserID。学校内必须唯一，可以与企业通讯录内成员UserID相同。
                    不区分大小写，长度为1~64个字节。
                    只能由数字、字母和“_-@.”四种字符组成，且第一个字符必须是数字或字母，协议字段 parent_userid。
                mobile: 必填。家长手机号。
                children: 必填。家长的孩子列表，最多10。每项须含 student_userid。
                to_invite: 是否发起邀请，默认为true，仅验证的学校才能发起邀请。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92331
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/user/create_parent",
            json=self._checked_body(CreateParentBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def create_student(
        self, **fields: Unpack[CreateStudentBody]
    ) -> StatusResponse:
        """接口英文名：create_student.

        该接口用于创建学生。

        Args:
            **fields (Unpack[CreateStudentBody]): CreateStudentBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                student_user_id: 必填。学生UserID。学校内必须唯一，可以与企业通讯录内成员UserID相同。
                    不区分大小写，长度为1~64个字节。
                    只能由数字、字母和“_-@.”四种字符组成，且第一个字符必须是数字或字母，协议字段 student_userid。
                name: 必填。学生姓名，长度为1~32个字符。
                department: 必填。学生所在的班级id列表,不超过20个。
                mobile: 学生手机号。
                to_invite: 是否发起邀请，默认为true，仅验证的学校才能发起邀请。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92325
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/user/create_student",
            json=self._checked_body(CreateStudentBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(userid="user_id")
    async def delete_parent(self, *, user_id: str) -> StatusResponse:
        """接口英文名：delete_parent.

        该接口用于删除家长。

        Args:
            user_id (str): 待删除家长的 UserID。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92332
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/school/user/delete_parent",
            params=UserIdParams(user_id=user_id).to_payload(),
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(userid="user_id")
    async def delete_student(self, *, user_id: str) -> StatusResponse:
        """接口英文名：delete_student.

        该接口用于删除学生。

        Args:
            user_id (str): 待删除学生的 UserID。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92326
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/school/user/delete_student",
            params=UserIdParams(user_id=user_id).to_payload(),
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(userid="user_id")
    async def get(self, *, user_id: str) -> GetResponse:
        """接口英文名：get.

        该接口用于读取学生或家长。

        Args:
            user_id (str): 要查询的学生或家长的 UserID。

        Returns:
            GetResponse: 包含 user_type、student、parent。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92337
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/school/user/get",
            params=UserIdParams(user_id=user_id).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    async def get_health_qr_code(
        self, **fields: Unpack[GetHealthQrCodeBody]
    ) -> GetHealthQrCodeResponse:
        """接口英文名：get_health_qrcode.

        该接口用于获取企业成员健康码。

        Args:
            **fields (Unpack[GetHealthQrCodeBody]): GetHealthQrCodeBody 定义的关键字参数。
                type: 必填。此处固定填1。
                user_ids: 必填。企业成员的userid列表，协议字段 userids。

        Returns:
            GetHealthQrCodeResponse: 包含 result_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96794
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/user/get_health_qrcode",
            json=self._checked_body(GetHealthQrCodeBody, fields),
            result_processor=response_parser(GetHealthQrCodeResponse),
        )

    async def get_teacher_customize_health_info(
        self, **fields: Unpack[GetTeacherCustomizeHealthInfoBody]
    ) -> GetTeacherCustomizeHealthInfoResponse:
        """接口英文名：get_teacher_customize_health_info.

        该接口用于获取企业成员健康信息。

        Args:
            **fields (Unpack[GetTeacherCustomizeHealthInfoBody]): GetTeacherCustomizeHealthInfoBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                date: 必填。具体某天的健康信息，最久只能拉取当前时间起13天前的数据。
                next_key: 上一次调用时返回的next_key，初次调用可以填"0"。
                limit: 每次拉取的数据量，默认值和最大值都为100。

        Returns:
            GetTeacherCustomizeHealthInfoResponse: 包含 health_infos、question_templates、template_id、ending 等业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96793
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/user/get_teacher_customize_health_info",
            json=self._checked_body(GetTeacherCustomizeHealthInfoBody, fields),
            result_processor=response_parser(GetTeacherCustomizeHealthInfoResponse),
        )

    async def list(self, *, department_id: int) -> ListResponse:
        """接口英文名：list.

        该接口用于获取部门学生详情。

        Args:
            department_id (int): 用于限定查询范围的部门 ID。

        Returns:
            ListResponse: 包含 students。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92338
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/school/user/list",
            params=MemberDepartmentParams(department_id=department_id).to_payload(),
            result_processor=response_parser(ListResponse),
        )

    async def list_parent(self, *, department_id: int) -> ListParentResponse:
        """接口英文名：list_parent.

        该接口用于获取部门家长详情。

        Args:
            department_id (int): 用于限定查询范围的部门 ID。

        Returns:
            ListParentResponse: 包含 parents。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92446
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/school/user/list_parent",
            params=MemberDepartmentParams(department_id=department_id).to_payload(),
            result_processor=response_parser(ListParentResponse),
        )

    async def update_parent(self, **fields: Unpack[UpdateParentBody]) -> StatusResponse:
        """接口英文名：update_parent.

        该接口用于更新家长。

        Args:
            **fields (Unpack[UpdateParentBody]): UpdateParentBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                parent_user_id: 必填。家长UserID。学校内必须唯一。不区分大小写，长度为1~64个字节。
                    只能由数字、字母和“_-@.”四种字符组成，且第一个字符必须是数字或字母，协议字段 parent_userid。
                new_parent_user_id: 更新的家长UserID。不能与已经存在的家长UserID相同。
                    每个家长仅能更新一次，协议字段 new_parent_userid。
                mobile: 家长手机号。
                children: 家长的孩子列表，该字段是全量更新，如果孩子列表为空则忽略该字段，最多10个。每项须含 student_userid。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92333
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/user/update_parent",
            json=self._checked_body(UpdateParentBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def update_student(
        self, **fields: Unpack[UpdateStudentBody]
    ) -> StatusResponse:
        """接口英文名：update_student.

        该接口用于更新学生。

        Args:
            **fields (Unpack[UpdateStudentBody]): UpdateStudentBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                student_user_id: 必填。学生UserID。学校内必须唯一。不区分大小写，长度为1~64个字节。
                    只能由数字、字母和“_-@.”四种字符组成，且第一个字符必须是数字或字母，协议字段 student_userid。
                mobile: 学生手机号。
                new_student_user_id: 要变更的学生UserID,不能与已存在的UserID相同。
                    每个学生仅能修改一次，协议字段 new_student_userid。
                name: 学生姓名，长度为1~32个字符。
                department: 学生所在的班级id列表,不超过20个。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92327
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/user/update_student",
            json=self._checked_body(UpdateStudentBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    get_health_qrcode = get_health_qr_code
