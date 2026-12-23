# Generated from src/pay/api/offline_face/auth_info.py by tools/generate_aio_api.py.
"""微信支付线下刷脸授权信息接口."""

from typing import Optional

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ..._resource import PayResource
from ...models.offline_face.auth_info import (
    GetAuthInfoRequest,
    GetAuthInfoResponse,
)


class AuthInfoAPI(PayResource):
    """微信支付线下刷脸授权信息接口."""

    @renamed_keywords(sub_mchid="sub_mch_id", sub_appid="sub_app_id")
    @validate_request
    async def get_auth_info(
        self,
        *,
        sub_mch_id: str,
        device_id: str,
        raw_data: str,
        organization_id: str,
        sub_app_id: Optional[str] = None,
    ) -> GetAuthInfoResponse:
        """接口英文名：POST /v3/offlineface/authinfo.

        该接口用于获取校园终端刷脸凭证。

        Args:
            sub_mch_id (str): 子商户号。
            device_id (str): 设备id。
            raw_data (str): 微信人脸 SDK 返回的终端初始化数据，按原字符串传入。
            organization_id (str): 机构id。
            sub_app_id (Optional[str]): 子appid。

        Returns:
            GetAuthInfoResponse: auth_info 表示授权信息。

        Notes:
            https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html
        """
        return await self._arequest(
            "POST",
            "/v3/offlineface/authinfo",
            json=GetAuthInfoRequest(
                sp_appid=self.client._require_credential("app_id"),
                sub_mchid=sub_mch_id,
                device_id=device_id,
                raw_data=raw_data,
                organization_id=organization_id,
                sub_appid=sub_app_id,
            ).to_payload(),
            result_processor=response_parser(GetAuthInfoResponse),
        )
