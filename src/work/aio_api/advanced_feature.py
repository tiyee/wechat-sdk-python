# Generated from src/work/api/advanced_feature.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.models import StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.advanced_feature import (
    GetApplyIdListBody,
    GetApplyIdListResponse,
    GetApprovalInfoBody,
    GetApprovalInfoResponse,
    SetApprovalDetailBody,
)


class AdvancedFeatureAPI(WorkAPI):
    async def get_apply_id_list(
        self, **fields: Unpack[GetApplyIdListBody]
    ) -> GetApplyIdListResponse:
        """接口英文名：get_apply_id_list

        该接口用于批量获取申请单ID。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetApplyIdListBody]
        :returns: GetApplyIdListResponse 对象，保留微信返回的业务字段。
        :rtype: GetApplyIdListResponse

        https://developer.work.weixin.qq.com/document/path/99883
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/advanced_feature/get_apply_id_list",
            json=self._checked_body(GetApplyIdListBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetApplyIdListResponse),
        )

    async def get_approval_info(
        self, **fields: Unpack[GetApprovalInfoBody]
    ) -> GetApprovalInfoResponse:
        """接口英文名：get_approval_info

        该接口用于获取申请单详细信息。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetApprovalInfoBody]
        :returns: GetApprovalInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetApprovalInfoResponse

        https://developer.work.weixin.qq.com/document/path/99885
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/advanced_feature/get_approval_info",
            json=self._checked_body(GetApprovalInfoBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetApprovalInfoResponse),
        )

    async def set_approval_detail(
        self, **fields: Unpack[SetApprovalDetailBody]
    ) -> StatusResponse:
        """接口英文名：set_approval_detail

        该接口用于设置审批单审批信息。

        代开发应用、第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[SetApprovalDetailBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/99880
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/advanced_feature/set_approval_detail",
            json=self._checked_body(SetApprovalDetailBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )
