# Generated from src/work/api/school/user.py by tools/generate_aio_api.py.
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
    async def batch_create_parent(
        self, **fields: Unpack[BatchCreateParentBody]
    ) -> BatchCreateParentResponse:
        """接口英文名：batch_create_parent

        该接口用于批量创建家长。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BatchCreateParentBody]
        :returns: BatchCreateParentResponse 对象，保留微信返回的业务字段。
        :rtype: BatchCreateParentResponse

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
        """接口英文名：batch_create_student

        该接口用于批量创建学生。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BatchCreateStudentBody]
        :returns: BatchCreateStudentResponse 对象，保留微信返回的业务字段。
        :rtype: BatchCreateStudentResponse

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
        """接口英文名：batch_delete_parent

        该接口用于批量删除家长。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BatchDeleteParentBody]
        :returns: BatchDeleteParentResponse 对象，保留微信返回的业务字段。
        :rtype: BatchDeleteParentResponse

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
        """接口英文名：batch_delete_student

        该接口用于批量删除学生。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BatchDeleteStudentBody]
        :returns: BatchDeleteStudentResponse 对象，保留微信返回的业务字段。
        :rtype: BatchDeleteStudentResponse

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
        """接口英文名：batch_update_parent

        该接口用于批量更新家长。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BatchUpdateParentBody]
        :returns: BatchUpdateParentResponse 对象，保留微信返回的业务字段。
        :rtype: BatchUpdateParentResponse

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
        """接口英文名：batch_update_student

        该接口用于批量更新学生。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BatchUpdateStudentBody]
        :returns: BatchUpdateStudentResponse 对象，保留微信返回的业务字段。
        :rtype: BatchUpdateStudentResponse

        https://developer.work.weixin.qq.com/document/path/92330
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/user/batch_update_student",
            json=self._checked_body(BatchUpdateStudentBody, fields),
            result_processor=response_parser(BatchUpdateStudentResponse),
        )

    async def create_parent(self, **fields: Unpack[CreateParentBody]) -> StatusResponse:
        """接口英文名：create_parent

        该接口用于创建家长。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateParentBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：create_student

        该接口用于创建学生。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateStudentBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：delete_parent

        该接口用于删除家长。

        :param user_id: 待删除家长的 UserID。
        :type user_id: str
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：delete_student

        该接口用于删除学生。

        :param user_id: 待删除学生的 UserID。
        :type user_id: str
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：get

        该接口用于读取学生或家长。

        :param user_id: 要查询的学生或家长的 UserID。
        :type user_id: str
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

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
        """接口英文名：get_health_qrcode

        该接口用于获取企业成员健康码。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetHealthQrCodeBody]
        :returns: GetHealthQrCodeResponse 对象，保留微信返回的业务字段。
        :rtype: GetHealthQrCodeResponse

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
        """接口英文名：get_teacher_customize_health_info

        该接口用于获取企业成员健康信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetTeacherCustomizeHealthInfoBody]
        :returns: GetTeacherCustomizeHealthInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetTeacherCustomizeHealthInfoResponse

        https://developer.work.weixin.qq.com/document/path/96793
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/user/get_teacher_customize_health_info",
            json=self._checked_body(GetTeacherCustomizeHealthInfoBody, fields),
            result_processor=response_parser(GetTeacherCustomizeHealthInfoResponse),
        )

    async def list(self, *, department_id: int) -> ListResponse:
        """接口英文名：list

        该接口用于获取部门学生详情。

        :param department_id: 用于限定查询范围的部门 ID。
        :type department_id: int
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/92338
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/school/user/list",
            params=MemberDepartmentParams(department_id=department_id).to_payload(),
            result_processor=response_parser(ListResponse),
        )

    async def list_parent(self, *, department_id: int) -> ListParentResponse:
        """接口英文名：list_parent

        该接口用于获取部门家长详情。

        :param department_id: 用于限定查询范围的部门 ID。
        :type department_id: int
        :returns: ListParentResponse 对象，保留微信返回的业务字段。
        :rtype: ListParentResponse

        https://developer.work.weixin.qq.com/document/path/92446
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/school/user/list_parent",
            params=MemberDepartmentParams(department_id=department_id).to_payload(),
            result_processor=response_parser(ListParentResponse),
        )

    async def update_parent(self, **fields: Unpack[UpdateParentBody]) -> StatusResponse:
        """接口英文名：update_parent

        该接口用于更新家长。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateParentBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：update_student

        该接口用于更新学生。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateStudentBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92327
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/school/user/update_student",
            json=self._checked_body(UpdateStudentBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    get_health_qrcode = get_health_qr_code
