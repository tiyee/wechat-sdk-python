# Generated from src/work/api/corp.py by tools/generate_aio_api.py.
"""企业微信企业管理接口."""

from typing import Optional

from typing_extensions import Unpack

from ...core.models import JSONValue, validate_json_object
from ...core.responses import response_parser
from .._field_names import wire_body
from ..models.corp import (
    ApplyMassCallTicketResponse,
    GetApprovalDataBody,
    GetApprovalDataResponse,
    GetJoinQrCodeResponse,
    GetOpenApprovalDataBody,
    GetOpenApprovalDataResponse,
    GetOpenIdMigrationResponse,
    OpenCorpIdToCorpIdBody,
    OpenCorpIdToCorpIdResponse,
)
from ..models.query import SizeTypeParams
from . import WorkAPI


class CorpAPI(WorkAPI):
    """企业微信企业管理接口."""

    async def apply_mass_call_ticket(self) -> ApplyMassCallTicketResponse:
        """接口英文名：apply_mass_call_ticket.

        该接口用于获取接口高频调用凭据。

        Returns:
            ApplyMassCallTicketResponse: 包含 mass_call_ticket。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96168
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/corp/apply_mass_call_ticket",
            allow_retry=False,
            result_processor=response_parser(ApplyMassCallTicketResponse),
        )

    async def get_join_qr_code(
        self, *, size_type: Optional[int] = None
    ) -> GetJoinQrCodeResponse:
        """接口英文名：get_join_qrcode.

        该接口用于获取加入企业二维码。

        Args:
            size_type (Optional[int]): 加入企业二维码的尺寸档位。1、2、3、4 分别对应边长 171、399、741、2052 像素的正方形图片。

        Returns:
            GetJoinQrCodeResponse: 包含 join_qr_code。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91714
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/corp/get_join_qrcode",
            params=SizeTypeParams(size_type=size_type).to_payload(),
            result_processor=response_parser(GetJoinQrCodeResponse),
        )

    async def get_open_id_migration(
        self, **fields: JSONValue
    ) -> GetOpenIdMigrationResponse:
        """接口英文名：get_openid_migration.

        该接口用于代开发应用查询迁移状态。

        Args:
            **fields (JSONValue): 按微信字段名传入 JSON 请求体，嵌套对象使用字典。

        Returns:
            GetOpenIdMigrationResponse: 包含 migration_info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/96518
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corp/get_openid_migration",
            json=validate_json_object(fields),
            unsupported=("self-built",),
            result_processor=response_parser(GetOpenIdMigrationResponse),
        )

    async def get_approval_data(
        self, **fields: Unpack[GetApprovalDataBody]
    ) -> GetApprovalDataResponse:
        """接口英文名：getapprovaldata.

        该接口用于获取审批数据（旧）。

        Args:
            **fields (Unpack[GetApprovalDataBody]): 必填参数为 start_time、end_time。按 GetApprovalDataBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetApprovalDataResponse: 包含 count、total、next_sp_num、data。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91530
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corp/getapprovaldata",
            json=self._checked_body(GetApprovalDataBody, fields),
            result_processor=response_parser(GetApprovalDataResponse),
        )

    async def get_open_approval_data(
        self, **fields: Unpack[GetOpenApprovalDataBody]
    ) -> GetOpenApprovalDataResponse:
        """接口英文名：getopenapprovaldata.

        该接口用于查询应用审批单的当前状态。

        Args:
            **fields (Unpack[GetOpenApprovalDataBody]): 必填参数为 third_no。按 GetOpenApprovalDataBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetOpenApprovalDataResponse: 包含 data。

        Notes:
            https://developer.work.weixin.qq.com/document/path/90269
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corp/getopenapprovaldata",
            json=self._checked_body(GetOpenApprovalDataBody, fields),
            result_processor=response_parser(GetOpenApprovalDataResponse),
        )

    async def open_corp_id_to_corp_id(
        self, **fields: Unpack[OpenCorpIdToCorpIdBody]
    ) -> OpenCorpIdToCorpIdResponse:
        """接口英文名：opencorpid_to_corpid.

        该接口用于将服务商的加密企业 ID 转换为企业 ID。

        此方法为兼容入口，当前公开文档正文未列出此路由。

        Args:
            **fields (Unpack[OpenCorpIdToCorpIdBody]): 按 OpenCorpIdToCorpIdBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            OpenCorpIdToCorpIdResponse: 包含 corp_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95884
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/corp/opencorpid_to_corpid",
            json=wire_body(OpenCorpIdToCorpIdBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(OpenCorpIdToCorpIdResponse),
        )

    get_join_qrcode = get_join_qr_code
    get_openid_migration = get_open_id_migration
    getapprovaldata = get_approval_data
    getopenapprovaldata = get_open_approval_data
    opencorpid_to_corpid = open_corp_id_to_corp_id
