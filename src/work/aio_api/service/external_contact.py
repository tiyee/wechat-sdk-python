# Generated from src/work/api/service/external_contact.py by tools/generate_aio_api.py.
"""企业微信服务商客户联系接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ..._field_names import wire_body
from ...models.service.external_contact import (
    FinishExternalUserIdMigrationBody,
    UnionIdToExternalUserId3rdBody,
    UnionIdToExternalUserId3rdResponse,
)
from .. import WorkAPI


class ExternalContactAPI(WorkAPI):
    """企业微信服务商客户联系接口."""

    async def finish_external_user_id_migration(
        self, **fields: Unpack[FinishExternalUserIdMigrationBody]
    ) -> StatusResponse:
        """接口英文名：finish_external_userid_migration.

        该接口用于设置迁移完成。

        Args:
            **fields (Unpack[FinishExternalUserIdMigrationBody]): 必填参数为 corp_id。按 FinishExternalUserIdMigrationBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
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
        """接口英文名：unionid_to_external_userid_3rd.

        该接口用于unionid查询external_userid。

        此方法为兼容入口，当前公开文档正文未列出此路由。

        Args:
            **fields (Unpack[UnionIdToExternalUserId3rdBody]): 按 UnionIdToExternalUserId3rdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            UnionIdToExternalUserId3rdResponse: 包含 corp_id、external_user_id。

        Notes:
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
