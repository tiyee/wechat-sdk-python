# Generated from src/work/api/oa/approval.py by tools/generate_aio_api.py.
"""企业微信办公审批接口."""

from typing_extensions import Unpack

from ....core.models import StatusResponse
from ....core.responses import response_parser
from ...models.oa.approval import (
    CopyTemplateBody,
    CopyTemplateResponse,
    CreateTemplateBody,
    CreateTemplateResponse,
    UpdateTemplateBody,
)
from .. import WorkAPI


class ApprovalAPI(WorkAPI):
    """企业微信办公审批接口."""

    async def copy_template(
        self, **fields: Unpack[CopyTemplateBody]
    ) -> CopyTemplateResponse:
        """接口英文名：copytemplate.

        该接口用于复制/更新模板到企业。

        Args:
            **fields (Unpack[CopyTemplateBody]): 按微信字段名传入 JSON 请求体，嵌套对象使用字典。

        Returns:
            CopyTemplateResponse: 包含 template_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/92630
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/approval/copytemplate",
            json=self._checked_body(CopyTemplateBody, fields),
            unsupported=("self-built", "customized"),
            result_processor=response_parser(CopyTemplateResponse),
        )

    async def create_template(
        self, **fields: Unpack[CreateTemplateBody]
    ) -> CreateTemplateResponse:
        """接口英文名：create_template.

        该接口用于创建审批模板。

        第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[CreateTemplateBody]): 必填参数为 template_name、template_content。按 CreateTemplateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            CreateTemplateResponse: 包含 template_id。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97437
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/approval/create_template",
            json=self._checked_body(CreateTemplateBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(CreateTemplateResponse),
        )

    async def update_template(
        self, **fields: Unpack[UpdateTemplateBody]
    ) -> StatusResponse:
        """接口英文名：update_template.

        该接口用于更新审批模板。

        第三方应用暂不支持此接口。

        Args:
            **fields (Unpack[UpdateTemplateBody]): 必填参数为 template_id、template_name、template_content。按 UpdateTemplateBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97438
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/oa/approval/update_template",
            json=self._checked_body(UpdateTemplateBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )

    copytemplate = copy_template
