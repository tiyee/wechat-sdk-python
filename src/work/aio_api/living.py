# Generated from src/work/api/living.py by tools/generate_aio_api.py.
"""企业微信直播接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.request import renamed_keywords
from ...core.responses import response_parser
from ..models.living import (
    CancelBody,
    CreateBody,
    CreateResponse,
    DeleteReplayDataBody,
    GetLivingCodeBody,
    GetLivingCodeResponse,
    GetLivingInfoResponse,
    GetLivingShareInfoBody,
    GetLivingShareInfoResponse,
    GetUserAllLivingIdBody,
    GetUserAllLivingIdResponse,
    GetUserLivingIdBody,
    GetUserLivingIdResponse,
    GetWatchStatBody,
    GetWatchStatResponse,
    ModifyBody,
)
from ..models.query import LivingIdParams
from . import WorkAPI


class LivingAPI(WorkAPI):
    """企业微信直播接口."""

    async def cancel(self, **fields: Unpack[CancelBody]) -> StatusResponse:
        """接口英文名：cancel.

        该接口用于取消预约直播。

        Args:
            **fields (Unpack[CancelBody]): 必填参数为 living_id。按 CancelBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93638
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/living/cancel",
            json=self._checked_body(CancelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def create(self, **fields: Unpack[CreateBody]) -> CreateResponse:
        """接口英文名：create.

        该接口用于创建预约直播。

        Args:
            **fields (Unpack[CreateBody]): 必填参数为 anchor_user_id、theme、living_start、living_duration。按 CreateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CreateResponse: 包含 living_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93637
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/living/create",
            json=self._checked_body(CreateBody, fields),
            result_processor=response_parser(CreateResponse),
        )

    async def delete_replay_data(
        self, **fields: Unpack[DeleteReplayDataBody]
    ) -> StatusResponse:
        """接口英文名：delete_replay_data.

        该接口用于删除直播回放。

        Args:
            **fields (Unpack[DeleteReplayDataBody]): 必填参数为 living_id。按 DeleteReplayDataBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93743
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/living/delete_replay_data",
            json=self._checked_body(DeleteReplayDataBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_living_code(
        self, **fields: Unpack[GetLivingCodeBody]
    ) -> GetLivingCodeResponse:
        """接口英文名：get_living_code.

        该接口用于获取在微信中观看直播及回放的凭证。

        Args:
            **fields (Unpack[GetLivingCodeBody]): 必填参数为 living_id、open_id。按 GetLivingCodeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetLivingCodeResponse: 包含 living_code。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93641
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/living/get_living_code",
            json=self._checked_body(GetLivingCodeBody, fields),
            result_processor=response_parser(GetLivingCodeResponse),
        )

    @renamed_keywords(livingid="living_id")
    async def get_living_info(self, *, living_id: str) -> GetLivingInfoResponse:
        """接口英文名：get_living_info.

        该接口用于获取直播详情。

        Args:
            living_id (str): 待查询直播的 ID。

        Returns:
            GetLivingInfoResponse: 包含 living_info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93635
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/living/get_living_info",
            params=LivingIdParams(living_id=living_id).to_payload(),
            result_processor=response_parser(GetLivingInfoResponse),
        )

    async def get_living_share_info(
        self, **fields: Unpack[GetLivingShareInfoBody]
    ) -> GetLivingShareInfoResponse:
        """接口英文名：get_living_share_info.

        该接口用于获取跳转小程序商城的直播观众信息。

        Args:
            **fields (Unpack[GetLivingShareInfoBody]): 必填参数为 ww_share_code。按 GetLivingShareInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetLivingShareInfoResponse: 包含 living_id、viewer_user_id、viewer_external_user_id、invitor_user_id 等业务字段。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94442
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/living/get_living_share_info",
            json=self._checked_body(GetLivingShareInfoBody, fields),
            result_processor=response_parser(GetLivingShareInfoResponse),
        )

    async def get_user_all_living_id(
        self, **fields: Unpack[GetUserAllLivingIdBody]
    ) -> GetUserAllLivingIdResponse:
        """接口英文名：get_user_all_livingid.

        该接口用于获取老师直播ID列表。

        Args:
            **fields (Unpack[GetUserAllLivingIdBody]): 必填参数为 user_id。按 GetUserAllLivingIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetUserAllLivingIdResponse: 包含 next_cursor、living_id_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93739
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/living/get_user_all_livingid",
            json=self._checked_body(GetUserAllLivingIdBody, fields),
            result_processor=response_parser(GetUserAllLivingIdResponse),
        )

    async def get_user_living_id(
        self, **fields: Unpack[GetUserLivingIdBody]
    ) -> GetUserLivingIdResponse:
        """接口英文名：get_user_livingid.

        该接口用于获取成员直播ID列表。

        Args:
            **fields (Unpack[GetUserLivingIdBody]): 必填参数为 user_id、begin_time、end_time。按 GetUserLivingIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetUserLivingIdResponse: 包含 ending、next_key、living_id_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92735
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/living/get_user_livingid",
            json=self._checked_body(GetUserLivingIdBody, fields),
            result_processor=response_parser(GetUserLivingIdResponse),
        )

    async def get_watch_stat(
        self, **fields: Unpack[GetWatchStatBody]
    ) -> GetWatchStatResponse:
        """接口英文名：get_watch_stat.

        该接口用于获取直播观看明细。

        Args:
            **fields (Unpack[GetWatchStatBody]): 必填参数为 living_id。按 GetWatchStatBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetWatchStatResponse: 包含 ending、next_key、stat_info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93636
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/living/get_watch_stat",
            json=self._checked_body(GetWatchStatBody, fields),
            result_processor=response_parser(GetWatchStatResponse),
        )

    async def modify(self, **fields: Unpack[ModifyBody]) -> StatusResponse:
        """接口英文名：modify.

        该接口用于修改预约直播。

        Args:
            **fields (Unpack[ModifyBody]): 必填参数为 living_id。按 ModifyBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93640
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/living/modify",
            json=self._checked_body(ModifyBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    get_user_all_livingid = get_user_all_living_id
    get_user_livingid = get_user_living_id
