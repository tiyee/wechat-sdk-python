# Generated from src/pay/api/offline_face/auth_info.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import PayResource
from wechat_sdk.pay.models.offline_face.auth_info import (
    GetAuthInfoRequest,
    GetAuthInfoResponse,
)


class AuthInfoAPI(PayResource):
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
        """接口英文名：POST /v3/offlineface/authinfo

        该接口用于获取校园终端刷脸凭证。

        :param sub_mch_id: 子商户号。
        :type sub_mch_id: str
        :param device_id: 设备id。
        :type device_id: str
        :param raw_data: 微信人脸 SDK 返回的终端初始化数据，按原字符串传入。
        :type raw_data: str
        :param organization_id: 机构id。
        :type organization_id: str
        :param sub_app_id: 子appid。
        :type sub_app_id: Optional[str]
        :returns: GetAuthInfoResponse 对象中的 auth_info 表示授权信息。
        :rtype: GetAuthInfoResponse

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
