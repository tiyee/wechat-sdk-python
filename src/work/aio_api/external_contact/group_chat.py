# Generated from src/work/api/external_contact/group_chat.py by tools/generate_aio_api.py.
"""企业微信客户群接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ..._field_names import wire_body
from ...models.external_contact.group_chat import (
    AddJoinWayBody,
    AddJoinWayResponse,
    DelJoinWayBody,
    GetBody,
    GetJoinWayBody,
    GetJoinWayResponse,
    GetNewExternalUserIdBody,
    GetNewExternalUserIdResponse,
    GetResponse,
    GetRoomTemplateListBody,
    GetRoomTemplateListResponse,
    ListBody,
    ListResponse,
    OnJobTransferBody,
    OnJobTransferResponse,
    StatisticBody,
    StatisticGroupByDayBody,
    StatisticGroupByDayResponse,
    StatisticResponse,
    TransferBody,
    TransferResponse,
    UpdateJoinWayBody,
)
from .. import WorkAPI


class GroupChatAPI(WorkAPI):
    """企业微信客户群接口."""

    async def add_join_way(
        self, **fields: Unpack[AddJoinWayBody]
    ) -> AddJoinWayResponse:
        """接口英文名：add_join_way.

        该接口用于配置客户群进群方式。

        Args:
            **fields (Unpack[AddJoinWayBody]): 必填参数为 scene、chat_id_list。按 AddJoinWayBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddJoinWayResponse: 包含 config_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92229
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/groupchat/add_join_way",
            json=self._checked_body(AddJoinWayBody, fields),
            result_processor=response_parser(AddJoinWayResponse),
        )

    async def del_join_way(self, **fields: Unpack[DelJoinWayBody]) -> StatusResponse:
        """接口英文名：del_join_way.

        该接口用于删除客户群进群方式配置。

        Args:
            **fields (Unpack[DelJoinWayBody]): 必填参数为 config_id。按 DelJoinWayBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92229
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/groupchat/del_join_way",
            json=self._checked_body(DelJoinWayBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get.

        该接口用于获取客户群详情。

        Args:
            **fields (Unpack[GetBody]): 必填参数为 chat_id。按 GetBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetResponse: 包含 group_chat。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92122
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/groupchat/get",
            json=self._checked_body(GetBody, fields),
            result_processor=response_parser(GetResponse),
        )

    async def get_join_way(
        self, **fields: Unpack[GetJoinWayBody]
    ) -> GetJoinWayResponse:
        """接口英文名：get_join_way.

        该接口用于获取客户群进群方式配置。

        Args:
            **fields (Unpack[GetJoinWayBody]): 必填参数为 config_id。按 GetJoinWayBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetJoinWayResponse: 包含 join_way。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92229
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/groupchat/get_join_way",
            json=self._checked_body(GetJoinWayBody, fields),
            result_processor=response_parser(GetJoinWayResponse),
        )

    async def get_new_external_user_id(
        self, **fields: Unpack[GetNewExternalUserIdBody]
    ) -> GetNewExternalUserIdResponse:
        """接口英文名：get_new_external_userid.

        该接口用于转换客户群成员external_userid。

        Args:
            **fields (Unpack[GetNewExternalUserIdBody]): 必填参数为 chat_id、external_user_id_list。按 GetNewExternalUserIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetNewExternalUserIdResponse: 包含 external_user_id、new_external_user_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96516
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/groupchat/get_new_external_userid",
            json=self._checked_body(GetNewExternalUserIdBody, fields),
            unsupported=("self-built",),
            result_processor=response_parser(GetNewExternalUserIdResponse),
        )

    async def get_room_template_list(
        self, **fields: Unpack[GetRoomTemplateListBody]
    ) -> GetRoomTemplateListResponse:
        """接口英文名：get_room_template_list.

        该接口用于获取群模板列表。

        Args:
            **fields (Unpack[GetRoomTemplateListBody]): 按 GetRoomTemplateListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetRoomTemplateListResponse: 包含 next_cursor、room_template_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92229
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/groupchat/get_room_template_list",
            json=wire_body(GetRoomTemplateListBody, fields),
            result_processor=response_parser(GetRoomTemplateListResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list.

        该接口用于获取客户群列表。

        Args:
            **fields (Unpack[ListBody]): 必填参数为 limit。按 ListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListResponse: 包含 group_chat_list、next_cursor。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92120
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/groupchat/list",
            json=self._checked_body(ListBody, fields),
            result_processor=response_parser(ListResponse),
        )

    async def on_job_transfer(
        self, **fields: Unpack[OnJobTransferBody]
    ) -> OnJobTransferResponse:
        """接口英文名：onjob_transfer.

        该接口用于分配在职成员的客户群。

        Args:
            **fields (Unpack[OnJobTransferBody]): 必填参数为 chat_id_list、new_owner。按 OnJobTransferBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            OnJobTransferResponse: 包含 failed_chat_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95703
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/groupchat/onjob_transfer",
            json=self._checked_body(OnJobTransferBody, fields),
            result_processor=response_parser(OnJobTransferResponse),
        )

    async def statistic(self, **fields: Unpack[StatisticBody]) -> StatisticResponse:
        """接口英文名：statistic.

        该接口用于按群主聚合的方式。

        Args:
            **fields (Unpack[StatisticBody]): 必填参数为 day_begin_time。按 StatisticBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatisticResponse: 包含 total、next_offset、items。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92133
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/groupchat/statistic",
            json=self._checked_body(StatisticBody, fields),
            result_processor=response_parser(StatisticResponse),
        )

    async def statistic_group_by_day(
        self, **fields: Unpack[StatisticGroupByDayBody]
    ) -> StatisticGroupByDayResponse:
        """接口英文名：statistic_group_by_day.

        该接口用于按自然日聚合的方式。

        Args:
            **fields (Unpack[StatisticGroupByDayBody]): 必填参数为 day_begin_time。按 StatisticGroupByDayBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatisticGroupByDayResponse: 包含 items。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92133
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/groupchat/statistic_group_by_day",
            json=self._checked_body(StatisticGroupByDayBody, fields),
            result_processor=response_parser(StatisticGroupByDayResponse),
        )

    async def transfer(self, **fields: Unpack[TransferBody]) -> TransferResponse:
        """接口英文名：transfer.

        该接口用于分配离职成员的客户群。

        Args:
            **fields (Unpack[TransferBody]): 必填参数为 chat_id_list、new_owner。按 TransferBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            TransferResponse: 包含 failed_chat_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92127
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/groupchat/transfer",
            json=self._checked_body(TransferBody, fields),
            result_processor=response_parser(TransferResponse),
        )

    async def update_join_way(
        self, **fields: Unpack[UpdateJoinWayBody]
    ) -> StatusResponse:
        """接口英文名：update_join_way.

        该接口用于更新客户群进群方式配置。

        Args:
            **fields (Unpack[UpdateJoinWayBody]): 必填参数为 config_id、scene、chat_id_list。按 UpdateJoinWayBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92229
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/groupchat/update_join_way",
            json=self._checked_body(UpdateJoinWayBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    get_new_external_userid = get_new_external_user_id
    onjob_transfer = on_job_transfer


GroupchatAPI = GroupChatAPI
