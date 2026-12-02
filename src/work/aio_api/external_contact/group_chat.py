# Generated from src/work/api/external_contact/group_chat.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.external_contact.group_chat import (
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


class GroupChatAPI(WorkAPI):
    async def add_join_way(
        self, **fields: Unpack[AddJoinWayBody]
    ) -> AddJoinWayResponse:
        """接口英文名：add_join_way

        该接口用于配置客户群进群方式。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddJoinWayBody]
        :returns: AddJoinWayResponse 对象，保留微信返回的业务字段。
        :rtype: AddJoinWayResponse

        https://developer.work.weixin.qq.com/document/path/92229
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/groupchat/add_join_way",
            json=self._checked_body(AddJoinWayBody, fields),
            result_processor=response_parser(AddJoinWayResponse),
        )

    async def del_join_way(self, **fields: Unpack[DelJoinWayBody]) -> StatusResponse:
        """接口英文名：del_join_way

        该接口用于删除客户群进群方式配置。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelJoinWayBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92229
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/groupchat/del_join_way",
            json=self._checked_body(DelJoinWayBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get(self, **fields: Unpack[GetBody]) -> GetResponse:
        """接口英文名：get

        该接口用于获取客户群详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetBody]
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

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
        """接口英文名：get_join_way

        该接口用于获取客户群进群方式配置。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetJoinWayBody]
        :returns: GetJoinWayResponse 对象，保留微信返回的业务字段。
        :rtype: GetJoinWayResponse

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
        """接口英文名：get_new_external_userid

        该接口用于转换客户群成员external_userid。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetNewExternalUserIdBody]
        自建应用暂不支持此接口。

        :returns: GetNewExternalUserIdResponse 对象，保留微信返回的业务字段。
        :rtype: GetNewExternalUserIdResponse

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
        """接口英文名：get_room_template_list

        该接口用于获取群模板列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetRoomTemplateListBody]
        :returns: GetRoomTemplateListResponse 对象，保留微信返回的业务字段。
        :rtype: GetRoomTemplateListResponse

        https://developer.work.weixin.qq.com/document/path/92229
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/groupchat/get_room_template_list",
            json=wire_body(GetRoomTemplateListBody, fields),
            result_processor=response_parser(GetRoomTemplateListResponse),
        )

    async def list(self, **fields: Unpack[ListBody]) -> ListResponse:
        """接口英文名：list

        该接口用于获取客户群列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListBody]
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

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
        """接口英文名：onjob_transfer

        该接口用于分配在职成员的客户群。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[OnJobTransferBody]
        :returns: OnJobTransferResponse 对象，保留微信返回的业务字段。
        :rtype: OnJobTransferResponse

        https://developer.work.weixin.qq.com/document/path/95703
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/groupchat/onjob_transfer",
            json=self._checked_body(OnJobTransferBody, fields),
            result_processor=response_parser(OnJobTransferResponse),
        )

    async def statistic(self, **fields: Unpack[StatisticBody]) -> StatisticResponse:
        """接口英文名：statistic

        该接口用于按群主聚合的方式。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[StatisticBody]
        :returns: StatisticResponse 对象，保留微信返回的业务字段。
        :rtype: StatisticResponse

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
        """接口英文名：statistic_group_by_day

        该接口用于按自然日聚合的方式。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[StatisticGroupByDayBody]
        :returns: StatisticGroupByDayResponse 对象，保留微信返回的业务字段。
        :rtype: StatisticGroupByDayResponse

        https://developer.work.weixin.qq.com/document/path/92133
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/groupchat/statistic_group_by_day",
            json=self._checked_body(StatisticGroupByDayBody, fields),
            result_processor=response_parser(StatisticGroupByDayResponse),
        )

    async def transfer(self, **fields: Unpack[TransferBody]) -> TransferResponse:
        """接口英文名：transfer

        该接口用于分配离职成员的客户群。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[TransferBody]
        :returns: TransferResponse 对象，保留微信返回的业务字段。
        :rtype: TransferResponse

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
        """接口英文名：update_join_way

        该接口用于更新客户群进群方式配置。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateJoinWayBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
