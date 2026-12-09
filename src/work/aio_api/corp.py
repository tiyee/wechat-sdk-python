# Generated from src/work/api/corp.py by tools/generate_aio_api.py.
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
    async def apply_mass_call_ticket(self) -> ApplyMassCallTicketResponse:
        """接口英文名：apply_mass_call_ticket

        该接口用于获取接口高频调用凭据。

        :returns: ApplyMassCallTicketResponse 对象，保留微信返回的业务字段。
        :rtype: ApplyMassCallTicketResponse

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
        """接口英文名：get_join_qrcode

        该接口用于获取加入企业二维码。

        :param size_type: 加入企业二维码的尺寸档位。1、2、3、4 分别对应边长 171、399、741、2052 像素的正方形图片。
        :type size_type: Optional[int]
        :returns: GetJoinQrCodeResponse 对象，保留微信返回的业务字段。
        :rtype: GetJoinQrCodeResponse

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
        """接口英文名：get_openid_migration

        该接口用于代开发应用查询迁移状态。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue

        自建应用暂不支持此接口。

        :returns: GetOpenIdMigrationResponse 对象，保留微信返回的业务字段。
        :rtype: GetOpenIdMigrationResponse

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
        """接口英文名：getapprovaldata

        该接口用于获取审批数据（旧）。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetApprovalDataBody]
        :returns: GetApprovalDataResponse 对象，保留微信返回的业务字段。
        :rtype: GetApprovalDataResponse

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
        """接口英文名：getopenapprovaldata

        该接口用于查询应用审批单的当前状态。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetOpenApprovalDataBody]
        :returns: GetOpenApprovalDataResponse 对象，保留微信返回的业务字段。
        :rtype: GetOpenApprovalDataResponse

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
        """接口英文名：opencorpid_to_corpid

        该接口用于将服务商的加密企业 ID 转换为企业 ID。

        此方法为兼容入口，当前公开文档正文未列出此路由。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[OpenCorpIdToCorpIdBody]

        代开发应用、第三方应用暂不支持此接口。

        :returns: OpenCorpIdToCorpIdResponse 对象，保留微信返回的业务字段。
        :rtype: OpenCorpIdToCorpIdResponse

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
