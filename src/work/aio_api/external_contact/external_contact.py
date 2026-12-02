# Generated from src/work/api/external_contact/external_contact.py by tools/generate_aio_api.py.
from typing import Optional

from typing_extensions import Unpack

from wechat_sdk.core.models import JSONValue, StatusResponse
from wechat_sdk.core.request import renamed_keywords
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.aio_api.external_contact.batch import BatchAPI
from wechat_sdk.work.aio_api.external_contact.customer_acquisition import (
    CustomerAcquisitionAPI,
)
from wechat_sdk.work.aio_api.external_contact.customer_acquisition_app import (
    CustomerAcquisitionAppAPI,
)
from wechat_sdk.work.aio_api.external_contact.customer_strategy import (
    CustomerStrategyAPI,
)
from wechat_sdk.work.aio_api.external_contact.group_chat import GroupChatAPI
from wechat_sdk.work.aio_api.external_contact.group_welcome_template import (
    GroupWelcomeTemplateAPI,
)
from wechat_sdk.work.aio_api.external_contact.message import MessageAPI
from wechat_sdk.work.aio_api.external_contact.moment_strategy import MomentStrategyAPI
from wechat_sdk.work.aio_api.external_contact.resigned import ResignedAPI
from wechat_sdk.work.models.external_contact.external_contact import (
    AddContactWayBody,
    AddContactWayResponse,
    AddCorpTagBody,
    AddCorpTagResponse,
    AddFollowRuleBody,
    AddFollowRuleResponse,
    AddInterceptRuleBody,
    AddInterceptRuleResponse,
    AddMomentTaskBody,
    AddMomentTaskResponse,
    AddMsgTemplateBody,
    AddMsgTemplateResponse,
    AddPendingSubsciberBody,
    AddPendingSubsciberResponse,
    AddProductAlbumBody,
    AddProductAlbumResponse,
    AddStrategyTagBody,
    AddStrategyTagResponse,
    BatchToExternalUserIdBody,
    BatchToExternalUserIdResponse,
    CancelGroupMsgSendBody,
    CancelMomentTaskBody,
    CheckFollowUserBody,
    CheckFollowUserResponse,
    CloseTempChatBody,
    ContactListBody,
    ContactListResponse,
    ConvertToOpenIdBody,
    CustomerAcquisitionQuotaResponse,
    DelContactWayBody,
    DelCorpTagBody,
    DeleteProductAlbumBody,
    DelFollowRuleBody,
    DelInterceptRuleBody,
    DelStrategyTagBody,
    EditCorpTagBody,
    EditFollowRuleBody,
    EditStrategyTagBody,
    EditSubscriberBody,
    FromServiceExternalUserIdBody,
    FromServiceExternalUserIdResponse,
    GetContactWayBody,
    GetContactWayResponse,
    GetCorpTagListBody,
    GetCorpTagListResponse,
    GetFollowUserListResponse,
    GetGroupMsgListV2Body,
    GetGroupMsgListV2Response,
    GetGroupMsgSendResultBody,
    GetGroupMsgSendResultResponse,
    GetGroupMsgTaskBody,
    GetGroupMsgTaskResponse,
    GetInterceptRuleBody,
    GetInterceptRuleListResponse,
    GetInterceptRuleResponse,
    GetMomentCommentsBody,
    GetMomentCommentsResponse,
    GetMomentCustomerListBody,
    GetMomentCustomerListResponse,
    GetMomentListBody,
    GetMomentListResponse,
    GetMomentSendResultBody,
    GetMomentSendResultResponse,
    GetMomentTaskBody,
    GetMomentTaskResponse,
    GetMomentTaskResultResponse,
    GetNewExternalUserIdBody,
    GetNewExternalUserIdResponse,
    GetPendingSubsciberBody,
    GetPendingSubsciberResponse,
    GetProductAlbumBody,
    GetProductAlbumListBody,
    GetProductAlbumListResponse,
    GetProductAlbumResponse,
    GetResponse,
    GetStrategyTagListBody,
    GetStrategyTagListResponse,
    GetSubscribeModeResponse,
    GetSubscribeQrCodeResponse,
    GetUnassignedListBody,
    GetUnassignedListResponse,
    GetUserBehaviorDataBody,
    GetUserBehaviorDataResponse,
    ListContactWayBody,
    ListContactWayResponse,
    ListFollowRuleResponse,
    ListPendingSubsciberBody,
    ListPendingSubsciberResponse,
    ListResponse,
    ListSubscriberBody,
    ListSubscriberResponse,
    MarkTagBody,
    OpenGidToChatIdBody,
    RemarkBody,
    RemindGroupMsgSendBody,
    RemoveSubscriberBody,
    SendWelcomeMsgBody,
    SetSubscribeModeBody,
    ToServiceExternalUserIdBody,
    TransferBody,
    TransferCustomerBody,
    TransferCustomerResponse,
    TransferResultBody,
    TransferResultResponse,
    UpdateContactWayBody,
    UpdateInterceptRuleBody,
    UpdatePendingSubsciberBody,
    UpdateProductAlbumBody,
)


class ExternalContactAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.batch = BatchAPI(client)
        self.customer_acquisition = CustomerAcquisitionAPI(client)
        self.customer_acquisition_app = CustomerAcquisitionAppAPI(client)
        self.customer_strategy = CustomerStrategyAPI(client)
        self.group_welcome_template = GroupWelcomeTemplateAPI(client)
        self.group_chat = self.groupchat = GroupChatAPI(client)
        self.message = MessageAPI(client)
        self.moment_strategy = MomentStrategyAPI(client)
        self.resigned = ResignedAPI(client)

    async def add_contact_way(
        self, **fields: Unpack[AddContactWayBody]
    ) -> AddContactWayResponse:
        """接口英文名：add_contact_way

        该接口用于配置客户联系「联系我」方式。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddContactWayBody]
        :returns: AddContactWayResponse 对象，保留微信返回的业务字段。
        :rtype: AddContactWayResponse

        https://developer.work.weixin.qq.com/document/path/92228
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/add_contact_way",
            json=self._checked_body(AddContactWayBody, fields),
            result_processor=response_parser(AddContactWayResponse),
        )

    async def add_corp_tag(
        self, **fields: Unpack[AddCorpTagBody]
    ) -> AddCorpTagResponse:
        """接口英文名：add_corp_tag

        该接口用于添加企业客户或班级标签。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddCorpTagBody]
        :returns: AddCorpTagResponse 对象，保留微信返回的业务字段。
        :rtype: AddCorpTagResponse

        https://developer.work.weixin.qq.com/document/path/92305
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/add_corp_tag",
            json=wire_body(AddCorpTagBody, fields),
            result_processor=response_parser(AddCorpTagResponse),
        )

    async def add_follow_rule(
        self, **fields: Unpack[AddFollowRuleBody]
    ) -> AddFollowRuleResponse:
        """接口英文名：add_follow_rule

        该接口用于添加规则配置。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddFollowRuleBody]
        :returns: AddFollowRuleResponse 对象，保留微信返回的业务字段。
        :rtype: AddFollowRuleResponse

        https://developer.work.weixin.qq.com/document/path/92289
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/add_follow_rule",
            json=self._checked_body(AddFollowRuleBody, fields),
            result_processor=response_parser(AddFollowRuleResponse),
        )

    async def add_intercept_rule(
        self, **fields: Unpack[AddInterceptRuleBody]
    ) -> AddInterceptRuleResponse:
        """接口英文名：add_intercept_rule

        该接口用于新建敏感词规则。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddInterceptRuleBody]
        :returns: AddInterceptRuleResponse 对象，保留微信返回的业务字段。
        :rtype: AddInterceptRuleResponse

        https://developer.work.weixin.qq.com/document/path/95097
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/add_intercept_rule",
            json=self._checked_body(AddInterceptRuleBody, fields),
            result_processor=response_parser(AddInterceptRuleResponse),
        )

    async def add_moment_task(
        self, **fields: Unpack[AddMomentTaskBody]
    ) -> AddMomentTaskResponse:
        """接口英文名：add_moment_task

        该接口用于创建发表任务。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddMomentTaskBody]
        :returns: AddMomentTaskResponse 对象，保留微信返回的业务字段。
        :rtype: AddMomentTaskResponse

        https://developer.work.weixin.qq.com/document/path/95094
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/add_moment_task",
            json=self._checked_body(
                AddMomentTaskBody, fields, any_of=("text", "attachments")
            ),
            result_processor=response_parser(AddMomentTaskResponse),
        )

    async def add_msg_template(
        self, **fields: Unpack[AddMsgTemplateBody]
    ) -> AddMsgTemplateResponse:
        """接口英文名：add_msg_template

        该接口用于创建企业群发。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddMsgTemplateBody]
        :returns: AddMsgTemplateResponse 对象，保留微信返回的业务字段。
        :rtype: AddMsgTemplateResponse

        https://developer.work.weixin.qq.com/document/path/92135
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/add_msg_template",
            json=self._checked_body(
                AddMsgTemplateBody, fields, any_of=("text", "attachments")
            ),
            result_processor=response_parser(AddMsgTemplateResponse),
        )

    async def add_pending_subsciber(
        self, **fields: Unpack[AddPendingSubsciberBody]
    ) -> AddPendingSubsciberResponse:
        """接口英文名：add_pending_subsciber

        该接口用于批量导入家长。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddPendingSubsciberBody]
        :returns: AddPendingSubsciberResponse 对象，保留微信返回的业务字段。
        :rtype: AddPendingSubsciberResponse

        https://developer.work.weixin.qq.com/document/path/92310
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/add_pending_subsciber",
            json=self._checked_body(AddPendingSubsciberBody, fields),
            result_processor=response_parser(AddPendingSubsciberResponse),
        )

    async def add_product_album(
        self, **fields: Unpack[AddProductAlbumBody]
    ) -> AddProductAlbumResponse:
        """接口英文名：add_product_album

        该接口用于创建商品图册。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddProductAlbumBody]
        :returns: AddProductAlbumResponse 对象，保留微信返回的业务字段。
        :rtype: AddProductAlbumResponse

        https://developer.work.weixin.qq.com/document/path/95096
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/add_product_album",
            json=self._checked_body(AddProductAlbumBody, fields),
            result_processor=response_parser(AddProductAlbumResponse),
        )

    async def add_strategy_tag(
        self, **fields: Unpack[AddStrategyTagBody]
    ) -> AddStrategyTagResponse:
        """接口英文名：add_strategy_tag

        该接口用于为指定规则组创建企业客户标签。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[AddStrategyTagBody]
        :returns: AddStrategyTagResponse 对象，保留微信返回的业务字段。
        :rtype: AddStrategyTagResponse

        https://developer.work.weixin.qq.com/document/path/94882
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/add_strategy_tag",
            json=self._checked_body(AddStrategyTagBody, fields),
            result_processor=response_parser(AddStrategyTagResponse),
        )

    async def batch_to_external_user_id(
        self, **fields: Unpack[BatchToExternalUserIdBody]
    ) -> BatchToExternalUserIdResponse:
        """接口英文名：batch_to_external_userid

        该接口用于手机号转外部联系人ID。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[BatchToExternalUserIdBody]
        :returns: BatchToExternalUserIdResponse 对象，保留微信返回的业务字段。
        :rtype: BatchToExternalUserIdResponse

        https://developer.work.weixin.qq.com/document/path/92506
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/batch_to_external_userid",
            json=self._checked_body(BatchToExternalUserIdBody, fields),
            result_processor=response_parser(BatchToExternalUserIdResponse),
        )

    async def cancel_group_msg_send(
        self, **fields: Unpack[CancelGroupMsgSendBody]
    ) -> StatusResponse:
        """接口英文名：cancel_groupmsg_send

        该接口用于停止企业群发。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CancelGroupMsgSendBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/97611
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/cancel_groupmsg_send",
            json=self._checked_body(CancelGroupMsgSendBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def cancel_moment_task(
        self, **fields: Unpack[CancelMomentTaskBody]
    ) -> StatusResponse:
        """接口英文名：cancel_moment_task

        该接口用于停止发表企业朋友圈。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CancelMomentTaskBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/97612
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/cancel_moment_task",
            json=self._checked_body(CancelMomentTaskBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def check_follow_user(
        self, **fields: Unpack[CheckFollowUserBody]
    ) -> CheckFollowUserResponse:
        """接口英文名：check_follow_user

        该接口用于检查用户是否配置了客户联系功能使用权限。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CheckFollowUserBody]
        :returns: CheckFollowUserResponse 对象，保留微信返回的业务字段。
        :rtype: CheckFollowUserResponse

        https://developer.work.weixin.qq.com/document/path/96312
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/check_follow_user",
            json=wire_body(CheckFollowUserBody, fields),
            result_processor=response_parser(CheckFollowUserResponse),
        )

    async def close_temp_chat(
        self, **fields: Unpack[CloseTempChatBody]
    ) -> StatusResponse:
        """接口英文名：close_temp_chat

        该接口用于结束临时会话。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CloseTempChatBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92228
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/close_temp_chat",
            json=self._checked_body(CloseTempChatBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def contact_list(
        self, **fields: Unpack[ContactListBody]
    ) -> ContactListResponse:
        """接口英文名：contact_list

        该接口用于获取已服务的外部联系人。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ContactListBody]
        :returns: ContactListResponse 对象，保留微信返回的业务字段。
        :rtype: ContactListResponse

        https://developer.work.weixin.qq.com/document/path/99434
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/contact_list",
            json=wire_body(ContactListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(ContactListResponse),
        )

    async def convert_to_open_id(
        self, **fields: Unpack[ConvertToOpenIdBody]
    ) -> StatusResponse:
        """接口英文名：convert_to_openid

        该接口用于外部联系人openid转换。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ConvertToOpenIdBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92323
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/convert_to_openid",
            json=self._checked_body(ConvertToOpenIdBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def customer_acquisition_quota(self) -> CustomerAcquisitionQuotaResponse:
        """接口英文名：customer_acquisition_quota

        该接口用于查询剩余使用量。

        :returns: CustomerAcquisitionQuotaResponse 对象，保留微信返回的业务字段。
        :rtype: CustomerAcquisitionQuotaResponse

        https://developer.work.weixin.qq.com/document/path/97375
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/externalcontact/customer_acquisition_quota",
            result_processor=response_parser(CustomerAcquisitionQuotaResponse),
        )

    async def del_contact_way(
        self, **fields: Unpack[DelContactWayBody]
    ) -> StatusResponse:
        """接口英文名：del_contact_way

        该接口用于删除企业已配置的「联系我」方式。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelContactWayBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92228
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/del_contact_way",
            json=self._checked_body(DelContactWayBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def del_corp_tag(self, **fields: Unpack[DelCorpTagBody]) -> StatusResponse:
        """接口英文名：del_corp_tag

        该接口用于删除企业客户或班级标签。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelCorpTagBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92305
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/del_corp_tag",
            json=self._checked_body(
                DelCorpTagBody, fields, any_of=("tag_id", "group_id")
            ),
            result_processor=response_parser(StatusResponse),
        )

    async def del_follow_rule(
        self, **fields: Unpack[DelFollowRuleBody]
    ) -> StatusResponse:
        """接口英文名：del_follow_rule

        该接口用于删除规则配置。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelFollowRuleBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92289
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/del_follow_rule",
            json=self._checked_body(DelFollowRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def del_intercept_rule(
        self, **fields: Unpack[DelInterceptRuleBody]
    ) -> StatusResponse:
        """接口英文名：del_intercept_rule

        该接口用于删除敏感词规则。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelInterceptRuleBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/95097
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/del_intercept_rule",
            json=self._checked_body(DelInterceptRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def del_pending_subsciber(self, **fields: JSONValue) -> StatusResponse:
        """接口英文名：del_pending_subsciber

        该接口用于批量删除家长。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92310
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/del_pending_subsciber",
            json=fields,
            result_processor=response_parser(StatusResponse),
        )

    async def del_strategy_tag(
        self, **fields: Unpack[DelStrategyTagBody]
    ) -> StatusResponse:
        """接口英文名：del_strategy_tag

        该接口用于删除指定规则组下的企业客户标签。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DelStrategyTagBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/94882
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/del_strategy_tag",
            json=self._checked_body(
                DelStrategyTagBody, fields, any_of=("tag_id", "group_id")
            ),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_product_album(
        self, **fields: Unpack[DeleteProductAlbumBody]
    ) -> StatusResponse:
        """接口英文名：delete_product_album

        该接口用于删除商品图册。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[DeleteProductAlbumBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/95096
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/delete_product_album",
            json=self._checked_body(DeleteProductAlbumBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def edit_corp_tag(self, **fields: Unpack[EditCorpTagBody]) -> StatusResponse:
        """接口英文名：edit_corp_tag

        该接口用于编辑企业客户或班级标签。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[EditCorpTagBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92305
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/edit_corp_tag",
            json=self._checked_body(EditCorpTagBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def edit_follow_rule(
        self, **fields: Unpack[EditFollowRuleBody]
    ) -> StatusResponse:
        """接口英文名：edit_follow_rule

        该接口用于编辑规则配置。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[EditFollowRuleBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92289
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/edit_follow_rule",
            json=self._checked_body(EditFollowRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def edit_strategy_tag(
        self, **fields: Unpack[EditStrategyTagBody]
    ) -> StatusResponse:
        """接口英文名：edit_strategy_tag

        该接口用于编辑指定规则组下的企业客户标签。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[EditStrategyTagBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/94882
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/edit_strategy_tag",
            json=self._checked_body(EditStrategyTagBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def edit_subscriber(
        self, **fields: Unpack[EditSubscriberBody]
    ) -> StatusResponse:
        """接口英文名：edit_subscriber

        该接口用于编辑已关注「学校通知」的家长。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[EditSubscriberBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92308
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/edit_subscriber",
            json=self._checked_body(EditSubscriberBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def from_service_external_user_id(
        self, **fields: Unpack[FromServiceExternalUserIdBody]
    ) -> FromServiceExternalUserIdResponse:
        """接口英文名：from_service_external_userid

        该接口用于external_userid转换。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FromServiceExternalUserIdBody]
        代开发应用、第三方应用暂不支持此接口。

        :returns: FromServiceExternalUserIdResponse 对象，保留微信返回的业务字段。
        :rtype: FromServiceExternalUserIdResponse

        https://developer.work.weixin.qq.com/document/path/95884
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/from_service_external_userid",
            json=self._checked_body(FromServiceExternalUserIdBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(FromServiceExternalUserIdResponse),
        )

    @renamed_keywords(external_userid="external_user_id")
    async def get(
        self, *, external_user_id: str, cursor: Optional[str] = None
    ) -> GetResponse:
        """接口英文名：get

        该接口用于获取客户详情。

        :type external_user_id: str
        :type cursor: Optional[str]
        :returns: GetResponse 对象，保留微信返回的业务字段。
        :rtype: GetResponse

        https://developer.work.weixin.qq.com/document/path/92114
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/externalcontact/get",
            params={"external_userid": external_user_id, "cursor": cursor},
            result_processor=response_parser(GetResponse),
        )

    async def get_contact_way(
        self, **fields: Unpack[GetContactWayBody]
    ) -> GetContactWayResponse:
        """接口英文名：get_contact_way

        该接口用于获取企业已配置的「联系我」方式。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetContactWayBody]
        :returns: GetContactWayResponse 对象，保留微信返回的业务字段。
        :rtype: GetContactWayResponse

        https://developer.work.weixin.qq.com/document/path/92228
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/get_contact_way",
            json=self._checked_body(GetContactWayBody, fields),
            result_processor=response_parser(GetContactWayResponse),
        )

    async def get_corp_tag_list(
        self, **fields: Unpack[GetCorpTagListBody]
    ) -> GetCorpTagListResponse:
        """接口英文名：get_corp_tag_list

        该接口用于获取企业客户或班级标签库。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetCorpTagListBody]
        :returns: GetCorpTagListResponse 对象，保留微信返回的业务字段。
        :rtype: GetCorpTagListResponse

        https://developer.work.weixin.qq.com/document/path/92305
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/get_corp_tag_list",
            json=wire_body(GetCorpTagListBody, fields),
            result_processor=response_parser(GetCorpTagListResponse),
        )

    async def get_follow_user_list(self) -> GetFollowUserListResponse:
        """接口英文名：get_follow_user_list

        该接口用于获取配置了客户联系功能的成员列表。

        :returns: GetFollowUserListResponse 对象，保留微信返回的业务字段。
        :rtype: GetFollowUserListResponse

        https://developer.work.weixin.qq.com/document/path/92571
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/externalcontact/get_follow_user_list",
            result_processor=response_parser(GetFollowUserListResponse),
        )

    async def get_group_msg_list_v2(
        self, **fields: Unpack[GetGroupMsgListV2Body]
    ) -> GetGroupMsgListV2Response:
        """接口英文名：get_groupmsg_list_v2

        该接口用于获取群发记录列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetGroupMsgListV2Body]
        :returns: GetGroupMsgListV2Response 对象，保留微信返回的业务字段。
        :rtype: GetGroupMsgListV2Response

        https://developer.work.weixin.qq.com/document/path/93338
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/get_groupmsg_list_v2",
            json=self._checked_body(GetGroupMsgListV2Body, fields),
            result_processor=response_parser(GetGroupMsgListV2Response),
        )

    async def get_group_msg_send_result(
        self, **fields: Unpack[GetGroupMsgSendResultBody]
    ) -> GetGroupMsgSendResultResponse:
        """接口英文名：get_groupmsg_send_result

        该接口用于获取企业群发成员执行结果。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetGroupMsgSendResultBody]
        :returns: GetGroupMsgSendResultResponse 对象，保留微信返回的业务字段。
        :rtype: GetGroupMsgSendResultResponse

        https://developer.work.weixin.qq.com/document/path/93338
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/get_groupmsg_send_result",
            json=self._checked_body(GetGroupMsgSendResultBody, fields),
            result_processor=response_parser(GetGroupMsgSendResultResponse),
        )

    async def get_group_msg_task(
        self, **fields: Unpack[GetGroupMsgTaskBody]
    ) -> GetGroupMsgTaskResponse:
        """接口英文名：get_groupmsg_task

        该接口用于获取群发成员发送任务列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetGroupMsgTaskBody]
        :returns: GetGroupMsgTaskResponse 对象，保留微信返回的业务字段。
        :rtype: GetGroupMsgTaskResponse

        https://developer.work.weixin.qq.com/document/path/93338
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/get_groupmsg_task",
            json=self._checked_body(GetGroupMsgTaskBody, fields),
            result_processor=response_parser(GetGroupMsgTaskResponse),
        )

    async def get_intercept_rule(
        self, **fields: Unpack[GetInterceptRuleBody]
    ) -> GetInterceptRuleResponse:
        """接口英文名：get_intercept_rule

        该接口用于获取敏感词规则详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetInterceptRuleBody]
        :returns: GetInterceptRuleResponse 对象，保留微信返回的业务字段。
        :rtype: GetInterceptRuleResponse

        https://developer.work.weixin.qq.com/document/path/95097
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/get_intercept_rule",
            json=self._checked_body(GetInterceptRuleBody, fields),
            result_processor=response_parser(GetInterceptRuleResponse),
        )

    async def get_intercept_rule_list(self) -> GetInterceptRuleListResponse:
        """接口英文名：get_intercept_rule_list

        该接口用于获取敏感词规则列表。

        :returns: GetInterceptRuleListResponse 对象，保留微信返回的业务字段。
        :rtype: GetInterceptRuleListResponse

        https://developer.work.weixin.qq.com/document/path/95097
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/externalcontact/get_intercept_rule_list",
            result_processor=response_parser(GetInterceptRuleListResponse),
        )

    async def get_moment_comments(
        self, **fields: Unpack[GetMomentCommentsBody]
    ) -> GetMomentCommentsResponse:
        """接口英文名：get_moment_comments

        该接口用于获取客户朋友圈的互动数据。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetMomentCommentsBody]
        :returns: GetMomentCommentsResponse 对象，保留微信返回的业务字段。
        :rtype: GetMomentCommentsResponse

        https://developer.work.weixin.qq.com/document/path/93333
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/get_moment_comments",
            json=self._checked_body(GetMomentCommentsBody, fields),
            result_processor=response_parser(GetMomentCommentsResponse),
        )

    async def get_moment_customer_list(
        self, **fields: Unpack[GetMomentCustomerListBody]
    ) -> GetMomentCustomerListResponse:
        """接口英文名：get_moment_customer_list

        该接口用于获取客户朋友圈发表时选择的可见范围。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetMomentCustomerListBody]
        :returns: GetMomentCustomerListResponse 对象，保留微信返回的业务字段。
        :rtype: GetMomentCustomerListResponse

        https://developer.work.weixin.qq.com/document/path/93333
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/get_moment_customer_list",
            json=self._checked_body(GetMomentCustomerListBody, fields),
            result_processor=response_parser(GetMomentCustomerListResponse),
        )

    async def get_moment_list(
        self, **fields: Unpack[GetMomentListBody]
    ) -> GetMomentListResponse:
        """接口英文名：get_moment_list

        该接口用于获取企业全部的发表列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetMomentListBody]
        :returns: GetMomentListResponse 对象，保留微信返回的业务字段。
        :rtype: GetMomentListResponse

        https://developer.work.weixin.qq.com/document/path/93333
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/get_moment_list",
            json=self._checked_body(GetMomentListBody, fields),
            result_processor=response_parser(GetMomentListResponse),
        )

    async def get_moment_send_result(
        self, **fields: Unpack[GetMomentSendResultBody]
    ) -> GetMomentSendResultResponse:
        """接口英文名：get_moment_send_result

        该接口用于获取客户朋友圈发表后的可见客户列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetMomentSendResultBody]
        :returns: GetMomentSendResultResponse 对象，保留微信返回的业务字段。
        :rtype: GetMomentSendResultResponse

        https://developer.work.weixin.qq.com/document/path/93333
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/get_moment_send_result",
            json=self._checked_body(GetMomentSendResultBody, fields),
            result_processor=response_parser(GetMomentSendResultResponse),
        )

    async def get_moment_task(
        self, **fields: Unpack[GetMomentTaskBody]
    ) -> GetMomentTaskResponse:
        """接口英文名：get_moment_task

        该接口用于获取客户朋友圈企业发表的列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetMomentTaskBody]
        :returns: GetMomentTaskResponse 对象，保留微信返回的业务字段。
        :rtype: GetMomentTaskResponse

        https://developer.work.weixin.qq.com/document/path/93333
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/get_moment_task",
            json=self._checked_body(GetMomentTaskBody, fields),
            result_processor=response_parser(GetMomentTaskResponse),
        )

    @renamed_keywords(jobid="job_id")
    async def get_moment_task_result(
        self, *, job_id: str
    ) -> GetMomentTaskResultResponse:
        """接口英文名：get_moment_task_result

        该接口用于获取任务创建结果。

        :type job_id: str
        :returns: GetMomentTaskResultResponse 对象，保留微信返回的业务字段。
        :rtype: GetMomentTaskResultResponse

        https://developer.work.weixin.qq.com/document/path/95094
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/externalcontact/get_moment_task_result",
            params={"jobid": job_id},
            result_processor=response_parser(GetMomentTaskResultResponse),
        )

    async def get_new_external_user_id(
        self, **fields: Unpack[GetNewExternalUserIdBody]
    ) -> GetNewExternalUserIdResponse:
        """接口英文名：get_new_external_userid

        该接口用于转换external_userid。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetNewExternalUserIdBody]
        自建应用暂不支持此接口。

        :returns: GetNewExternalUserIdResponse 对象，保留微信返回的业务字段。
        :rtype: GetNewExternalUserIdResponse

        https://developer.work.weixin.qq.com/document/path/96516
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/get_new_external_userid",
            json=self._checked_body(GetNewExternalUserIdBody, fields),
            unsupported=("self-built",),
            result_processor=response_parser(GetNewExternalUserIdResponse),
        )

    async def get_pending_subsciber(
        self, **fields: Unpack[GetPendingSubsciberBody]
    ) -> GetPendingSubsciberResponse:
        """接口英文名：get_pending_subsciber

        该接口用于获取家长信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetPendingSubsciberBody]
        :returns: GetPendingSubsciberResponse 对象，保留微信返回的业务字段。
        :rtype: GetPendingSubsciberResponse

        https://developer.work.weixin.qq.com/document/path/92310
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/get_pending_subsciber",
            json=self._checked_body(GetPendingSubsciberBody, fields),
            result_processor=response_parser(GetPendingSubsciberResponse),
        )

    async def get_product_album(
        self, **fields: Unpack[GetProductAlbumBody]
    ) -> GetProductAlbumResponse:
        """接口英文名：get_product_album

        该接口用于获取商品图册。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetProductAlbumBody]
        :returns: GetProductAlbumResponse 对象，保留微信返回的业务字段。
        :rtype: GetProductAlbumResponse

        https://developer.work.weixin.qq.com/document/path/95096
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/get_product_album",
            json=self._checked_body(GetProductAlbumBody, fields),
            result_processor=response_parser(GetProductAlbumResponse),
        )

    async def get_product_album_list(
        self, **fields: Unpack[GetProductAlbumListBody]
    ) -> GetProductAlbumListResponse:
        """接口英文名：get_product_album_list

        该接口用于获取商品图册列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetProductAlbumListBody]
        :returns: GetProductAlbumListResponse 对象，保留微信返回的业务字段。
        :rtype: GetProductAlbumListResponse

        https://developer.work.weixin.qq.com/document/path/95096
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/get_product_album_list",
            json=wire_body(GetProductAlbumListBody, fields),
            result_processor=response_parser(GetProductAlbumListResponse),
        )

    async def get_strategy_tag_list(
        self, **fields: Unpack[GetStrategyTagListBody]
    ) -> GetStrategyTagListResponse:
        """接口英文名：get_strategy_tag_list

        该接口用于获取指定规则组下的企业客户标签。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetStrategyTagListBody]
        :returns: GetStrategyTagListResponse 对象，保留微信返回的业务字段。
        :rtype: GetStrategyTagListResponse

        https://developer.work.weixin.qq.com/document/path/94882
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/get_strategy_tag_list",
            json=wire_body(GetStrategyTagListBody, fields),
            result_processor=response_parser(GetStrategyTagListResponse),
        )

    async def get_subscribe_mode(self) -> GetSubscribeModeResponse:
        """接口英文名：get_subscribe_mode

        该接口用于获取关注「学校通知」的模式。

        :returns: GetSubscribeModeResponse 对象，保留微信返回的业务字段。
        :rtype: GetSubscribeModeResponse

        https://developer.work.weixin.qq.com/document/path/92318
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/externalcontact/get_subscribe_mode",
            result_processor=response_parser(GetSubscribeModeResponse),
        )

    async def get_subscribe_qr_code(self) -> GetSubscribeQrCodeResponse:
        """接口英文名：get_subscribe_qr_code

        该接口用于获取「学校通知」二维码。

        :returns: GetSubscribeQrCodeResponse 对象，保留微信返回的业务字段。
        :rtype: GetSubscribeQrCodeResponse

        https://developer.work.weixin.qq.com/document/path/92320
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/externalcontact/get_subscribe_qr_code",
            result_processor=response_parser(GetSubscribeQrCodeResponse),
        )

    async def get_unassigned_list(
        self, **fields: Unpack[GetUnassignedListBody]
    ) -> GetUnassignedListResponse:
        """接口英文名：get_unassigned_list

        该接口用于获取待分配的离职成员列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetUnassignedListBody]
        :returns: GetUnassignedListResponse 对象，保留微信返回的业务字段。
        :rtype: GetUnassignedListResponse

        https://developer.work.weixin.qq.com/document/path/92124
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/get_unassigned_list",
            json=wire_body(GetUnassignedListBody, fields),
            result_processor=response_parser(GetUnassignedListResponse),
        )

    async def get_user_behavior_data(
        self, **fields: Unpack[GetUserBehaviorDataBody]
    ) -> GetUserBehaviorDataResponse:
        """接口英文名：get_user_behavior_data

        该接口用于获取「联系客户统计」数据。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetUserBehaviorDataBody]
        :returns: GetUserBehaviorDataResponse 对象，保留微信返回的业务字段。
        :rtype: GetUserBehaviorDataResponse

        https://developer.work.weixin.qq.com/document/path/92132
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/get_user_behavior_data",
            json=self._checked_body(GetUserBehaviorDataBody, fields),
            result_processor=response_parser(GetUserBehaviorDataResponse),
        )

    @renamed_keywords(userid="user_id")
    async def list(self, *, user_id: str) -> ListResponse:
        """接口英文名：list

        该接口用于获取客户列表。

        :type user_id: str
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/92113
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/externalcontact/list",
            params={"userid": user_id},
            result_processor=response_parser(ListResponse),
        )

    async def list_contact_way(
        self, **fields: Unpack[ListContactWayBody]
    ) -> ListContactWayResponse:
        """接口英文名：list_contact_way

        该接口用于获取企业已配置的「联系我」列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListContactWayBody]
        :returns: ListContactWayResponse 对象，保留微信返回的业务字段。
        :rtype: ListContactWayResponse

        https://developer.work.weixin.qq.com/document/path/92228
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/list_contact_way",
            json=wire_body(ListContactWayBody, fields),
            result_processor=response_parser(ListContactWayResponse),
        )

    async def list_follow_rule(self) -> ListFollowRuleResponse:
        """接口英文名：list_follow_rule

        该接口用于获取家长可添加老师的规则配置。

        :returns: ListFollowRuleResponse 对象，保留微信返回的业务字段。
        :rtype: ListFollowRuleResponse

        https://developer.work.weixin.qq.com/document/path/92289
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/externalcontact/list_follow_rule",
            result_processor=response_parser(ListFollowRuleResponse),
        )

    async def list_pending_subsciber(
        self, **fields: Unpack[ListPendingSubsciberBody]
    ) -> ListPendingSubsciberResponse:
        """接口英文名：list_pending_subsciber

        该接口用于获取家长列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListPendingSubsciberBody]
        :returns: ListPendingSubsciberResponse 对象，保留微信返回的业务字段。
        :rtype: ListPendingSubsciberResponse

        https://developer.work.weixin.qq.com/document/path/92310
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/list_pending_subsciber",
            json=self._checked_body(ListPendingSubsciberBody, fields),
            result_processor=response_parser(ListPendingSubsciberResponse),
        )

    async def list_subscriber(
        self, **fields: Unpack[ListSubscriberBody]
    ) -> ListSubscriberResponse:
        """接口英文名：list_subscriber

        该接口用于获取已关注「学校通知」的家长列表。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ListSubscriberBody]
        :returns: ListSubscriberResponse 对象，保留微信返回的业务字段。
        :rtype: ListSubscriberResponse

        https://developer.work.weixin.qq.com/document/path/92288
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/list_subscriber",
            json=wire_body(ListSubscriberBody, fields),
            result_processor=response_parser(ListSubscriberResponse),
        )

    async def mark_tag(self, **fields: Unpack[MarkTagBody]) -> StatusResponse:
        """接口英文名：mark_tag

        该接口用于编辑客户企业标签。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[MarkTagBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92118
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/mark_tag",
            json=self._checked_body(MarkTagBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def open_gid_to_chat_id(
        self, **fields: Unpack[OpenGidToChatIdBody]
    ) -> StatusResponse:
        """接口英文名：opengid_to_chatid

        该接口用于客户群opengid转换。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[OpenGidToChatIdBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/94822
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/opengid_to_chatid",
            json=self._checked_body(OpenGidToChatIdBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def remark(self, **fields: Unpack[RemarkBody]) -> StatusResponse:
        """接口英文名：remark

        该接口用于修改客户备注信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[RemarkBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92115
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/remark",
            json=self._checked_body(RemarkBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def remind_group_msg_send(
        self, **fields: Unpack[RemindGroupMsgSendBody]
    ) -> StatusResponse:
        """接口英文名：remind_groupmsg_send

        该接口用于提醒成员群发。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[RemindGroupMsgSendBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/97610
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/remind_groupmsg_send",
            json=self._checked_body(RemindGroupMsgSendBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def remove_subscriber(
        self, **fields: Unpack[RemoveSubscriberBody]
    ) -> StatusResponse:
        """接口英文名：remove_subscriber

        该接口用于移除已关注「学校通知」的家长。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[RemoveSubscriberBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92309
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/remove_subscriber",
            json=self._checked_body(RemoveSubscriberBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def send_welcome_msg(
        self, **fields: Unpack[SendWelcomeMsgBody]
    ) -> StatusResponse:
        """接口英文名：send_welcome_msg

        该接口用于发送新客户欢迎语。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SendWelcomeMsgBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92137
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/send_welcome_msg",
            json=self._checked_body(SendWelcomeMsgBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def set_subscribe_mode(
        self, **fields: Unpack[SetSubscribeModeBody]
    ) -> StatusResponse:
        """接口英文名：set_subscribe_mode

        该接口用于设置关注「学校通知」的模式。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetSubscribeModeBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92318
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/set_subscribe_mode",
            json=self._checked_body(SetSubscribeModeBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def to_service_external_user_id(
        self, **fields: Unpack[ToServiceExternalUserIdBody]
    ) -> StatusResponse:
        """接口英文名：to_service_external_userid

        该接口用于代开发应用external_userid转换。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ToServiceExternalUserIdBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/95195
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/to_service_external_userid",
            json=self._checked_body(ToServiceExternalUserIdBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def transfer(self, **fields: Unpack[TransferBody]) -> StatusResponse:
        """接口英文名：transfer

        该接口用于离职成员的外部联系人再分配。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[TransferBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92304
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/transfer",
            json=self._checked_body(TransferBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def transfer_customer(
        self, **fields: Unpack[TransferCustomerBody]
    ) -> TransferCustomerResponse:
        """接口英文名：transfer_customer

        该接口用于分配在职成员的客户。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[TransferCustomerBody]
        :returns: TransferCustomerResponse 对象，保留微信返回的业务字段。
        :rtype: TransferCustomerResponse

        https://developer.work.weixin.qq.com/document/path/92125
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/transfer_customer",
            json=self._checked_body(TransferCustomerBody, fields),
            result_processor=response_parser(TransferCustomerResponse),
        )

    async def transfer_result(
        self, **fields: Unpack[TransferResultBody]
    ) -> TransferResultResponse:
        """接口英文名：transfer_result

        该接口用于查询客户接替状态。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[TransferResultBody]
        :returns: TransferResultResponse 对象，保留微信返回的业务字段。
        :rtype: TransferResultResponse

        https://developer.work.weixin.qq.com/document/path/94088
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/transfer_result",
            json=self._checked_body(TransferResultBody, fields),
            result_processor=response_parser(TransferResultResponse),
        )

    async def update_contact_way(
        self, **fields: Unpack[UpdateContactWayBody]
    ) -> StatusResponse:
        """接口英文名：update_contact_way

        该接口用于更新企业已配置的「联系我」方式。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateContactWayBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92228
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/update_contact_way",
            json=self._checked_body(UpdateContactWayBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def update_intercept_rule(
        self, **fields: Unpack[UpdateInterceptRuleBody]
    ) -> StatusResponse:
        """接口英文名：update_intercept_rule

        该接口用于修改敏感词规则。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateInterceptRuleBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/95097
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/update_intercept_rule",
            json=self._checked_body(UpdateInterceptRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def update_pending_subsciber(
        self, **fields: Unpack[UpdatePendingSubsciberBody]
    ) -> StatusResponse:
        """接口英文名：update_pending_subsciber

        该接口用于修改家长信息。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdatePendingSubsciberBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/92310
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/update_pending_subsciber",
            json=self._checked_body(UpdatePendingSubsciberBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def update_product_album(
        self, **fields: Unpack[UpdateProductAlbumBody]
    ) -> StatusResponse:
        """接口英文名：update_product_album

        该接口用于编辑商品图册。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateProductAlbumBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/95096
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/update_product_album",
            json=self._checked_body(UpdateProductAlbumBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    batch_to_external_userid = batch_to_external_user_id
    cancel_groupmsg_send = cancel_group_msg_send
    convert_to_openid = convert_to_open_id
    from_service_external_userid = from_service_external_user_id
    get_groupmsg_list_v2 = get_group_msg_list_v2
    get_groupmsg_send_result = get_group_msg_send_result
    get_groupmsg_task = get_group_msg_task
    get_new_external_userid = get_new_external_user_id
    opengid_to_chatid = open_gid_to_chat_id
    remind_groupmsg_send = remind_group_msg_send
    to_service_external_userid = to_service_external_user_id


ExternalcontactAPI = ExternalContactAPI
