from typing import Any, List

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.laboruse import (
    SendEmployeeRelationMsgRequest,
    StatusResponse,
    UnbindUserB2CAuthInfoRequest,
)


class LaborUseAPI(MiniAppAPI):
    @validate_request
    def send_employee_relation_msg(
        self, template_id: str, page: str, touser: str, data: str
    ) -> StatusResponse:
        """接口英文名：SendEmployeeRelationMsg

        该接口用于推送用工消息。

        :param template_id: 消息模版id。
        :type template_id: str
        :param page: 跳转路径。
        :type page: str
        :param touser: 被推送用户openid。
        :type touser: str
        :param data: 消息内容。
        :type data: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/laboruse/api_sendemployeerelationmsg.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/laboruse/api_sendemployeerelationmsg.md
        """
        return self._request(
            "POST",
            "/cgi-bin/message/wxopen/employeerelationmsg/send",
            json=SendEmployeeRelationMsgRequest(
                template_id=template_id, page=page, touser=touser, data=data
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def unbind_user_b2c_auth_info(self, openid_list: List[Any]) -> StatusResponse:
        """接口英文名：UnbindUserB2CAuthInfo

        该接口用于解绑用工关系。

        :param openid_list: 被解绑用户的openid列表。
        :type openid_list: List[Any]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：小程序。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/laboruse/api_unbinduserb2cauthinfo.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/laboruse/api_unbinduserb2cauthinfo.md
        """
        return self._request(
            "POST",
            "/wxa/business/unbinduserb2cauthinfo",
            json=UnbindUserB2CAuthInfoRequest(openid_list=openid_list).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
