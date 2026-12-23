# Generated from src/work/api/service/v2.py by tools/generate_aio_api.py.
"""企业微信服务商 V2 接口."""

from ....core.models import JSONValue
from ....core.responses import response_parser
from ...models.service.service import GetPermanentCodeRequestBody
from ...models.service.v2 import (
    GetAuthInfoResponse,
    GetPermanentCodeResponse,
)
from .. import WorkAPI


class V2API(WorkAPI):
    """企业微信服务商 V2 接口."""

    async def get_auth_info(self) -> GetAuthInfoResponse:
        """接口英文名：get_auth_info.

        该接口用于查询授权企业的应用授权信息。

        Returns:
            GetAuthInfoResponse: 包含 dealer_corp_info、auth_corp_info、auth_info。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。

        Notes:
            https://developer.work.weixin.qq.com/document/path/100779
        """
        self.client._require_role("third-party")
        return await self._arequest(
            "POST",
            "/cgi-bin/service/v2/get_auth_info",
            json=self.client._corp_authorization(),
            credential="suite",
            result_processor=response_parser(GetAuthInfoResponse),
        )

    async def get_permanent_code(
        self, *, auth_code: str, **fields: JSONValue
    ) -> GetPermanentCodeResponse:
        """接口英文名：get_permanent_code.

        该接口用于用临时授权码换取企业永久授权码及授权信息。

        Args:
            auth_code (str): 企业完成授权后供服务商换取永久授权码的临时授权码。
            **fields (JSONValue): 按微信字段名传入 JSON 请求体，嵌套对象使用字典。

        Returns:
            GetPermanentCodeResponse: 包含 permanent_code、auth_corp_info、auth_user_info、register_code_info 等业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/100776
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/v2/get_permanent_code",
            json=self._checked_body(
                GetPermanentCodeRequestBody, {"auth_code": auth_code, **fields}
            ),
            credential="suite",
            result_processor=response_parser(GetPermanentCodeResponse),
        )
