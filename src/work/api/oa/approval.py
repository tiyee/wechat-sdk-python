from typing_extensions import Unpack

from wechat_sdk.core.models import JSONValue, StatusResponse
from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.oa.approval import (
    CopytemplateResponse,
    CreateTemplateBody,
    CreateTemplateResponse,
    UpdateTemplateBody,
)


class ApprovalAPI(WorkAPI):
    def copy_template(self, **fields: JSONValue) -> CopytemplateResponse:
        """接口英文名：copytemplate

        该接口用于复制/更新模板到企业。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: JSONValue
        自建应用、代开发应用暂不支持此接口。

        :returns: CopytemplateResponse 对象，保留微信返回的业务字段。
        :rtype: CopytemplateResponse

        https://developer.work.weixin.qq.com/document/path/92630
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/approval/copytemplate",
            json=fields,
            unsupported=("self-built", "customized"),
            result_processor=response_parser(CopytemplateResponse),
        )

    def create_template(
        self, **fields: Unpack[CreateTemplateBody]
    ) -> CreateTemplateResponse:
        """接口英文名：create_template

        该接口用于创建审批模板。

        第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[CreateTemplateBody]
        :returns: CreateTemplateResponse 对象，保留微信返回的业务字段。
        :rtype: CreateTemplateResponse

        https://developer.work.weixin.qq.com/document/path/97437
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/approval/create_template",
            json=self._checked_body(CreateTemplateBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(CreateTemplateResponse),
        )

    def update_template(self, **fields: Unpack[UpdateTemplateBody]) -> StatusResponse:
        """接口英文名：update_template

        该接口用于更新审批模板。

        第三方应用暂不支持此接口。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[UpdateTemplateBody]
        :returns: StatusResponse 对象，保留微信返回的业务字段。
        :rtype: StatusResponse

        https://developer.work.weixin.qq.com/document/path/97438
        """
        return self._request(
            "POST",
            "/cgi-bin/oa/approval/update_template",
            json=self._checked_body(UpdateTemplateBody, fields),
            unsupported=("third-party",),
            result_processor=response_parser(StatusResponse),
        )

    copytemplate = copy_template
