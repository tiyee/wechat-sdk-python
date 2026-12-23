# Generated from src/miniapp/api/sec_center/safety_control_capability.py by tools/generate_aio_api.py.
"""小程序安全中心风控能力接口."""

from typing import Optional

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.sec_center.safety_control_capability import (
    GetUserRiskRankRequest,
    GetUserRiskRankResponse,
)
from .._base import MiniAppAPI


class SafetyControlCapabilityAPI(MiniAppAPI):
    """小程序安全中心风控能力接口."""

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
        """接口英文名：getUserRiskRank.

        该接口用于获取用户安全等级。

        Args:
            open_id (str): 用户的openid。
            scene (int): 场景值，0:注册，1:营销作弊, 2:UGC。
            client_ip (str): 用户访问源ip。
            mobile_no (Optional[str]): 用户手机号。
            email_address (Optional[str]): 用户邮箱地址。
            extended_info (Optional[str]): 额外补充信息。
            is_test (Optional[bool]): 是否进行测试调用，默认 False，按正式调用处理。
            bank_card_no (Optional[str]): 银行卡号。
            cert_no (Optional[str]): 证件号码。

        Returns:
            GetUserRiskRankResponse: 包含 risk_rank、unoin_id。

        Notes:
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
