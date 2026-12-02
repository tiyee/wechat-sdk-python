# Generated from src/official_account/api/customer/servicer_manage.py by tools/generate_aio_api.py.
"""微信公众号 customer/servicer_manage 接口。"""

from typing import Optional

from wechat_sdk.core.request import parse_query, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.official_account.aio_api._base import OfficialAccountAPI
from wechat_sdk.official_account.models.customer.servicer_manage import (
    AddKfAccountRequest,
    CustomerServiceAccountParams,
    CustomerServiceListParams,
    DelKfAccountRequest,
    GetKfListResponse,
    GetOnlineKfListResponse,
    InviteKfWorkerRequest,
    StatusResponse,
    UpdateKfAccountRequest,
)

from ....core.request import File


class ServicerManageAPI(OfficialAccountAPI):
    @validate_request
    async def add_kf_account(
        self,
        kf_account: str,
        nickname: str,
        *,
        business_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：addkfaccount

        该接口用于为当前账号添加客服账号。

        :param kf_account: 完整客服账号，格式为：账号前缀@公众号微信号，账号前缀最多10个字符，必须是英文、数字字符或者下划线，后缀为公众号微信号，长度不超过30个字符。
        :type kf_account: str
        :param nickname: 客服昵称，最长16个字。
        :type nickname: str
        :param business_id: 客服子商户的business_id，对于普通账号客服不需要填business_id。
        :type business_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_addkfaccount.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_addkfaccount.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/servicermanage/api_addkfaccount.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/servicermanage/api_addkfaccount.md
        """
        return await self._arequest(
            "POST",
            "/customservice/kfaccount/add",
            json=AddKfAccountRequest(
                kf_account=kf_account, nickname=nickname, business_id=business_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def del_kf_account(
        self,
        kf_account: str,
        *,
        business_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：delkfaccount

        该接口用于删除指定的客服账号。

        :param kf_account: 完整客服帐号，格式为：帐号前缀@公众号微信号。
        :type kf_account: str
        :param business_id: 客服子商户的business_id，对于普通账号客服不需要填business_id。
        :type business_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_delkfaccount.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_delkfaccount.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/servicermanage/api_delkfaccount.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/servicermanage/api_delkfaccount.md
        """
        return await self._arequest(
            "POST",
            "/customservice/kfaccount/del",
            json=DelKfAccountRequest(
                kf_account=kf_account, business_id=business_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_kf_list(
        self, *, business_id: Optional[str] = None
    ) -> GetKfListResponse:
        """接口英文名：getkflist

        该接口用于列出当前账号下的所有客服账号。

        :param business_id: 客服子商户的business_id，对于普通账号（小程序、公众号、服务号）客服不需要填business_id。
        :type business_id: Optional[str]
        :returns: GetKfListResponse 对象中的 kf_list 表示客服列表。
        :rtype: GetKfListResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_getkflist.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_getkflist.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/servicermanage/api_getkflist.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/servicermanage/api_getkflist.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/customservice/getkflist",
            params=parse_query(CustomerServiceListParams, {"business_id": business_id}),
            result_processor=response_parser(GetKfListResponse),
        )

    @validate_request
    async def get_online_kf_list(
        self, *, business_id: Optional[str] = None
    ) -> GetOnlineKfListResponse:
        """接口英文名：getonlinekflist

        该接口用于查询当前在线的客服及其接待情况。

        :param business_id: 客服子商户的business_id，对于普通小程序客服不需要填business_id。
        :type business_id: Optional[str]
        :returns: GetOnlineKfListResponse 对象中的 kf_online_list 表示在线客服列表。
        :rtype: GetOnlineKfListResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_getonlinekflist.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_getonlinekflist.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/servicermanage/api_getonlinekflist.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/servicermanage/api_getonlinekflist.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/customservice/getonlinekflist",
            params=parse_query(CustomerServiceListParams, {"business_id": business_id}),
            result_processor=response_parser(GetOnlineKfListResponse),
        )

    @validate_request
    async def invite_kf_worker(self, kf_account: str, invite_wx: str) -> StatusResponse:
        """接口英文名：invitekfworker

        该接口用于邀请指定微信用户绑定客服账号。

        :param kf_account: 完整客服帐号，格式为：帐号前缀@公众号微信号。
        :type kf_account: str
        :param invite_wx: 接收绑定邀请的客服微信号。
        :type invite_wx: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_invitekfworker.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_invitekfworker.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/servicermanage/api_invitekfworker.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/servicermanage/api_invitekfworker.md
        """
        return await self._arequest(
            "POST",
            "/customservice/kfaccount/inviteworker",
            json=InviteKfWorkerRequest(
                kf_account=kf_account, invite_wx=invite_wx
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def update_kf_account(self, kf_account: str, nickname: str) -> StatusResponse:
        """接口英文名：updatekfaccount

        该接口用于修改指定客服账号的昵称。

        :param kf_account: 完整客服账号，格式为：账号前缀@公众号微信号，账号前缀最多10个字符，必须是英文、数字字符或者下划线，后缀为公众号微信号，长度不超过30个字符。
        :type kf_account: str
        :param nickname: 客服昵称，最长16个字。
        :type nickname: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_updatekfaccount.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_updatekfaccount.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/servicermanage/api_updatekfaccount.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/servicermanage/api_updatekfaccount.md
        """
        return await self._arequest(
            "POST",
            "/customservice/kfaccount/update",
            json=UpdateKfAccountRequest(
                kf_account=kf_account, nickname=nickname
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def upload_kf_head_img(self, kf_account: str, media: File) -> StatusResponse:
        """接口英文名：uploadkfheadimg

        该接口用于上传图片并设置为指定客服账号的头像。

        :param kf_account: 完整客服账号，格式为：账号前缀@公众号微信号。
        :type kf_account: str
        :param media: form-data 中媒体文件标识，有filename、filelength、content-type 等信息，文件大小为5M 以内。
        :type media: File
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_uploadkfheadimg.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_uploadkfheadimg.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/customer/servicermanage/api_uploadkfheadimg.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/customer/servicermanage/api_uploadkfheadimg.md
        """
        return await self._upload(
            "/customservice/kfaccount/uploadheadimg",
            "media",
            media,
            params=parse_query(
                CustomerServiceAccountParams, {"kf_account": kf_account}
            ),
            result_processor=response_parser(StatusResponse),
        )
