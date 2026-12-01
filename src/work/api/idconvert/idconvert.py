from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.api.idconvert.batch import BatchAPI
from wechat_sdk.work.models.idconvert.idconvert import (
    ApplyToUpgradeChatidBody,
    ChatidBody,
    ChatidResponse,
    ConvertTmpExternalUseridBody,
    ConvertTmpExternalUseridResponse,
    ExternalTagidBody,
    ExternalTagidResponse,
    OpenKfidBody,
    OpenKfidResponse,
    UnionidToExternalUseridBody,
)


class IdconvertAPI(WorkAPI):
    def __init__(self, client):
        super().__init__(client)
        self.batch = BatchAPI(client)

    def apply_to_upgrade_chat_id(
        self, **fields: Unpack[ApplyToUpgradeChatidBody]
    ) -> StatusResponse:
        """接口英文名：apply_to_upgrade_chatid

        该接口用于申请群ID的升级。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ApplyToUpgradeChatidBody]
        自建应用、第三方应用暂不支持此接口。

        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/99601
        """
        return self._request(
            "POST",
            "/cgi-bin/idconvert/apply_to_upgrade_chatid",
            json=self._checked_body(ApplyToUpgradeChatidBody, fields),
            unsupported=("self-built", "third-party"),
            result_processor=response_parser(StatusResponse),
        )

    def chat_id(self, **fields: Unpack[ChatidBody]) -> ChatidResponse:
        """接口英文名：chatid

        该接口用于批量转换升级后的客户群 ID。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ChatidBody]
        自建应用、第三方应用暂不支持此接口。

        :returns: ChatidResponse 对象，保留微信返回的业务字段。
        :rtype: ChatidResponse

        https://developer.work.weixin.qq.com/document/path/99601
        """
        return self._request(
            "POST",
            "/cgi-bin/idconvert/chatid",
            json=self._checked_body(ChatidBody, fields),
            unsupported=("self-built", "third-party"),
            result_processor=response_parser(ChatidResponse),
        )

    def convert_tmp_external_user_id(
        self, **fields: Unpack[ConvertTmpExternalUseridBody]
    ) -> ConvertTmpExternalUseridResponse:
        """接口英文名：convert_tmp_external_userid

        该接口用于tmp_external_userid的转换。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ConvertTmpExternalUseridBody]
        :returns: ConvertTmpExternalUseridResponse 对象，保留微信返回的业务字段。
        :rtype: ConvertTmpExternalUseridResponse

        https://developer.work.weixin.qq.com/document/path/98729
        """
        return self._request(
            "POST",
            "/cgi-bin/idconvert/convert_tmp_external_userid",
            json=self._checked_body(ConvertTmpExternalUseridBody, fields),
            result_processor=response_parser(ConvertTmpExternalUseridResponse),
        )

    def external_tag_id(
        self, **fields: Unpack[ExternalTagidBody]
    ) -> ExternalTagidResponse:
        """接口英文名：external_tagid

        该接口用于客户标签ID的转换。

        仅第三方应用或代开发应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[ExternalTagidBody]
        :returns: ExternalTagidResponse 对象，保留微信返回的业务字段。
        :rtype: ExternalTagidResponse

        https://developer.work.weixin.qq.com/document/path/96169
        """
        return self._request(
            "POST",
            "/cgi-bin/idconvert/external_tagid",
            json=self._checked_body(ExternalTagidBody, fields),
            unsupported=("self-built",),
            result_processor=response_parser(ExternalTagidResponse),
        )

    def open_kf_id(self, **fields: Unpack[OpenKfidBody]) -> OpenKfidResponse:
        """接口英文名：open_kfid

        该接口用于微信客服ID的转换。

        仅第三方应用或代开发应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[OpenKfidBody]
        :returns: OpenKfidResponse 对象，保留微信返回的业务字段。
        :rtype: OpenKfidResponse

        https://developer.work.weixin.qq.com/document/path/97064
        """
        return self._request(
            "POST",
            "/cgi-bin/idconvert/open_kfid",
            json=self._checked_body(OpenKfidBody, fields),
            unsupported=("self-built",),
            result_processor=response_parser(OpenKfidResponse),
        )

    def union_id_to_external_user_id(
        self, **fields: Unpack[UnionidToExternalUseridBody]
    ) -> StatusResponse:
        """接口英文名：unionid_to_external_userid

        该接口用于unionid转换为第三方external_userid。

        仅第三方应用或代开发应用可调用。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UnionidToExternalUseridBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/95900
        """
        return self._request(
            "POST",
            "/cgi-bin/idconvert/unionid_to_external_userid",
            json=self._checked_body(UnionidToExternalUseridBody, fields),
            unsupported=("self-built",),
            result_processor=response_parser(StatusResponse),
        )

    def upgrade_chat_id_for_new_corp(self) -> StatusResponse:
        """接口英文名：upgrade_chatid_for_new_corp

        该接口用于为代开发模板新授权的企业升级群 ID。

        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/99601
        """
        return self._request(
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
