"""微信公众号 customer/messctrl 接口。"""

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.official_account.models.customer.messctrl import (
    CloseSessionRequest,
    CreatekfsessionRequest,
    CustomerServiceAccountParams,
    GetKfSessionListResponse,
    GetKfSessionParams,
    GetKfSessionResponse,
    GetWaitcaseResponse,
    StatusResponse,
)

from ...base_api import OfficialAccountAPI


class MessCtrlAPI(OfficialAccountAPI):
    @validate_request
    def closesession(self, kf_account: str, openid: str) -> StatusResponse:
        """接口英文名：closeSession

        该接口用于关闭客服与指定用户的会话。

        :param kf_account: 完整客服账号，格式为：账号前缀@公众号微信号。
        :type kf_account: str
        :param openid: 粉丝的openid。
        :type openid: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_closesession.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_closesession.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/messctrl/api_closesession.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/messctrl/api_closesession.md
        """
        return self._request(
            "POST",
            "/customservice/kfsession/close",
            json=CloseSessionRequest(kf_account=kf_account, openid=openid).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def createkfsession(self, kf_account: str, openid: str) -> StatusResponse:
        """接口英文名：createkfsession

        该接口用于为指定用户和客服账号建立会话。

        :param kf_account: 完整客服账号，格式为：账号前缀@公众号微信号。
        :type kf_account: str
        :param openid: 粉丝的openid。
        :type openid: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_createkfsession.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_createkfsession.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/messctrl/api_createkfsession.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/messctrl/api_createkfsession.md
        """
        return self._request(
            "POST",
            "/customservice/kfsession/create",
            json=CreatekfsessionRequest(
                kf_account=kf_account, openid=openid
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getkfsession(self, openid: str) -> AccountResponse[GetKfSessionResponse]:
        """接口英文名：getkfsession

        该接口用于查询指定用户当前的客服会话状态。

        :param openid: 粉丝的openid。
        :type openid: str
        :returns: GetKfSessionResponse 对象，包含 createtime、kf_account。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetKfSessionResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_getkfsession.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_getkfsession.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/messctrl/api_getkfsession.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/messctrl/api_getkfsession.md
        """
        return self._request(
            "GET",
            "/customservice/kfsession/getsession",
            params=parse_query(GetKfSessionParams, {"openid": openid}),
            result_processor=account_response_parser(GetKfSessionResponse),
        )

    @validate_request
    def getkfsessionlist(
        self, kf_account: str
    ) -> AccountResponse[GetKfSessionListResponse]:
        """接口英文名：getkfsessionlist

        该接口用于列出指定客服账号正在接待的用户。

        :param kf_account: 完整客服账号。
        :type kf_account: str
        :returns: GetKfSessionListResponse 对象中的 sessionlist 表示会话列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetKfSessionListResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_getkfsessionlist.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_getkfsessionlist.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/messctrl/api_getkfsessionlist.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/messctrl/api_getkfsessionlist.md
        """
        return self._request(
            "GET",
            "/customservice/kfsession/getsessionlist",
            params=parse_query(
                CustomerServiceAccountParams, {"kf_account": kf_account}
            ),
            result_processor=account_response_parser(GetKfSessionListResponse),
        )

    @validate_request
    def getwaitcase(self) -> AccountResponse[GetWaitcaseResponse]:
        """接口英文名：getwaitcase

        该接口用于列出正在等待客服接入的用户。

        :returns: GetWaitcaseResponse 对象，包含 count、waitcaselist。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetWaitcaseResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_getwaitcase.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_getwaitcase.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/messctrl/api_getwaitcase.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/messctrl/api_getwaitcase.md
        """
        return self._request(
            "GET",
            "/customservice/kfsession/getwaitcase",
            result_processor=account_response_parser(GetWaitcaseResponse),
        )
