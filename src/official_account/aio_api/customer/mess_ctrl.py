# Generated from src/official_account/api/customer/mess_ctrl.py by tools/generate_aio_api.py.
"""微信公众号 customer/mess_ctrl 接口。"""

from wechat_sdk.core.request import parse_query, renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.official_account.aio_api._base import OfficialAccountAPI
from wechat_sdk.official_account.models.customer.mess_ctrl import (
    CloseSessionRequest,
    CreateKfSessionRequest,
    CustomerServiceAccountParams,
    GetKfSessionListResponse,
    GetKfSessionParams,
    GetKfSessionResponse,
    GetWaitCaseResponse,
    StatusResponse,
)


class MessCtrlAPI(OfficialAccountAPI):
    @renamed_keywords(openid="open_id")
    @validate_request
    async def close_session(self, kf_account: str, open_id: str) -> StatusResponse:
        """接口英文名：closeSession

        该接口用于关闭客服与指定用户的会话。

        :param kf_account: 完整客服账号，格式为：账号前缀@公众号微信号。
        :type kf_account: str
        :param open_id: 粉丝的openid。
        :type open_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_closesession.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_closesession.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/messctrl/api_closesession.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/messctrl/api_closesession.md
        """
        return await self._arequest(
            "POST",
            "/customservice/kfsession/close",
            json=CloseSessionRequest(
                kf_account=kf_account, openid=open_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def create_kf_session(self, kf_account: str, open_id: str) -> StatusResponse:
        """接口英文名：createkfsession

        该接口用于为指定用户和客服账号建立会话。

        :param kf_account: 完整客服账号，格式为：账号前缀@公众号微信号。
        :type kf_account: str
        :param open_id: 粉丝的openid。
        :type open_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_createkfsession.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_createkfsession.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/messctrl/api_createkfsession.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/messctrl/api_createkfsession.md
        """
        return await self._arequest(
            "POST",
            "/customservice/kfsession/create",
            json=CreateKfSessionRequest(
                kf_account=kf_account, openid=open_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def get_kf_session(self, open_id: str) -> GetKfSessionResponse:
        """接口英文名：getkfsession

        该接口用于查询指定用户当前的客服会话状态。

        :param open_id: 粉丝的openid。
        :type open_id: str
        :returns: GetKfSessionResponse 对象，包含 create_time、kf_account。
        :rtype: GetKfSessionResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_getkfsession.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_getkfsession.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/messctrl/api_getkfsession.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/messctrl/api_getkfsession.md
        """
        return await self._arequest(
            "GET",
            "/customservice/kfsession/getsession",
            params=parse_query(GetKfSessionParams, {"openid": open_id}),
            result_processor=response_parser(GetKfSessionResponse),
        )

    @validate_request
    async def get_kf_session_list(self, kf_account: str) -> GetKfSessionListResponse:
        """接口英文名：getkfsessionlist

        该接口用于列出指定客服账号正在接待的用户。

        :param kf_account: 完整客服账号。
        :type kf_account: str
        :returns: GetKfSessionListResponse 对象中的 session_list 表示会话列表。
        :rtype: GetKfSessionListResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_getkfsessionlist.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_getkfsessionlist.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/messctrl/api_getkfsessionlist.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/messctrl/api_getkfsessionlist.md
        """
        return await self._arequest(
            "GET",
            "/customservice/kfsession/getsessionlist",
            params=parse_query(
                CustomerServiceAccountParams, {"kf_account": kf_account}
            ),
            result_processor=response_parser(GetKfSessionListResponse),
        )

    @validate_request
    async def get_wait_case(self) -> GetWaitCaseResponse:
        """接口英文名：getwaitcase

        该接口用于列出正在等待客服接入的用户。

        :returns: GetWaitCaseResponse 对象，包含 count、wait_case_list。
        :rtype: GetWaitCaseResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_getwaitcase.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_getwaitcase.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/messctrl/api_getwaitcase.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/messctrl/api_getwaitcase.md
        """
        return await self._arequest(
            "GET",
            "/customservice/kfsession/getwaitcase",
            result_processor=response_parser(GetWaitCaseResponse),
        )
