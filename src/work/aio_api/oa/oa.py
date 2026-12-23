# Generated from src/work/api/oa/oa.py by tools/generate_aio_api.py.
"""企业微信办公接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ...models.oa.oa import (
    ApplyEventBody,
    ApplyEventResponse,
    GetApprovalDetailBody,
    GetApprovalDetailResponse,
    GetApprovalInfoBody,
    GetApprovalInfoResponse,
    GetTemplateDetailBody,
    GetTemplateDetailResponse,
)
from .. import WorkAPI


class OaAPI(WorkAPI):
    """企业微信办公接口."""

    async def apply_event(self, **fields: Unpack[ApplyEventBody]) -> ApplyEventResponse:
        """接口英文名：applyevent.

        该接口用于提交审批申请。

        Args:
            **fields (Unpack[ApplyEventBody]): 必填参数为 creator_user_id、template_id、apply_data、summary_list。按 ApplyEventBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            ApplyEventResponse: 包含 sp_no。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91853
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/applyevent",
            json=self._checked_body(
                ApplyEventBody,
                fields,
                required=("process",)
                if fields.get("use_template_approver", 0) == 0
                else (),
            ),
            result_processor=response_parser(ApplyEventResponse),
        )

    async def get_approval_detail(
        self, **fields: Unpack[GetApprovalDetailBody]
    ) -> GetApprovalDetailResponse:
        """接口英文名：getapprovaldetail.

        该接口用于获取审批申请详情。

        Args:
            **fields (Unpack[GetApprovalDetailBody]): 必填参数为 sp_no。按 GetApprovalDetailBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetApprovalDetailResponse: 包含 info。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91983
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/getapprovaldetail",
            json=self._checked_body(GetApprovalDetailBody, fields),
            result_processor=response_parser(GetApprovalDetailResponse),
        )

    async def get_approval_info(
        self, **fields: Unpack[GetApprovalInfoBody]
    ) -> GetApprovalInfoResponse:
        """接口英文名：getapprovalinfo.

        该接口用于批量获取审批单号。

        Args:
            **fields (Unpack[GetApprovalInfoBody]): 必填参数为 start_time、end_time。按 GetApprovalInfoBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetApprovalInfoResponse: 包含 sp_no_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91816
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/getapprovalinfo",
            json=self._checked_body(GetApprovalInfoBody, fields),
            result_processor=response_parser(GetApprovalInfoResponse),
        )

    async def get_template_detail(
        self, **fields: Unpack[GetTemplateDetailBody]
    ) -> GetTemplateDetailResponse:
        """接口英文名：gettemplatedetail.

        该接口用于获取审批模板详情。

        Args:
            **fields (Unpack[GetTemplateDetailBody]): 必填参数为 template_id。按 GetTemplateDetailBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetTemplateDetailResponse: 包含 template_names、template_content。

        Notes:
            https://developer.work.weixin.qq.com/document/path/91982
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/gettemplatedetail",
            json=self._checked_body(GetTemplateDetailBody, fields),
            result_processor=response_parser(GetTemplateDetailResponse),
        )

    applyevent = apply_event
    getapprovaldetail = get_approval_detail
    getapprovalinfo = get_approval_info
    gettemplatedetail = get_template_detail
