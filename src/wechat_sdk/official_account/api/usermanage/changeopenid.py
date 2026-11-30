"""微信公众号 usermanage/changeopenid 接口。"""

from typing import Union

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)
from wechat_sdk.official_account.models.usermanage.changeopenid import (
    ChangeOpenIDRequest,
    ChangeOpenIDResponse,
)

from ...base_api import OfficialAccountAPI


class ChangeOpenIDAPI(OfficialAccountAPI):
    @validate_request
    def changeopenid(
        self, from_appid: str, openid_list: Union[list[str], str]
    ) -> AccountResponse[ChangeOpenIDResponse]:
        """接口英文名：changeopenid

        该接口用于在账号迁移后将原账号下的 OpenID 转换为新账号对应的 OpenID。

        :param from_appid: 原账号的原始id，不是appid。
        :type from_appid: str
        :param openid_list: 第1步中拉取的原账号用户列表，这些必须是旧账号目前关注的才行，否则会出错。
        :type openid_list: Union[list[str], str]
        :returns: ChangeOpenIDResponse 对象中的 result_list 表示openid结果列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ChangeOpenIDResponse]

        适用于迁移审核完成后 15 天内的公众号和服务号，每次最多转换 100 个 OpenID。
        openid_list 支持参数表的数组或示例中已编码的 JSON 数组字符串。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/changeopenid/api_changeopenid.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/changeopenid/api_changeopenid.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/changeopenid/api_changeopenid.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/changeopenid/api_changeopenid.md
        """
        return self._request(
            "POST",
            "/cgi-bin/changeopenid",
            json=ChangeOpenIDRequest(
                from_appid=from_appid, openid_list=openid_list
            ).to_payload(),
            result_processor=account_response_parser(ChangeOpenIDResponse),
        )
