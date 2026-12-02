# Generated from src/work/api/service/external_contact.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.service.external_contact import (
    FinishExternalUserIdMigrationBody,
    UnionIdToExternalUserId3rdBody,
    UnionIdToExternalUserId3rdResponse,
)


class ExternalContactAPI(WorkAPI):
    async def finish_external_user_id_migration(
        self, **fields: Unpack[FinishExternalUserIdMigrationBody]
    ) -> StatusResponse:
        """接口英文名：finish_external_userid_migration

        该接口用于设置迁移完成。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[FinishExternalUserIdMigrationBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/96516
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/externalcontact/finish_external_userid_migration",
            json=self._checked_body(FinishExternalUserIdMigrationBody, fields),
            credential="provider",
            result_processor=response_parser(StatusResponse),
        )

    async def union_id_to_external_user_id_3rd(
        self, **fields: Unpack[UnionIdToExternalUserId3rdBody]
    ) -> UnionIdToExternalUserId3rdResponse:
        """接口英文名：unionid_to_external_userid_3rd

        该接口用于unionid查询external_userid。

        此方法为兼容入口，当前公开文档正文未列出此路由。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UnionIdToExternalUserId3rdBody]
        :returns: UnionIdToExternalUserId3rdResponse 对象，保留微信返回的业务字段。
        :rtype: UnionIdToExternalUserId3rdResponse

        https://developer.work.weixin.qq.com/document/path/96516
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/externalcontact/unionid_to_external_userid_3rd",
            json=wire_body(UnionIdToExternalUserId3rdBody, fields),
            credential="suite",
            result_processor=response_parser(UnionIdToExternalUserId3rdResponse),
        )

    finish_external_userid_migration = finish_external_user_id_migration
    unionid_to_external_userid_3rd = union_id_to_external_user_id_3rd


ExternalcontactAPI = ExternalContactAPI
