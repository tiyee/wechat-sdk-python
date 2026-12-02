# Generated from src/miniapp/api/labor_use.py by tools/generate_aio_api.py.
from typing import Any, List

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.labor_use import (
    SendEmployeeRelationMsgRequest,
    StatusResponse,
    UnbindUserB2CAuthInfoRequest,
)


class LaborUseAPI(MiniAppAPI):
    @renamed_keywords(touser="to_user")
    @validate_request
    async def send_employee_relation_msg(
        self, template_id: str, page: str, to_user: str, data: str
    ) -> StatusResponse:
        """接口英文名：SendEmployeeRelationMsg

        该接口用于推送用工消息。

        :param template_id: 消息模版id。
        :type template_id: str
        :param page: 跳转路径。
        :type page: str
        :param to_user: 被推送用户openid。
        :type to_user: str
        :param data: 消息内容。
        :type data: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/laboruse/api_sendemployeerelationmsg.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/laboruse/api_sendemployeerelationmsg.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/message/wxopen/employeerelationmsg/send",
            json=SendEmployeeRelationMsgRequest(
                template_id=template_id, page=page, to_user=to_user, data=data
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(openid_list="open_id_list")
    @validate_request
    async def unbind_user_b2c_auth_info(
        self, open_id_list: List[Any]
    ) -> StatusResponse:
        """接口英文名：UnbindUserB2CAuthInfo

        该接口用于解绑用工关系。

        :param open_id_list: 被解绑用户的openid列表。
        :type open_id_list: List[Any]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/laboruse/api_unbinduserb2cauthinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/laboruse/api_unbinduserb2cauthinfo.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/unbinduserb2cauthinfo",
            json=UnbindUserB2CAuthInfoRequest(openid_list=open_id_list).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
