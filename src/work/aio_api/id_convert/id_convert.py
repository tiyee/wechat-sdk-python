# Generated from src/work/api/id_convert/id_convert.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.aio_api.id_convert.batch import BatchAPI
from wechat_sdk.work.models.id_convert.id_convert import (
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


class IdConvertAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.batch = BatchAPI(client)

    async def apply_to_upgrade_chat_id(
        self, **fields: Unpack[ApplyToUpgradeChatIdBody]
    ) -> StatusResponse:
        """接口英文名：apply_to_upgrade_chatid

        该接口用于申请群ID的升级。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ApplyToUpgradeChatIdBody]
        自建应用、第三方应用暂不支持此接口。

        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：chatid

        该接口用于批量转换升级后的客户群 ID。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ChatIdBody]
        自建应用、第三方应用暂不支持此接口。

        :returns: ChatIdResponse 对象，保留微信返回的业务字段。
        :rtype: ChatIdResponse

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
        """接口英文名：convert_tmp_external_userid

        该接口用于tmp_external_userid的转换。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ConvertTmpExternalUserIdBody]
        :returns: ConvertTmpExternalUserIdResponse 对象，保留微信返回的业务字段。
        :rtype: ConvertTmpExternalUserIdResponse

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
        """接口英文名：external_tagid

        该接口用于客户标签ID的转换。

        仅第三方应用或代开发应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ExternalTagIdBody]
        :returns: ExternalTagIdResponse 对象，保留微信返回的业务字段。
        :rtype: ExternalTagIdResponse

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
        """接口英文名：open_kfid

        该接口用于微信客服ID的转换。

        仅第三方应用或代开发应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[OpenKfIdBody]
        :returns: OpenKfIdResponse 对象，保留微信返回的业务字段。
        :rtype: OpenKfIdResponse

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
        """接口英文名：unionid_to_external_userid

        该接口用于unionid转换为第三方external_userid。

        仅第三方应用或代开发应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UnionIdToExternalUserIdBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
        """接口英文名：upgrade_chatid_for_new_corp

        该接口用于为代开发模板新授权的企业升级群 ID。

        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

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
