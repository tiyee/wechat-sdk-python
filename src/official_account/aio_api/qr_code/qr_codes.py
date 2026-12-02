# Generated from src/official_account/api/qr_code/qr_codes.py by tools/generate_aio_api.py.
"""微信公众号 qr_code/qr_codes 接口。"""

from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.official_account.aio_api._base import OfficialAccountAPI
from wechat_sdk.official_account.models.qr_code.qr_codes import (
    CreateQRCodeRequest,
    CreateQrCodeResponse,
)

from ....core.request import JSON


class QRCodesAPI(OfficialAccountAPI):
    @validate_request
    async def create_qr_code(
        self,
        action_name: str,
        action_info: JSON,
        *,
        expire_seconds: Optional[int] = None,
    ) -> CreateQrCodeResponse:
        """接口英文名：createQRCode

        该接口用于为指定场景申请临时或永久二维码的 ticket。

        :param action_name: 二维码类型。
        :type action_name: str
        :param action_info: 二维码详细信息。

            - scene（对象，场景信息）

        :type action_info: JSON
        :param expire_seconds: 二维码有效时间（秒），最大2592000，仅临时二维码需要。
        :type expire_seconds: Optional[int]
        :returns: CreateQrCodeResponse 对象，包含 ticket、expire_seconds、url。
        :rtype: CreateQrCodeResponse

        适用账号：服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/qrcode/qrcodes/api_createqrcode.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/qrcode/qrcodes/api_createqrcode.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/qrcode/create",
            json=CreateQRCodeRequest(
                expire_seconds=expire_seconds,
                action_name=action_name,
                action_info=action_info,
            ).to_payload(),
            result_processor=response_parser(CreateQrCodeResponse),
        )
