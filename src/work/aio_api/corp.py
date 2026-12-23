# Generated from src/work/api/corp.py by tools/generate_aio_api.py.
"""企业微信企业管理接口."""

from typing import Literal, Optional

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

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。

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
        self, *, size_type: Optional[Literal[1, 2, 3, 4]] = None
    ) -> GetJoinQrCodeResponse:
        """接口英文名：get_join_qrcode.

        该接口用于获取加入企业二维码。

        Args:
            size_type (Optional[Literal[1, 2, 3, 4]]): 加入企业二维码的尺寸档位。1、2、3、4 分别对应边长 171、399、741、2052 像素的正方形图片。

        Returns:
            GetJoinQrCodeResponse: 包含 join_qr_code。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetApprovalDataBody]): GetApprovalDataBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                start_time: 必填。获取审批记录的开始时间。Unix时间戳，协议字段 starttime。
                end_time: 必填。获取审批记录的结束时间。Unix时间戳，协议字段 endtime。
                next_sp_num: 第一个拉取的审批单号，不填从该时间段的第一个审批单拉取，协议字段 next_spnum。

        Returns:
            GetApprovalDataResponse: 包含 count、total、next_sp_num、data。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[GetOpenApprovalDataBody]): GetOpenApprovalDataBody 定义的关键字参数。
                third_no: 必填。审批单号，由开发者自行定义，不可重复，协议字段 thirdNo。

        Returns:
            GetOpenApprovalDataResponse: 包含 data。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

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
            **fields (Unpack[OpenCorpIdToCorpIdBody]): OpenCorpIdToCorpIdBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                open_corp_id: 企业的开放标识。协议字段为 open_corpid。
                source_agent_id: 来源应用 ID。协议字段为 source_agentid。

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
