# Generated from src/official_account/api/user_manage/change_open_id.py by tools/generate_aio_api.py.
"""微信公众号 user_manage/change_open_id 接口。"""

from typing import Union

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.official_account.aio_api._base import OfficialAccountAPI
from wechat_sdk.official_account.models.user_manage.change_open_id import (
    ChangeOpenIDRequest,
    ChangeOpenIDResponse,
)


class ChangeOpenIDAPI(OfficialAccountAPI):
    @renamed_keywords(from_appid="from_app_id", openid_list="open_id_list")
    @validate_request
    async def change_open_id(
        self, from_app_id: str, open_id_list: Union[list[str], str]
    ) -> ChangeOpenIDResponse:
        """接口英文名：changeopenid

        该接口用于在账号迁移后将原账号下的 OpenID 转换为新账号对应的 OpenID。

        :param from_app_id: 原账号的原始id，不是appid。
        :type from_app_id: str
        :param open_id_list: 第1步中拉取的原账号用户列表，这些必须是旧账号目前关注的才行，否则会出错。
        :type open_id_list: Union[list[str], str]
        :returns: ChangeOpenIDResponse 对象中的 result_list 表示openid结果列表。
        :rtype: ChangeOpenIDResponse

        适用于迁移审核完成后 15 天内的公众号和服务号，每次最多转换 100 个 OpenID。
        openid_list 支持参数表的数组或示例中已编码的 JSON 数组字符串。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/changeopenid/api_changeopenid.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/changeopenid/api_changeopenid.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/changeopenid/api_changeopenid.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/changeopenid/api_changeopenid.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/changeopenid",
            json=ChangeOpenIDRequest(
                from_appid=from_app_id, openid_list=open_id_list
            ).to_payload(),
            result_processor=response_parser(ChangeOpenIDResponse),
        )

    change_openid = change_open_id
