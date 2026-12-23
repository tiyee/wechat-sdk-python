# Generated from src/work/api/id_convert/id_convert.py by tools/generate_aio_api.py.
"""企业微信身份标识转换接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ...models.id_convert.id_convert import (
    ApplyToUpgradeChatIdBody,
    ChatIdBody,
    ChatIdResponse,
    ConvertTmpExternalUserIdBody,
    ConvertTmpExternalUserIdResponse,
    ExternalTagIdBody,
    ExternalTagIdResponse,
    OpenKfIdBody,
    OpenKfIdResponse,
    UnionIdToExternalUserIdBody,
)
from .. import WorkAPI


class IdConvertAPI(WorkAPI):
    """企业微信身份标识转换接口."""

    async def apply_to_upgrade_chat_id(
        self, **fields: Unpack[ApplyToUpgradeChatIdBody]
    ) -> StatusResponse:
        """接口英文名：apply_to_upgrade_chatid.

        该接口用于申请群ID的升级。

        Args:
            **fields (Unpack[ApplyToUpgradeChatIdBody]): ApplyToUpgradeChatIdBody 定义的关键字参数。
                upgrade_time: 必填。完成升级的时间戳。不得设置早于当前时间或7天之后的时间。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99601
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/idconvert/apply_to_upgrade_chatid",
            json=self._checked_body(ApplyToUpgradeChatIdBody, fields),
            unsupported=("self-built", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    async def chat_id(self, **fields: Unpack[ChatIdBody]) -> ChatIdResponse:
        """接口英文名：chatid.

        该接口用于批量转换升级后的客户群 ID。

        Args:
            **fields (Unpack[ChatIdBody]): ChatIdBody 定义的关键字参数。
                chat_id_list: 必填。需要转换的群ID列表，最多输入100个。

        Returns:
            ChatIdResponse: 包含 items、invalid_chat_id_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99601
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/idconvert/chatid",
            json=self._checked_body(ChatIdBody, fields),
            unsupported=("self-built", "third-party"),
            result_processor=response_parser(ChatIdResponse),
        )

    async def convert_tmp_external_user_id(
        self, **fields: Unpack[ConvertTmpExternalUserIdBody]
    ) -> ConvertTmpExternalUserIdResponse:
        """接口英文名：convert_tmp_external_userid.

        该接口用于tmp_external_userid的转换。

        Args:
            **fields (Unpack[ConvertTmpExternalUserIdBody]): ConvertTmpExternalUserIdBody 定义的关键字参数。
                business_type: 必填。业务类型。1-会议 2-收集表 3-智能表。
                user_type: 必填。转换的目标用户类型。1-客户 2-企业互联 3-上下游 4-互联企业（圈子）。
                tmp_external_user_id_list: 必填。外部用户临时id，最多不超过100个，
                    协议字段 tmp_external_userid_list。

        Returns:
            ConvertTmpExternalUserIdResponse: 包含 results、invalid_tmp_external_user_id_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98729
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/idconvert/convert_tmp_external_userid",
            json=self._checked_body(ConvertTmpExternalUserIdBody, fields),
            result_processor=response_parser(ConvertTmpExternalUserIdResponse),
        )

    async def external_tag_id(
        self, **fields: Unpack[ExternalTagIdBody]
    ) -> ExternalTagIdResponse:
        """接口英文名：external_tagid.

        该接口用于客户标签ID的转换。

        仅第三方应用或代开发应用可调用。

        Args:
            **fields (Unpack[ExternalTagIdBody]): ExternalTagIdBody 定义的关键字参数。
                external_tag_id_list: 必填。企业主体下的客户标签ID或标签组ID列表，最多不超过1000个，
                    协议字段 external_tagid_list。

        Returns:
            ExternalTagIdResponse: 包含 external_tag_id、open_external_tag_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96169
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/idconvert/external_tagid",
            json=self._checked_body(ExternalTagIdBody, fields),
            unsupported=("self-built",),
            result_processor=response_parser(ExternalTagIdResponse),
        )

    async def open_kf_id(self, **fields: Unpack[OpenKfIdBody]) -> OpenKfIdResponse:
        """接口英文名：open_kfid.

        该接口用于微信客服ID的转换。

        仅第三方应用或代开发应用可调用。

        Args:
            **fields (Unpack[OpenKfIdBody]): OpenKfIdBody 定义的关键字参数。
                open_kf_id_list: 必填。微信客服ID列表，最多不超过1000个，协议字段 open_kfid_list。

        Returns:
            OpenKfIdResponse: 包含 open_kf_id、new_open_kf_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97064
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/idconvert/open_kfid",
            json=self._checked_body(OpenKfIdBody, fields),
            unsupported=("self-built",),
            result_processor=response_parser(OpenKfIdResponse),
        )

    async def union_id_to_external_user_id(
        self, **fields: Unpack[UnionIdToExternalUserIdBody]
    ) -> StatusResponse:
        """接口英文名：unionid_to_external_userid.

        该接口用于unionid转换为第三方external_userid。

        仅第三方应用或代开发应用可调用。

        Args:
            **fields (Unpack[UnionIdToExternalUserIdBody]): UnionIdToExternalUserIdBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                union_id: 必填。微信客户的unionid，协议字段 unionid。
                open_id: 必填。微信客户的openid，协议字段 openid。
                subject_type: 小程序或公众号的主体类型：0表示主体名称是企业的 (默认)，1表示主体名称是服务商的。
                mass_call_ticket: 批量调用的临时票据。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95900
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/idconvert/unionid_to_external_userid",
            json=self._checked_body(UnionIdToExternalUserIdBody, fields),
            unsupported=("self-built",),
            result_processor=response_parser(StatusResponse),
        )

    async def upgrade_chat_id_for_new_corp(self) -> StatusResponse:
        """接口英文名：upgrade_chatid_for_new_corp.

        该接口用于为代开发模板新授权的企业升级群 ID。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99601
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/idconvert/upgrade_chatid_for_new_corp",
            credential="suite",
            allow_retry=False,
            result_processor=response_parser(StatusResponse),
        )

    apply_to_upgrade_chatid = apply_to_upgrade_chat_id
    chatid = chat_id
    convert_tmp_external_userid = convert_tmp_external_user_id
    external_tagid = external_tag_id
    open_kfid = open_kf_id
    unionid_to_external_userid = union_id_to_external_user_id
    upgrade_chatid_for_new_corp = upgrade_chat_id_for_new_corp


IdconvertAPI = IdConvertAPI
