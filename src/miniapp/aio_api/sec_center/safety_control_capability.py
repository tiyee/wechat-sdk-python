# Generated from src/miniapp/api/sec_center/safety_control_capability.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.sec_center.safety_control_capability import (
    GetUserRiskRankRequest,
    GetUserRiskRankResponse,
)


class SafetyControlCapabilityAPI(MiniAppAPI):
    @renamed_keywords(openid="open_id")
    @validate_request
    async def get_user_risk_rank(
        self,
        open_id: str,
        scene: int,
        client_ip: str,
        *,
        mobile_no: Optional[str] = None,
        email_address: Optional[str] = None,
        extended_info: Optional[str] = None,
        is_test: Optional[bool] = False,
        bank_card_no: Optional[str] = None,
        cert_no: Optional[str] = None,
    ) -> GetUserRiskRankResponse:
        """接口英文名：getUserRiskRank

        该接口用于获取用户安全等级。

        :param open_id: 用户的openid。
        :type open_id: str
        :param scene: 场景值，0:注册，1:营销作弊, 2:UGC。
        :type scene: int
        :param client_ip: 用户访问源ip。
        :type client_ip: str
        :param mobile_no: 用户手机号。
        :type mobile_no: Optional[str]
        :param email_address: 用户邮箱地址。
        :type email_address: Optional[str]
        :param extended_info: 额外补充信息。
        :type extended_info: Optional[str]
        :param is_test: 默认值false。
        :type is_test: Optional[bool]
        :param bank_card_no: 银行卡号。
        :type bank_card_no: Optional[str]
        :param cert_no: 证件号码。
        :type cert_no: Optional[str]
        :returns: GetUserRiskRankResponse 对象，包含 risk_rank、unoin_id。
        :rtype: GetUserRiskRankResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token。
        支持服务通信二次加密与签名。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/sec-center/safety-control-capability/api_getuserriskrank.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/sec-center/safety-control-capability/api_getuserriskrank.md
        """
        return await self._encryptable_request(
            "POST",
            "/wxa/getuserriskrank",
            json=GetUserRiskRankRequest(
                appid=self.client._require_credential("app_id"),
                openid=open_id,
                scene=scene,
                mobile_no=mobile_no,
                client_ip=client_ip,
                email_address=email_address,
                extended_info=extended_info,
                is_test=is_test,
                bank_card_no=bank_card_no,
                cert_no=cert_no,
            ).to_payload(),
            result_processor=response_parser(GetUserRiskRankResponse),
        )
