# Generated from src/official_account/api/customer/mess_ctrl.py by tools/generate_aio_api.py.
"""公众号客服消息管理接口."""

from ....core.request import (
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ...models.customer.mess_ctrl import (
    CloseSessionRequest,
    CreateKfSessionRequest,
    CustomerServiceAccountParams,
    GetKfSessionListResponse,
    GetKfSessionParams,
    GetKfSessionResponse,
    GetWaitCaseResponse,
    StatusResponse,
)
from .._base import OfficialAccountAPI


class MessCtrlAPI(OfficialAccountAPI):
    """公众号客服消息管理接口."""

    @renamed_keywords(openid="open_id")
    @validate_request
    async def close_session(self, kf_account: str, open_id: str) -> StatusResponse:
        """接口英文名：closeSession.

        该接口用于关闭客服与指定用户的会话。

        Args:
            kf_account (str): 完整客服账号，格式为：账号前缀@公众号微信号。
            open_id (str): 粉丝的openid。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：createkfsession.

        该接口用于为指定用户和客服账号建立会话。

        Args:
            kf_account (str): 完整客服账号，格式为：账号前缀@公众号微信号。
            open_id (str): 粉丝的openid。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
        """接口英文名：getkfsession.

        该接口用于查询指定用户当前的客服会话状态。

        Args:
            open_id (str): 粉丝的openid。

        Returns:
            GetKfSessionResponse: 包含 create_time、kf_account。

        Notes:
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
        """接口英文名：getkfsessionlist.

        该接口用于列出指定客服账号正在接待的用户。

        Args:
            kf_account (str): 完整客服账号。

        Returns:
            GetKfSessionListResponse: session_list 表示会话列表。

        Notes:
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
        """接口英文名：getwaitcase.

        该接口用于列出正在等待客服接入的用户。

        Returns:
            GetWaitCaseResponse: 包含 count、wait_case_list。

        Notes:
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
