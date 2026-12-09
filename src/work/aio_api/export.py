# Generated from src/work/api/export.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ..models.export import (
    DepartmentBody,
    DepartmentResponse,
    GetResultResponse,
    SimpleUserBody,
    SimpleUserResponse,
    TagUserBody,
    TagUserResponse,
    UserBody,
    UserResponse,
)
from ..models.query import JobIdParams
from . import WorkAPI


class ExportAPI(WorkAPI):
    async def department(self, **fields: Unpack[DepartmentBody]) -> DepartmentResponse:
        """接口英文名：department

        该接口用于导出部门。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DepartmentBody]
        :returns: DepartmentResponse 对象，保留微信返回的业务字段。
        :rtype: DepartmentResponse

        https://developer.work.weixin.qq.com/document/path/94852
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/export/department",
            json=self._checked_body(DepartmentBody, fields),
            result_processor=response_parser(DepartmentResponse),
        )

    @renamed_keywords(jobid="job_id")
    async def get_result(self, *, job_id: str) -> GetResultResponse:
        """接口英文名：get_result

        该接口用于获取导出结果。

        :param job_id: 提交任务时接口返回的任务 ID。
        :type job_id: str
        :returns: GetResultResponse 对象，保留微信返回的业务字段。
        :rtype: GetResultResponse

        https://developer.work.weixin.qq.com/document/path/94854
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/export/get_result",
            params=JobIdParams(job_id=job_id).to_payload(),
            result_processor=self._downloads(response_parser(GetResultResponse), "url"),
        )

    async def simple_user(self, **fields: Unpack[SimpleUserBody]) -> SimpleUserResponse:
        """接口英文名：simple_user

        该接口用于导出成员。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SimpleUserBody]
        :returns: SimpleUserResponse 对象，保留微信返回的业务字段。
        :rtype: SimpleUserResponse

        https://developer.work.weixin.qq.com/document/path/94849
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/export/simple_user",
            json=self._checked_body(SimpleUserBody, fields),
            result_processor=response_parser(SimpleUserResponse),
        )

    async def tag_user(self, **fields: Unpack[TagUserBody]) -> TagUserResponse:
        """接口英文名：taguser

        该接口用于导出标签成员。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[TagUserBody]
        :returns: TagUserResponse 对象，保留微信返回的业务字段。
        :rtype: TagUserResponse

        https://developer.work.weixin.qq.com/document/path/94853
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/export/taguser",
            json=self._checked_body(TagUserBody, fields),
            result_processor=response_parser(TagUserResponse),
        )

    async def user(self, **fields: Unpack[UserBody]) -> UserResponse:
        """接口英文名：user

        该接口用于导出成员详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UserBody]
        :returns: UserResponse 对象，保留微信返回的业务字段。
        :rtype: UserResponse

        https://developer.work.weixin.qq.com/document/path/94851
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/export/user",
            json=self._checked_body(UserBody, fields),
            result_processor=response_parser(UserResponse),
        )

    taguser = tag_user
