from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.kf_mgnt.kf_management import (
    GetBusinessRequest,
    GetBusinessResponse,
    ListBusinessRequest,
    ListBusinessResponse,
    RegisterBusinessRequest,
    RegisterBusinessResponse,
    StatusResponse,
    UpdatebusinessRequest,
)


class KfManagementAPI(MiniAppAPI):
    @validate_request
    def getbusiness(
        self,
        *,
        business_id: Optional[str] = None,
        account_name: Optional[str] = None,
    ) -> AccountResponse[GetBusinessResponse]:
        """接口英文名：getbusiness

        该接口用于客服子商户拉取单个商户信息。

        :param business_id: 创建商户时得到的商户id,与account_name选填一个。
        :type business_id: Optional[str]
        :param account_name: 创建商户时用到的account_name,与business_id选填一个。
        :type account_name: Optional[str]
        :returns: GetBusinessResponse 对象中的 business_info 表示商户信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetBusinessResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-management/api_getbusiness.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-management/api_getbusiness.md
        """
        return self._request(
            "POST",
            "/cgi-bin/business/get",
            json=GetBusinessRequest(
                business_id=business_id, account_name=account_name
            ).to_payload(),
            result_processor=account_response_parser(GetBusinessResponse),
        )

    @validate_request
    def listbusiness(
        self, offset: int, count: int
    ) -> AccountResponse[ListBusinessResponse]:
        """接口英文名：listbusiness

        该接口用于客服子商户拉取多个商户信息。

        :param offset: 用于分页拉取，从0开始。
        :type offset: int
        :param count: 一次拉取的商户个数，最多为200。
        :type count: int
        :returns: ListBusinessResponse 对象中的 list 表示商户信息列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ListBusinessResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-management/api_listbusiness.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-management/api_listbusiness.md
        """
        return self._request(
            "POST",
            "/cgi-bin/business/list",
            json=ListBusinessRequest(offset=offset, count=count).to_payload(),
            result_processor=account_response_parser(ListBusinessResponse),
        )

    @validate_request
    def registerbusiness(
        self,
        account_name: str,
        nickname: str,
        icon_media_id: str,
        *,
        transfer_to_commkf: Optional[bool] = None,
    ) -> AccountResponse[RegisterBusinessResponse]:
        """接口英文名：registerbusiness

        该接口用于客服子商户创建商户。

        :param account_name: 创建商户时用到，一个account_name只能创建一次，account_name为6-30字符，必须为英文、数字、或者下划线，区分大小写。
        :type account_name: str
        :param nickname: 商户昵称，会在客户端会话里展示，4-30字符(中文视为2字符)，由中文、英文、数字组成。
        :type nickname: str
        :param icon_media_id: 头像，图片类型，需要用临时素材接口得到，使用新增临时素材，为空则不更新头像。
        :type icon_media_id: str
        :param transfer_to_commkf: 是否将消息转发到通用客服。
        :type transfer_to_commkf: Optional[bool]
        :returns: RegisterBusinessResponse 对象中的 business_id 表示商户ID。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[RegisterBusinessResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-management/api_registerbusiness.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-management/api_registerbusiness.md
        """
        return self._request(
            "POST",
            "/cgi-bin/business/register",
            json=RegisterBusinessRequest(
                account_name=account_name,
                nickname=nickname,
                icon_media_id=icon_media_id,
                transfer_to_commkf=transfer_to_commkf,
            ).to_payload(),
            result_processor=account_response_parser(RegisterBusinessResponse),
        )

    @validate_request
    def updatebusiness(
        self,
        business_id: str,
        *,
        nickname: Optional[str] = None,
        icon_media_id: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：updatebusiness

        该接口用于客服子商户更新商户信息。

        :param business_id: 创建商户时得到的商户id。
        :type business_id: str
        :param nickname: 商户昵称，会在客户端会话里展示，4-30字符(中文视为2字符)，由中文、英文、数字组成。
        :type nickname: Optional[str]
        :param icon_media_id: 头像，图片类型，需要用临时素材接口得到，使用新增临时素材，为空则不更新头像。
        :type icon_media_id: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-management/api_updatebusiness.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/kf-mgnt/kf-management/api_updatebusiness.md
        """
        return self._request(
            "POST",
            "/cgi-bin/business/update",
            json=UpdatebusinessRequest(
                business_id=business_id, nickname=nickname, icon_media_id=icon_media_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
