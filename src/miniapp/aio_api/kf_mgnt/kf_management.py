# Generated from src/miniapp/api/kf_mgnt/kf_management.py by tools/generate_aio_api.py.
"""小程序客服管理接口."""

from typing import Optional

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.kf_mgnt.kf_management import (
    GetBusinessRequest,
    GetBusinessResponse,
    ListBusinessRequest,
    ListBusinessResponse,
    RegisterBusinessRequest,
    RegisterBusinessResponse,
    StatusResponse,
    UpdateBusinessRequest,
)
from .._base import MiniAppAPI


class KfManagementAPI(MiniAppAPI):
    """小程序客服管理接口."""

    @validate_request
    async def get_business(
        self,
        *,
        business_id: Optional[str] = None,
        account_name: Optional[str] = None,
    ) -> GetBusinessResponse:
        """接口英文名：getbusiness.

        该接口用于客服子商户拉取单个商户信息。

        Args:
            business_id (Optional[str]): 创建商户时得到的商户id,与account_name选填一个。
            account_name (Optional[str]): 创建商户时用到的account_name,与business_id选填一个。

        Returns:
            GetBusinessResponse: business_info 表示商户信息。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-management/api_getbusiness.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-management/api_getbusiness.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/business/get",
            json=GetBusinessRequest(
                business_id=business_id, account_name=account_name
            ).to_payload(),
            result_processor=response_parser(GetBusinessResponse),
        )

    @validate_request
    async def list_business(self, offset: int, count: int) -> ListBusinessResponse:
        """接口英文名：listbusiness.

        该接口用于客服子商户拉取多个商户信息。

        Args:
            offset (int): 用于分页拉取，从0开始。
            count (int): 一次拉取的商户个数，最多为200。

        Returns:
            ListBusinessResponse: list 表示商户信息列表。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-management/api_listbusiness.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-management/api_listbusiness.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/business/list",
            json=ListBusinessRequest(offset=offset, count=count).to_payload(),
            result_processor=response_parser(ListBusinessResponse),
        )

    @renamed_keywords(transfer_to_commkf="transfer_to_comm_kf")
    @validate_request
    async def register_business(
        self,
        account_name: str,
        nickname: str,
        icon_media_id: str,
        *,
        transfer_to_comm_kf: Optional[bool] = None,
    ) -> RegisterBusinessResponse:
        """接口英文名：registerbusiness.

        该接口用于客服子商户创建商户。

        Args:
            account_name (str): 创建商户时用到，一个account_name只能创建一次，account_name为6-30字符，必须为英文、数字、或者下划线，区分大小写。
            nickname (str): 商户昵称，会在客户端会话里展示，4-30字符(中文视为2字符)，由中文、英文、数字组成。
            icon_media_id (str): 头像，图片类型，需要用临时素材接口得到，使用新增临时素材，为空则不更新头像。
            transfer_to_comm_kf (Optional[bool]): 是否将消息转发到通用客服。

        Returns:
            RegisterBusinessResponse: business_id 表示商户ID。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-management/api_registerbusiness.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-management/api_registerbusiness.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/business/register",
            json=RegisterBusinessRequest(
                account_name=account_name,
                nickname=nickname,
                icon_media_id=icon_media_id,
                transfer_to_commkf=transfer_to_comm_kf,
            ).to_payload(),
            result_processor=response_parser(RegisterBusinessResponse),
        )

    @validate_request
    async def update_business(
        self,
        business_id: str,
        *,
        nickname: Optional[str] = None,
        icon_media_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：updatebusiness.

        该接口用于客服子商户更新商户信息。

        Args:
            business_id (str): 创建商户时得到的商户id。
            nickname (Optional[str]): 商户昵称，会在客户端会话里展示，4-30字符(中文视为2字符)，由中文、英文、数字组成。
            icon_media_id (Optional[str]): 头像，图片类型，需要用临时素材接口得到，使用新增临时素材，为空则不更新头像。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-management/api_updatebusiness.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-management/api_updatebusiness.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/business/update",
            json=UpdateBusinessRequest(
                business_id=business_id, nickname=nickname, icon_media_id=icon_media_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
