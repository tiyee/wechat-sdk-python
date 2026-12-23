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
            **fields (Unpack[ApplyToUpgradeChatIdBody]): 必填参数为 upgrade_time。按 ApplyToUpgradeChatIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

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
            **fields (Unpack[ChatIdBody]): 必填参数为 chat_id_list。按 ChatIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ChatIdResponse: 包含 items、invalid_chat_id_list。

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
            **fields (Unpack[ConvertTmpExternalUserIdBody]): 必填参数为 business_type、user_type、tmp_external_user_id_list。按 ConvertTmpExternalUserIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ConvertTmpExternalUserIdResponse: 包含 results、invalid_tmp_external_user_id_list。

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
            **fields (Unpack[ExternalTagIdBody]): 必填参数为 external_tag_id_list。按 ExternalTagIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ExternalTagIdResponse: 包含 external_tag_id、open_external_tag_id。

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
            **fields (Unpack[OpenKfIdBody]): 必填参数为 open_kf_id_list。按 OpenKfIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            OpenKfIdResponse: 包含 open_kf_id、new_open_kf_id。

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
            **fields (Unpack[UnionIdToExternalUserIdBody]): 必填参数为 union_id、open_id。按 UnionIdToExternalUserIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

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
