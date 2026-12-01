from typing import Optional

from typing_extensions import Unpack

from wechat_sdk.core.models import JSONValue
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work._field_names import wire_body
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.corp import (
    ApplyMassCallTicketResponse,
    GetapprovaldataBody,
    GetapprovaldataResponse,
    GetJoinQrcodeResponse,
    GetopenapprovaldataBody,
    GetopenapprovaldataResponse,
    GetOpenidMigrationResponse,
    OpencorpidToCorpidBody,
    OpencorpidToCorpidResponse,
)


class CorpAPI(WorkAPI):
    def apply_mass_call_ticket(self) -> ApplyMassCallTicketResponse:
        """接口英文名：apply_mass_call_ticket

        该接口用于获取接口高频调用凭据。

        :returns: ApplyMassCallTicketResponse 对象，保留微信返回的业务字段。
        :rtype: ApplyMassCallTicketResponse

        https://developer.work.weixin.qq.com/document/path/96168
        """
        return self._request(
            "GET",
            "/cgi-bin/corp/apply_mass_call_ticket",
            allow_retry=False,
            result_processor=response_parser(ApplyMassCallTicketResponse),
        )

    def get_join_qr_code(
        self, *, size_type: Optional[int] = None
    ) -> GetJoinQrcodeResponse:
        """接口英文名：get_join_qrcode

        该接口用于获取加入企业二维码。

        :type size_type: Optional[int]
        :returns: GetJoinQrcodeResponse 对象，保留微信返回的业务字段。
        :rtype: GetJoinQrcodeResponse

        https://developer.work.weixin.qq.com/document/path/91714
        """
        return self._request(
            "GET",
            "/cgi-bin/corp/get_join_qrcode",
            params={"size_type": size_type},
            result_processor=response_parser(GetJoinQrcodeResponse),
        )

    def get_open_id_migration(self, **fields: JSONValue) -> GetOpenidMigrationResponse:
        """接口英文名：get_openid_migration

        该接口用于代开发应用查询迁移状态。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        自建应用暂不支持此接口。

        :returns: GetOpenidMigrationResponse 对象，保留微信返回的业务字段。
        :rtype: GetOpenidMigrationResponse

        https://developer.work.weixin.qq.com/document/path/96518
        """
        return self._request(
            "POST",
            "/cgi-bin/corp/get_openid_migration",
            json=fields,
            unsupported=("self-built",),
            result_processor=response_parser(GetOpenidMigrationResponse),
        )

    def get_approval_data(
        self, **fields: Unpack[GetapprovaldataBody]
    ) -> GetapprovaldataResponse:
        """接口英文名：getapprovaldata

        该接口用于获取审批数据（旧）。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetapprovaldataBody]
        :returns: GetapprovaldataResponse 对象，保留微信返回的业务字段。
        :rtype: GetapprovaldataResponse

        https://developer.work.weixin.qq.com/document/path/91530
        """
        return self._request(
            "POST",
            "/cgi-bin/corp/getapprovaldata",
            json=self._checked_body(GetapprovaldataBody, fields),
            result_processor=response_parser(GetapprovaldataResponse),
        )

    def get_open_approval_data(
        self, **fields: Unpack[GetopenapprovaldataBody]
    ) -> GetopenapprovaldataResponse:
        """接口英文名：getopenapprovaldata

        该接口用于查询应用审批单的当前状态。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetopenapprovaldataBody]
        :returns: GetopenapprovaldataResponse 对象，保留微信返回的业务字段。
        :rtype: GetopenapprovaldataResponse

        https://developer.work.weixin.qq.com/document/path/90269
        """
        return self._request(
            "POST",
            "/cgi-bin/corp/getopenapprovaldata",
            json=self._checked_body(GetopenapprovaldataBody, fields),
            result_processor=response_parser(GetopenapprovaldataResponse),
        )

    def open_corp_id_to_corp_id(
        self, **fields: Unpack[OpencorpidToCorpidBody]
    ) -> OpencorpidToCorpidResponse:
        """接口英文名：opencorpid_to_corpid

        该接口用于将服务商的加密企业 ID 转换为企业 ID。

        此方法为兼容入口，当前公开文档正文未列出此路由。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[OpencorpidToCorpidBody]
        代开发应用、第三方应用暂不支持此接口。

        :returns: OpencorpidToCorpidResponse 对象，保留微信返回的业务字段。
        :rtype: OpencorpidToCorpidResponse

        https://developer.work.weixin.qq.com/document/path/95884
        """
        return self._request(
            "POST",
            "/cgi-bin/corp/opencorpid_to_corpid",
            json=wire_body(OpencorpidToCorpidBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(OpencorpidToCorpidResponse),
        )

    get_join_qrcode = get_join_qr_code
    get_openid_migration = get_open_id_migration
    getapprovaldata = get_approval_data
    getopenapprovaldata = get_open_approval_data
    opencorpid_to_corpid = open_corp_id_to_corp_id
