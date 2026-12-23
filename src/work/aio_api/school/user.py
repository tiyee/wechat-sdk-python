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
            **fields (Unpack[BatchCreateParentBody]): 必填参数为 parents。按 BatchCreateParentBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BatchCreateParentResponse: 包含 result_list。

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
            **fields (Unpack[BatchCreateStudentBody]): 必填参数为 students。按 BatchCreateStudentBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BatchCreateStudentResponse: 包含 result_list。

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
            **fields (Unpack[BatchDeleteParentBody]): 必填参数为 user_id_list。按 BatchDeleteParentBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BatchDeleteParentResponse: 包含 result_list。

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
            **fields (Unpack[BatchDeleteStudentBody]): 必填参数为 user_id_list。按 BatchDeleteStudentBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BatchDeleteStudentResponse: 包含 result_list。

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
            **fields (Unpack[BatchUpdateParentBody]): 必填参数为 parents。按 BatchUpdateParentBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BatchUpdateParentResponse: 包含 result_list。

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
            **fields (Unpack[BatchUpdateStudentBody]): 必填参数为 students。按 BatchUpdateStudentBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BatchUpdateStudentResponse: 包含 result_list。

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
            **fields (Unpack[CreateParentBody]): 必填参数为 parent_user_id、mobile、children。按 CreateParentBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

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
            **fields (Unpack[CreateStudentBody]): 必填参数为 student_user_id、name、department。按 CreateStudentBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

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
            **fields (Unpack[GetHealthQrCodeBody]): 必填参数为 type、user_ids。按 GetHealthQrCodeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetHealthQrCodeResponse: 包含 result_list。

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
            **fields (Unpack[GetTeacherCustomizeHealthInfoBody]): 必填参数为 date。按 GetTeacherCustomizeHealthInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetTeacherCustomizeHealthInfoResponse: 包含 health_infos、question_templates、template_id、ending 等业务字段。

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
            **fields (Unpack[UpdateParentBody]): 必填参数为 parent_user_id。按 UpdateParentBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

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
            **fields (Unpack[UpdateStudentBody]): 必填参数为 student_user_id。按 UpdateStudentBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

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
