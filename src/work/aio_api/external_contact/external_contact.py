# Generated from src/work/api/external_contact/external_contact.py by tools/generate_aio_api.py.
"""企业微信客户联系接口."""

from typing import Optional

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.request import renamed_keywords
from ....core.responses import response_parser
from ..._field_names import wire_body
from ...models.external_contact.external_contact import (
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
    DelPendingSubsciberBody,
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
from ...models.query import ExternalContactParams, JobIdParams, UserIdParams
from .. import WorkAPI


class ExternalContactAPI(WorkAPI):
    """企业微信客户联系接口."""

    async def add_contact_way(
        self, **fields: Unpack[AddContactWayBody]
    ) -> AddContactWayResponse:
        """接口英文名：add_contact_way.

        该接口用于配置客户联系「联系我」方式。

        Args:
            **fields (Unpack[AddContactWayBody]): 必填参数为 type、scene。按 AddContactWayBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddContactWayResponse: 包含 config_id、qr_code。

        Notes:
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
        """接口英文名：add_corp_tag.

        该接口用于添加企业客户或班级标签。

        Args:
            **fields (Unpack[AddCorpTagBody]): 按 AddCorpTagBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddCorpTagResponse: 包含 tag_group。

        Notes:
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
        """接口英文名：add_follow_rule.

        该接口用于添加规则配置。

        Args:
            **fields (Unpack[AddFollowRuleBody]): 必填参数为 external_subscriber_range、user_range。按 AddFollowRuleBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddFollowRuleResponse: 包含 rule_id。

        Notes:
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
        """接口英文名：add_intercept_rule.

        该接口用于新建敏感词规则。

        Args:
            **fields (Unpack[AddInterceptRuleBody]): 必填参数为 rule_name、word_list、intercept_type、applicable_range。按 AddInterceptRuleBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddInterceptRuleResponse: 包含 rule_id。

        Notes:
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
        """接口英文名：add_moment_task.

        该接口用于创建发表任务。

        Args:
            **fields (Unpack[AddMomentTaskBody]): 按 AddMomentTaskBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddMomentTaskResponse: 包含 job_id。

        Notes:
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
        """接口英文名：add_msg_template.

        该接口用于创建企业群发。

        Args:
            **fields (Unpack[AddMsgTemplateBody]): 按 AddMsgTemplateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddMsgTemplateResponse: 包含 fail_list、msg_id。

        Notes:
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
        """接口英文名：add_pending_subsciber.

        该接口用于批量导入家长。

        Args:
            **fields (Unpack[AddPendingSubsciberBody]): 必填参数为 pending_info。按 AddPendingSubsciberBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddPendingSubsciberResponse: 包含 fail_list。

        Notes:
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
        """接口英文名：add_product_album.

        该接口用于创建商品图册。

        Args:
            **fields (Unpack[AddProductAlbumBody]): 必填参数为 description、price、attachments。按 AddProductAlbumBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddProductAlbumResponse: 包含 product_id。

        Notes:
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
        """接口英文名：add_strategy_tag.

        该接口用于为指定规则组创建企业客户标签。

        Args:
            **fields (Unpack[AddStrategyTagBody]): 必填参数为 strategy_id。按 AddStrategyTagBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            AddStrategyTagResponse: 包含 tag_group。

        Notes:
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
        """接口英文名：batch_to_external_userid.

        该接口用于手机号转外部联系人ID。

        Args:
            **fields (Unpack[BatchToExternalUserIdBody]): 必填参数为 mobiles。按 BatchToExternalUserIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            BatchToExternalUserIdResponse: 包含 success_list、fail_list。

        Notes:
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
        """接口英文名：cancel_groupmsg_send.

        该接口用于停止企业群发。

        Args:
            **fields (Unpack[CancelGroupMsgSendBody]): 必填参数为 msg_id。按 CancelGroupMsgSendBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：cancel_moment_task.

        该接口用于停止发表企业朋友圈。

        Args:
            **fields (Unpack[CancelMomentTaskBody]): 必填参数为 moment_id。按 CancelMomentTaskBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：check_follow_user.

        该接口用于检查用户是否配置了客户联系功能使用权限。

        Args:
            **fields (Unpack[CheckFollowUserBody]): 按 CheckFollowUserBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CheckFollowUserResponse: 包含 authorized、unauthorized。

        Notes:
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
        """接口英文名：close_temp_chat.

        该接口用于结束临时会话。

        Args:
            **fields (Unpack[CloseTempChatBody]): 必填参数为 user_id、external_user_id。按 CloseTempChatBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：contact_list.

        该接口用于获取已服务的外部联系人。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[ContactListBody]): 按 ContactListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ContactListResponse: 包含 info_list、next_cursor。

        Notes:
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
        """接口英文名：convert_to_openid.

        该接口用于外部联系人openid转换。

        Args:
            **fields (Unpack[ConvertToOpenIdBody]): 必填参数为 external_user_id。按 ConvertToOpenIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92323
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/convert_to_openid",
            json=self._checked_body(ConvertToOpenIdBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def customer_acquisition_quota(self) -> CustomerAcquisitionQuotaResponse:
        """接口英文名：customer_acquisition_quota.

        该接口用于查询剩余使用量。

        Returns:
            CustomerAcquisitionQuotaResponse: 包含 total、balance、quota_list。

        Notes:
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
        """接口英文名：del_contact_way.

        该接口用于删除企业已配置的「联系我」方式。

        Args:
            **fields (Unpack[DelContactWayBody]): 必填参数为 config_id。按 DelContactWayBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92228
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/del_contact_way",
            json=self._checked_body(DelContactWayBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def del_corp_tag(self, **fields: Unpack[DelCorpTagBody]) -> StatusResponse:
        """接口英文名：del_corp_tag.

        该接口用于删除企业客户或班级标签。

        Args:
            **fields (Unpack[DelCorpTagBody]): 按 DelCorpTagBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：del_follow_rule.

        该接口用于删除规则配置。

        Args:
            **fields (Unpack[DelFollowRuleBody]): 必填参数为 rule_id。按 DelFollowRuleBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：del_intercept_rule.

        该接口用于删除敏感词规则。

        Args:
            **fields (Unpack[DelInterceptRuleBody]): 必填参数为 rule_id。按 DelInterceptRuleBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95097
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/del_intercept_rule",
            json=self._checked_body(DelInterceptRuleBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def del_pending_subsciber(
        self, **fields: Unpack[DelPendingSubsciberBody]
    ) -> StatusResponse:
        """接口英文名：del_pending_subsciber.

        该接口用于批量删除家长。

        Args:
            **fields (Unpack[DelPendingSubsciberBody]): 按微信字段名传入 JSON 请求体，嵌套对象使用字典。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92310
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/del_pending_subsciber",
            json=self._checked_body(DelPendingSubsciberBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def del_strategy_tag(
        self, **fields: Unpack[DelStrategyTagBody]
    ) -> StatusResponse:
        """接口英文名：del_strategy_tag.

        该接口用于删除指定规则组下的企业客户标签。

        Args:
            **fields (Unpack[DelStrategyTagBody]): 按 DelStrategyTagBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：delete_product_album.

        该接口用于删除商品图册。

        Args:
            **fields (Unpack[DeleteProductAlbumBody]): 必填参数为 product_id。按 DeleteProductAlbumBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95096
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/delete_product_album",
            json=self._checked_body(DeleteProductAlbumBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def edit_corp_tag(self, **fields: Unpack[EditCorpTagBody]) -> StatusResponse:
        """接口英文名：edit_corp_tag.

        该接口用于编辑企业客户或班级标签。

        Args:
            **fields (Unpack[EditCorpTagBody]): 必填参数为 id。按 EditCorpTagBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：edit_follow_rule.

        该接口用于编辑规则配置。

        Args:
            **fields (Unpack[EditFollowRuleBody]): 必填参数为 rule_id。按 EditFollowRuleBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：edit_strategy_tag.

        该接口用于编辑指定规则组下的企业客户标签。

        Args:
            **fields (Unpack[EditStrategyTagBody]): 必填参数为 id。按 EditStrategyTagBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：edit_subscriber.

        该接口用于编辑已关注「学校通知」的家长。

        Args:
            **fields (Unpack[EditSubscriberBody]): 必填参数为 external_user_id。按 EditSubscriberBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：from_service_external_userid.

        该接口用于external_userid转换。

        Args:
            **fields (Unpack[FromServiceExternalUserIdBody]): 必填参数为 external_user_id、source_agent_id。按 FromServiceExternalUserIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            FromServiceExternalUserIdResponse: 包含 external_user_id。

        Notes:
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
        """接口英文名：get.

        该接口用于获取客户详情。

        Args:
            external_user_id (str): 要查询的外部联系人 ID。
            cursor (Optional[str]): 翻页游标，首次查询可省略，续页传上次返回的 next_cursor。

        Returns:
            GetResponse: 包含 external_contact、follow_user、next_cursor。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92114
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/externalcontact/get",
            params=ExternalContactParams(
                external_user_id=external_user_id, cursor=cursor
            ).to_payload(),
            result_processor=response_parser(GetResponse),
        )

    async def get_contact_way(
        self, **fields: Unpack[GetContactWayBody]
    ) -> GetContactWayResponse:
        """接口英文名：get_contact_way.

        该接口用于获取企业已配置的「联系我」方式。

        Args:
            **fields (Unpack[GetContactWayBody]): 必填参数为 config_id。按 GetContactWayBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetContactWayResponse: 包含 contact_way。

        Notes:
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
        """接口英文名：get_corp_tag_list.

        该接口用于获取企业客户或班级标签库。

        Args:
            **fields (Unpack[GetCorpTagListBody]): 按 GetCorpTagListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetCorpTagListResponse: 包含 tag_group。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92305
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/get_corp_tag_list",
            json=wire_body(GetCorpTagListBody, fields),
            result_processor=response_parser(GetCorpTagListResponse),
        )

    async def get_follow_user_list(self) -> GetFollowUserListResponse:
        """接口英文名：get_follow_user_list.

        该接口用于获取配置了客户联系功能的成员列表。

        Returns:
            GetFollowUserListResponse: 包含 follow_user。

        Notes:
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
        """接口英文名：get_groupmsg_list_v2.

        该接口用于获取群发记录列表。

        Args:
            **fields (Unpack[GetGroupMsgListV2Body]): 必填参数为 start_time、end_time。按 GetGroupMsgListV2Body 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetGroupMsgListV2Response: 包含 next_cursor、group_msg_list。

        Notes:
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
        """接口英文名：get_groupmsg_send_result.

        该接口用于获取企业群发成员执行结果。

        Args:
            **fields (Unpack[GetGroupMsgSendResultBody]): 必填参数为 msg_id、user_id。按 GetGroupMsgSendResultBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetGroupMsgSendResultResponse: 包含 next_cursor、send_list。

        Notes:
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
        """接口英文名：get_groupmsg_task.

        该接口用于获取群发成员发送任务列表。

        Args:
            **fields (Unpack[GetGroupMsgTaskBody]): 必填参数为 msg_id。按 GetGroupMsgTaskBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetGroupMsgTaskResponse: 包含 next_cursor、task_list。

        Notes:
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
        """接口英文名：get_intercept_rule.

        该接口用于获取敏感词规则详情。

        Args:
            **fields (Unpack[GetInterceptRuleBody]): 必填参数为 rule_id。按 GetInterceptRuleBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetInterceptRuleResponse: 包含 rule。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95097
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/get_intercept_rule",
            json=self._checked_body(GetInterceptRuleBody, fields),
            result_processor=response_parser(GetInterceptRuleResponse),
        )

    async def get_intercept_rule_list(self) -> GetInterceptRuleListResponse:
        """接口英文名：get_intercept_rule_list.

        该接口用于获取敏感词规则列表。

        Returns:
            GetInterceptRuleListResponse: 包含 rule_list。

        Notes:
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
        """接口英文名：get_moment_comments.

        该接口用于获取客户朋友圈的互动数据。

        Args:
            **fields (Unpack[GetMomentCommentsBody]): 必填参数为 moment_id、user_id。按 GetMomentCommentsBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetMomentCommentsResponse: 包含 comment_list、like_list。

        Notes:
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
        """接口英文名：get_moment_customer_list.

        该接口用于获取客户朋友圈发表时选择的可见范围。

        Args:
            **fields (Unpack[GetMomentCustomerListBody]): 必填参数为 moment_id、user_id。按 GetMomentCustomerListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetMomentCustomerListResponse: 包含 next_cursor、customer_list。

        Notes:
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
        """接口英文名：get_moment_list.

        该接口用于获取企业全部的发表列表。

        Args:
            **fields (Unpack[GetMomentListBody]): 必填参数为 start_time、end_time。按 GetMomentListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetMomentListResponse: 包含 next_cursor、moment_list。

        Notes:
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
        """接口英文名：get_moment_send_result.

        该接口用于获取客户朋友圈发表后的可见客户列表。

        Args:
            **fields (Unpack[GetMomentSendResultBody]): 必填参数为 moment_id、user_id。按 GetMomentSendResultBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetMomentSendResultResponse: 包含 next_cursor、customer_list。

        Notes:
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
        """接口英文名：get_moment_task.

        该接口用于获取客户朋友圈企业发表的列表。

        Args:
            **fields (Unpack[GetMomentTaskBody]): 必填参数为 moment_id。按 GetMomentTaskBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetMomentTaskResponse: 包含 next_cursor、task_list。

        Notes:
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
        """接口英文名：get_moment_task_result.

        该接口用于获取任务创建结果。

        Args:
            job_id (str): 提交任务时接口返回的任务 ID。

        Returns:
            GetMomentTaskResultResponse: 包含 status、type、result。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95094
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/externalcontact/get_moment_task_result",
            params=JobIdParams(job_id=job_id).to_payload(),
            result_processor=response_parser(GetMomentTaskResultResponse),
        )

    async def get_new_external_user_id(
        self, **fields: Unpack[GetNewExternalUserIdBody]
    ) -> GetNewExternalUserIdResponse:
        """接口英文名：get_new_external_userid.

        该接口用于转换external_userid。

        Args:
            **fields (Unpack[GetNewExternalUserIdBody]): 必填参数为 external_user_id_list。按 GetNewExternalUserIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetNewExternalUserIdResponse: 包含 external_user_id、new_external_user_id。

        Notes:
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
        """接口英文名：get_pending_subsciber.

        该接口用于获取家长信息。

        Args:
            **fields (Unpack[GetPendingSubsciberBody]): 必填参数为 foreign_key。按 GetPendingSubsciberBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetPendingSubsciberResponse: 包含 pending_info。

        Notes:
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
        """接口英文名：get_product_album.

        该接口用于获取商品图册。

        Args:
            **fields (Unpack[GetProductAlbumBody]): 必填参数为 product_id。按 GetProductAlbumBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetProductAlbumResponse: 包含 product。

        Notes:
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
        """接口英文名：get_product_album_list.

        该接口用于获取商品图册列表。

        Args:
            **fields (Unpack[GetProductAlbumListBody]): 按 GetProductAlbumListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetProductAlbumListResponse: 包含 next_cursor、product_list。

        Notes:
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
        """接口英文名：get_strategy_tag_list.

        该接口用于获取指定规则组下的企业客户标签。

        Args:
            **fields (Unpack[GetStrategyTagListBody]): 按 GetStrategyTagListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetStrategyTagListResponse: 包含 tag_group。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94882
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/get_strategy_tag_list",
            json=wire_body(GetStrategyTagListBody, fields),
            result_processor=response_parser(GetStrategyTagListResponse),
        )

    async def get_subscribe_mode(self) -> GetSubscribeModeResponse:
        """接口英文名：get_subscribe_mode.

        该接口用于获取关注「学校通知」的模式。

        Returns:
            GetSubscribeModeResponse: 包含 subscribe_mode。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92318
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/externalcontact/get_subscribe_mode",
            result_processor=response_parser(GetSubscribeModeResponse),
        )

    async def get_subscribe_qr_code(self) -> GetSubscribeQrCodeResponse:
        """接口英文名：get_subscribe_qr_code.

        该接口用于获取「学校通知」二维码。

        Returns:
            GetSubscribeQrCodeResponse: 包含 qr_code_big、qr_code_middle、qr_code_thumb。

        Notes:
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
        """接口英文名：get_unassigned_list.

        该接口用于获取待分配的离职成员列表。

        Args:
            **fields (Unpack[GetUnassignedListBody]): 按 GetUnassignedListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetUnassignedListResponse: 包含 info、is_last、next_cursor。

        Notes:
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
        """接口英文名：get_user_behavior_data.

        该接口用于获取「联系客户统计」数据。

        Args:
            **fields (Unpack[GetUserBehaviorDataBody]): 必填参数为 start_time、end_time。按 GetUserBehaviorDataBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetUserBehaviorDataResponse: 包含 behavior_data。

        Notes:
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
        """接口英文名：list.

        该接口用于获取客户列表。

        Args:
            user_id (str): 要获取客户列表的企业成员 UserID。

        Returns:
            ListResponse: 包含 external_user_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92113
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/externalcontact/list",
            params=UserIdParams(user_id=user_id).to_payload(),
            result_processor=response_parser(ListResponse),
        )

    async def list_contact_way(
        self, **fields: Unpack[ListContactWayBody]
    ) -> ListContactWayResponse:
        """接口英文名：list_contact_way.

        该接口用于获取企业已配置的「联系我」列表。

        Args:
            **fields (Unpack[ListContactWayBody]): 按 ListContactWayBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListContactWayResponse: 包含 contact_way、next_cursor。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92228
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/list_contact_way",
            json=wire_body(ListContactWayBody, fields),
            result_processor=response_parser(ListContactWayResponse),
        )

    async def list_follow_rule(self) -> ListFollowRuleResponse:
        """接口英文名：list_follow_rule.

        该接口用于获取家长可添加老师的规则配置。

        Returns:
            ListFollowRuleResponse: 包含 follow_rule。

        Notes:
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
        """接口英文名：list_pending_subsciber.

        该接口用于获取家长列表。

        Args:
            **fields (Unpack[ListPendingSubsciberBody]): 必填参数为 offset、limit。按 ListPendingSubsciberBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListPendingSubsciberResponse: 包含 total、pending_info。

        Notes:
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
        """接口英文名：list_subscriber.

        该接口用于获取已关注「学校通知」的家长列表。

        Args:
            **fields (Unpack[ListSubscriberBody]): 按 ListSubscriberBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ListSubscriberResponse: 包含 external_subscriber。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92288
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/list_subscriber",
            json=wire_body(ListSubscriberBody, fields),
            result_processor=response_parser(ListSubscriberResponse),
        )

    async def mark_tag(self, **fields: Unpack[MarkTagBody]) -> StatusResponse:
        """接口英文名：mark_tag.

        该接口用于编辑客户企业标签。

        Args:
            **fields (Unpack[MarkTagBody]): 必填参数为 user_id、external_user_id。按 MarkTagBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：opengid_to_chatid.

        该接口用于客户群opengid转换。

        Args:
            **fields (Unpack[OpenGidToChatIdBody]): 必填参数为 open_gid。按 OpenGidToChatIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/94822
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/opengid_to_chatid",
            json=self._checked_body(OpenGidToChatIdBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def remark(self, **fields: Unpack[RemarkBody]) -> StatusResponse:
        """接口英文名：remark.

        该接口用于修改客户备注信息。

        Args:
            **fields (Unpack[RemarkBody]): 必填参数为 user_id、external_user_id。按 RemarkBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：remind_groupmsg_send.

        该接口用于提醒成员群发。

        Args:
            **fields (Unpack[RemindGroupMsgSendBody]): 必填参数为 msg_id。按 RemindGroupMsgSendBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：remove_subscriber.

        该接口用于移除已关注「学校通知」的家长。

        Args:
            **fields (Unpack[RemoveSubscriberBody]): 必填参数为 external_user_id。按 RemoveSubscriberBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：send_welcome_msg.

        该接口用于发送新客户欢迎语。

        Args:
            **fields (Unpack[SendWelcomeMsgBody]): 必填参数为 welcome_code。按 SendWelcomeMsgBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：set_subscribe_mode.

        该接口用于设置关注「学校通知」的模式。

        Args:
            **fields (Unpack[SetSubscribeModeBody]): 必填参数为 subscribe_mode。按 SetSubscribeModeBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：to_service_external_userid.

        该接口用于代开发应用external_userid转换。

        Args:
            **fields (Unpack[ToServiceExternalUserIdBody]): 必填参数为 external_user_id。按 ToServiceExternalUserIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95195
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/to_service_external_userid",
            json=self._checked_body(ToServiceExternalUserIdBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def transfer(self, **fields: Unpack[TransferBody]) -> StatusResponse:
        """接口英文名：transfer.

        该接口用于离职成员的外部联系人再分配。

        Args:
            **fields (Unpack[TransferBody]): 必填参数为 external_user_id、handover_user_id、takeover_user_id。按 TransferBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：transfer_customer.

        该接口用于分配在职成员的客户。

        Args:
            **fields (Unpack[TransferCustomerBody]): 必填参数为 handover_user_id、takeover_user_id、external_user_id。按 TransferCustomerBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            TransferCustomerResponse: 包含 customer。

        Notes:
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
        """接口英文名：transfer_result.

        该接口用于查询客户接替状态。

        Args:
            **fields (Unpack[TransferResultBody]): 必填参数为 handover_user_id、takeover_user_id。按 TransferResultBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            TransferResultResponse: 包含 customer、next_cursor。

        Notes:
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
        """接口英文名：update_contact_way.

        该接口用于更新企业已配置的「联系我」方式。

        Args:
            **fields (Unpack[UpdateContactWayBody]): 必填参数为 config_id。按 UpdateContactWayBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：update_intercept_rule.

        该接口用于修改敏感词规则。

        Args:
            **fields (Unpack[UpdateInterceptRuleBody]): 必填参数为 rule_id。按 UpdateInterceptRuleBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：update_pending_subsciber.

        该接口用于修改家长信息。

        Args:
            **fields (Unpack[UpdatePendingSubsciberBody]): 必填参数为 student_name、tag_id、mobile、relation。按 UpdatePendingSubsciberBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：update_product_album.

        该接口用于编辑商品图册。

        Args:
            **fields (Unpack[UpdateProductAlbumBody]): 必填参数为 product_id。按 UpdateProductAlbumBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
