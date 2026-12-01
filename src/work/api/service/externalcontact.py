from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.service.externalcontact import (
    FinishExternalUseridMigrationBody,
    UnionidToExternalUserid3rdBody,
    UnionidToExternalUserid3rdResponse,
)


class ExternalcontactAPI(WorkAPI):
    def finish_external_user_id_migration(
        self, **fields: Unpack[FinishExternalUseridMigrationBody]
    ) -> StatusResponse:
        """接口英文名：finish_external_userid_migration

        该接口用于设置迁移完成。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FinishExternalUseridMigrationBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/96516
        """
        return self._request(
            "POST",
            "/cgi-bin/service/externalcontact/finish_external_userid_migration",
            json=self._checked_body(FinishExternalUseridMigrationBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    def union_id_to_external_user_id_3rd(
        self, **fields: Unpack[UnionidToExternalUserid3rdBody]
    ) -> UnionidToExternalUserid3rdResponse:
        """接口英文名：unionid_to_external_userid_3rd

        该接口用于unionid查询external_userid。

        此方法为兼容入口，当前公开文档正文未列出此路由。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UnionidToExternalUserid3rdBody]
        :returns: UnionidToExternalUserid3rdResponse 对象，保留微信返回的业务字段。
        :rtype: UnionidToExternalUserid3rdResponse

        https://developer.work.weixin.qq.com/document/path/96516
        """
        return self._request(
            "POST",
            "/cgi-bin/service/externalcontact/unionid_to_external_userid_3rd",
            json=wire_body(UnionidToExternalUserid3rdBody, fields),
            credential="suite",
            result_processor=response_parser(UnionidToExternalUserid3rdResponse),
        )

    finish_external_userid_migration = finish_external_user_id_migration
    unionid_to_external_userid_3rd = union_id_to_external_user_id_3rd
