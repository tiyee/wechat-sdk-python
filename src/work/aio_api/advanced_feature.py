# Generated from src/work/api/advanced_feature.py by tools/generate_aio_api.py.
"""企业微信高级功能接口."""

from typing_extensions import Unpack

from ...core.models import StatusResponse
from ...core.responses import response_parser
from ..models.advanced_feature import (
    GetApplyIdListBody,
    GetApplyIdListResponse,
    GetApprovalInfoBody,
    GetApprovalInfoResponse,
    SetApprovalDetailBody,
)
from . import WorkAPI


class AdvancedFeatureAPI(WorkAPI):
    """企业微信高级功能接口."""

    async def get_apply_id_list(
        self, **fields: Unpack[GetApplyIdListBody]
    ) -> GetApplyIdListResponse:
        """接口英文名：get_apply_id_list.

        该接口用于批量获取申请单ID。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[GetApplyIdListBody]): 必填参数为 business_type。按 GetApplyIdListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetApplyIdListResponse: 包含 next_cursor、apply_id_list、has_more。

        Notes:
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
        """接口英文名：get_approval_info.

        该接口用于获取申请单详细信息。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[GetApprovalInfoBody]): 必填参数为 apply_id。按 GetApprovalInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetApprovalInfoResponse: 包含 approval_info。

        Notes:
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
        """接口英文名：set_approval_detail.

        该接口用于设置审批单审批信息。

        代开发应用、第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[SetApprovalDetailBody]): 必填参数为 approval_id、approval_status、apply_id、approval_url。按 SetApprovalDetailBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99880
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/advanced_feature/set_approval_detail",
            json=self._checked_body(SetApprovalDetailBody, fields),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StatusResponse),
        )
