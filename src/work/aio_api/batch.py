# Generated from src/work/api/batch.py by tools/generate_aio_api.py.
"""企业微信批量操作接口."""

from typing_extensions import Unpack

from ...core.request import renamed_keywords
from ...core.responses import response_parser
from .._field_names import wire_body
from ..models.batch import (
    GetResultResponse,
    InviteBody,
    InviteResponse,
    OpenUserIdToUserIdBody,
    OpenUserIdToUserIdResponse,
    ReplacePartyBody,
    ReplacePartyResponse,
    ReplaceUserBody,
    ReplaceUserResponse,
    SyncUserBody,
    SyncUserResponse,
    UserIdToOpenUserIdBody,
    UserIdToOpenUserIdResponse,
)
from ..models.query import JobIdParams
from . import WorkAPI


class BatchAPI(WorkAPI):
    """企业微信批量操作接口."""

    @renamed_keywords(jobid="job_id")
    async def get_result(self, *, job_id: str) -> GetResultResponse:
        """接口英文名：getresult.

        该接口用于获取异步任务结果。

        Args:
            job_id (str): 提交任务时接口返回的任务 ID。

        Returns:
            GetResultResponse: 包含 status、type、total、percentage 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90983
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/batch/getresult",
            params=JobIdParams(job_id=job_id).to_payload(),
            result_processor=response_parser(GetResultResponse),
        )

    async def invite(self, **fields: Unpack[InviteBody]) -> InviteResponse:
        """接口英文名：invite.

        该接口用于邀请成员。

        Args:
            **fields (Unpack[InviteBody]): 按 InviteBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            InviteResponse: 包含 invalid_user、invalid_party、invalid_tag。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90975
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/batch/invite",
            json=wire_body(InviteBody, fields),
            result_processor=response_parser(InviteResponse),
        )

    async def open_user_id_to_user_id(
        self, **fields: Unpack[OpenUserIdToUserIdBody]
    ) -> OpenUserIdToUserIdResponse:
        """接口英文名：openuserid_to_userid.

        该接口用于将服务商或机器人的密文成员 ID 转为企业 userid。

        Args:
            **fields (Unpack[OpenUserIdToUserIdBody]): 必填参数为 open_user_id_list。按 OpenUserIdToUserIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            OpenUserIdToUserIdResponse: 包含 user_id_list、invalid_open_user_id_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95884
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/batch/openuserid_to_userid",
            json=self._checked_body(OpenUserIdToUserIdBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(OpenUserIdToUserIdResponse),
        )

    async def replace_party(
        self, **fields: Unpack[ReplacePartyBody]
    ) -> ReplacePartyResponse:
        """接口英文名：replaceparty.

        该接口用于全量覆盖部门。

        Args:
            **fields (Unpack[ReplacePartyBody]): 必填参数为 media_id。按 ReplacePartyBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ReplacePartyResponse: 包含 job_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90982
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/batch/replaceparty",
            json=self._checked_body(ReplacePartyBody, fields),
            result_processor=response_parser(ReplacePartyResponse),
        )

    async def replace_user(
        self, **fields: Unpack[ReplaceUserBody]
    ) -> ReplaceUserResponse:
        """接口英文名：replaceuser.

        该接口用于全量覆盖成员。

        Args:
            **fields (Unpack[ReplaceUserBody]): 必填参数为 media_id。按 ReplaceUserBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ReplaceUserResponse: 包含 job_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90981
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/batch/replaceuser",
            json=self._checked_body(ReplaceUserBody, fields),
            result_processor=response_parser(ReplaceUserResponse),
        )

    async def sync_user(self, **fields: Unpack[SyncUserBody]) -> SyncUserResponse:
        """接口英文名：syncuser.

        该接口用于增量更新成员。

        Args:
            **fields (Unpack[SyncUserBody]): 必填参数为 media_id。按 SyncUserBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            SyncUserResponse: 包含 job_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90980
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/batch/syncuser",
            json=self._checked_body(SyncUserBody, fields),
            result_processor=response_parser(SyncUserResponse),
        )

    async def user_id_to_open_user_id(
        self, **fields: Unpack[UserIdToOpenUserIdBody]
    ) -> UserIdToOpenUserIdResponse:
        """接口英文名：userid_to_openuserid.

        该接口用于将企业 userid 转为服务商的 open_userid。

        Args:
            **fields (Unpack[UserIdToOpenUserIdBody]): 必填参数为 user_id_list。按 UserIdToOpenUserIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            UserIdToOpenUserIdResponse: 包含 open_user_id_list、invalid_user_id_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96516
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/batch/userid_to_openuserid",
            json=self._checked_body(UserIdToOpenUserIdBody, fields),
            unsupported=("self-built",),
            result_processor=response_parser(UserIdToOpenUserIdResponse),
        )

    getresult = get_result
    openuserid_to_userid = open_user_id_to_user_id
    replaceparty = replace_party
    replaceuser = replace_user
    syncuser = sync_user
    userid_to_openuserid = user_id_to_open_user_id
