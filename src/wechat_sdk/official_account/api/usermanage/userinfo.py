"""微信公众号 usermanage/userinfo 接口。"""

from typing import Optional

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.official_account.models.usermanage.userinfo import (
    BatchBlacklistRequest,
    BatchUnblacklistRequest,
    BatchUserinfoRequest,
    BatchUserInfoResponse,
    GetBlacklistRequest,
    GetBlacklistResponse,
    GetFansParams,
    GetFansResponse,
    StatusResponse,
    UpdateRemarkRequest,
    UserInfoParams,
    UserInfoResponse,
)

from ....core.request import JSON
from ...base_api import OfficialAccountAPI


class UserInfoAPI(OfficialAccountAPI):
    @validate_request
    def batchblacklist(self, openid_list: list[str]) -> StatusResponse:
        """接口英文名：batchBlacklist

        该接口用于按 OpenID 批量将用户加入账号黑名单。

        :param openid_list: 需要拉黑的openid列表。
        :type openid_list: list[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_batchblacklist.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_batchblacklist.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/userinfo/api_batchblacklist.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/userinfo/api_batchblacklist.md
        """
        return self._request(
            "POST",
            "/cgi-bin/tags/members/batchblacklist",
            json=BatchBlacklistRequest(openid_list=openid_list).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def batchunblacklist(self, openid_list: list[str]) -> StatusResponse:
        """接口英文名：batchUnblacklist

        该接口用于按 OpenID 批量将用户移出账号黑名单。

        :param openid_list: 需要取消拉黑的openid列表。
        :type openid_list: list[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_batchunblacklist.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_batchunblacklist.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/userinfo/api_batchunblacklist.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/userinfo/api_batchunblacklist.md
        """
        return self._request(
            "POST",
            "/cgi-bin/tags/members/batchunblacklist",
            json=BatchUnblacklistRequest(openid_list=openid_list).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def batchuserinfo(
        self, user_list: list[JSON]
    ) -> AccountResponse[BatchUserInfoResponse]:
        """接口英文名：batchUserinfo

        该接口用于根据一组 OpenID 批量查询用户基本信息。

        :param user_list: 用户列表。
            每个元素使用以下字段。

            - openid（str，用户的标识，对当前公众号唯一；必须是已关注的用户的 openid）
            - lang（str，国家地区语言版本，zh_CN 简体，zh_TW 繁体，en 英语，默认为zh-CN）

        :type user_list: list[JSON]
        :returns: BatchUserInfoResponse 对象中的 user_info_list 表示用户列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[BatchUserInfoResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_batchuserinfo.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_batchuserinfo.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/userinfo/api_batchuserinfo.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/userinfo/api_batchuserinfo.md
        """
        return self._request(
            "POST",
            "/cgi-bin/user/info/batchget",
            json=BatchUserinfoRequest(user_list=user_list).to_payload(),
            result_processor=account_response_parser(BatchUserInfoResponse),
        )

    @validate_request
    def getblacklist(
        self, *, begin_openid: Optional[str] = None
    ) -> AccountResponse[GetBlacklistResponse]:
        """接口英文名：getBlacklist

        该接口用于分页获取账号黑名单中的用户 OpenID。

        :param begin_openid: 起始OpenID，为空时从开头拉取。
        :type begin_openid: Optional[str]
        :returns: GetBlacklistResponse 对象，包含 total、count、data、next_openid。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetBlacklistResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_getblacklist.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_getblacklist.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/userinfo/api_getblacklist.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/userinfo/api_getblacklist.md
        """
        return self._request(
            "POST",
            "/cgi-bin/tags/members/getblacklist",
            json=GetBlacklistRequest(begin_openid=begin_openid).to_payload(),
            result_processor=account_response_parser(GetBlacklistResponse),
        )

    @validate_request
    def getfans(
        self, *, next_openid: Optional[str] = None
    ) -> AccountResponse[GetFansResponse]:
        """接口英文名：getFans

        该接口用于分页获取关注当前账号的用户 OpenID。

        :param next_openid: 上一批列表的最后一个OPENID，不填默认从头开始拉取。
        :type next_openid: Optional[str]
        :returns: GetFansResponse 对象，包含 total、count、data、next_openid。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetFansResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_getfans.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_getfans.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/userinfo/api_getfans.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/userinfo/api_getfans.md
        """
        return self._request(
            "GET",
            "/cgi-bin/user/get",
            params=parse_query(GetFansParams, {"next_openid": next_openid}),
            result_processor=account_response_parser(GetFansResponse),
        )

    @validate_request
    def updateremark(self, openid: str, remark: str) -> StatusResponse:
        """接口英文名：updateRemark

        该接口用于为指定关注者设置备注名。

        :param openid: 用户标识。
        :type openid: str
        :param remark: 新的备注名，长度必须小于30字节。
        :type remark: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        权限表列出已认证公众号及服务号，正文仅列出已认证服务号。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_updateremark.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_updateremark.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/userinfo/api_updateremark.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/userinfo/api_updateremark.md
        """
        return self._request(
            "POST",
            "/cgi-bin/user/info/updateremark",
            json=UpdateRemarkRequest(openid=openid, remark=remark).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def userinfo(
        self,
        openid: str,
        *,
        lang: Optional[str] = None,
    ) -> AccountResponse[UserInfoResponse]:
        """接口英文名：userInfo

        该接口用于根据 OpenID 查询用户的关注状态和基本信息。

        :param openid: 普通用户的标识，对当前公众号唯一。
        :type openid: str
        :param lang: 返回国家地区语言版本。
        :type lang: Optional[str]
        :returns: UserInfoResponse 对象，包含 subscribe、openid、language、subscribe_time 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[UserInfoResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_userinfo.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_userinfo.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/userinfo/api_userinfo.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/userinfo/api_userinfo.md
        """
        return self._request(
            "GET",
            "/cgi-bin/user/info",
            params=parse_query(UserInfoParams, {"openid": openid, "lang": lang}),
            result_processor=account_response_parser(UserInfoResponse),
        )
