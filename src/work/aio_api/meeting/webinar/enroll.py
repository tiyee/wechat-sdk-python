# Generated from src/work/api/meeting/webinar/enroll.py by tools/generate_aio_api.py.
"""企业微信网络研讨会报名接口."""

from typing_extensions import Unpack

from .....core.responses import response_parser
from ....models.meeting.webinar.enroll import (
    ApproveBody,
    ApproveResponse,
    DeleteBody,
    DeleteResponse,
    GetConfigBody,
    GetConfigResponse,
    ImportBody,
    ImportResponse,
    ListBody,
    ListResponse,
    QueryByTmpOpenIdBody,
    QueryByTmpOpenIdResponse,
    SetConfigBody,
    SetConfigResponse,
)
from ... import WorkAPI


class EnrollAPI(WorkAPI):
    """企业微信网络研讨会报名接口."""

    async def approve(self, **fields: Unpack[ApproveBody]) -> ApproveResponse:
        """接口英文名：approve.

        该接口用于审批网络研讨会报名信息。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[ApproveBody]): 必填参数为 meeting_id、enroll_id_list、action。按 ApproveBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ApproveResponse: 包含 handled_count。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98877
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/enroll/approve",
            json=self._checked_body(ApproveBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ApproveResponse),
        )

    async def delete(self, **fields: Unpack[DeleteBody]) -> DeleteResponse:
        """接口英文名：delete.

        该接口用于删除网络研讨会报名信息。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[DeleteBody]): 必填参数为 meeting_id、enroll_id_list。按 DeleteBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            DeleteResponse: 包含 total_count。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98881
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/enroll/delete",
            json=self._checked_body(DeleteBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(DeleteResponse),
        )

    async def get_config(self, **fields: Unpack[GetConfigBody]) -> GetConfigResponse:
        """接口英文名：get_config.

        该接口用于获取网络研讨会报名配置。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[GetConfigBody]): 必填参数为 meeting_id。按 GetConfigBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetConfigResponse: 包含 approve_type、is_collect_question、no_registration_needed_for_staff、question_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98874
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/enroll/get_config",
            json=self._checked_body(GetConfigBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetConfigResponse),
        )

    async def import_(self, **fields: Unpack[ImportBody]) -> ImportResponse:
        """接口英文名：import.

        该接口用于导入网络研讨会报名信息。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[ImportBody]): 必填参数为 meeting_id、enroll_list。按 ImportBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ImportResponse: 包含 total_count、enroll_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98880
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/enroll/import",
            json=self._checked_body(ImportBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ImportResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取网络研讨会报名信息。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[ListBody]): 必填参数为 meeting_id。按 ListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListResponse: 包含 has_more、next_cursor、enroll_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98876
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/enroll/list",
            json=self._checked_body(ListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ListResponse),
        )

    async def query_by_tmp_open_id(
        self, **fields: Unpack[QueryByTmpOpenIdBody]
    ) -> QueryByTmpOpenIdResponse:
        """接口英文名：query_by_tmp_openid.

        该接口用于获取网络研讨会成员报名 ID。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[QueryByTmpOpenIdBody]): 必填参数为 meeting_id、tmp_open_id_list。按 QueryByTmpOpenIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            QueryByTmpOpenIdResponse: 包含 enroll_id_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98873
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/enroll/query_by_tmp_openid",
            json=self._checked_body(QueryByTmpOpenIdBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(QueryByTmpOpenIdResponse),
        )

    async def set_config(self, **fields: Unpack[SetConfigBody]) -> SetConfigResponse:
        """接口英文名：set_config.

        该接口用于修改网络研讨会报名配置。

        仅已配置在会议可调用列表中的自建应用可调用。

        Args:
            **fields (Unpack[SetConfigBody]): 必填参数为 meeting_id。按 SetConfigBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            SetConfigResponse: 包含 question_count。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98875
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/webinar/enroll/set_config",
            json=self._checked_body(SetConfigBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(SetConfigResponse),
        )

    query_by_tmp_openid = query_by_tmp_open_id
