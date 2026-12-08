# Generated from src/pay/api/offline_face/contracts.py by tools/generate_aio_api.py.
from typing import Optional

from ....core.request import (
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ..._resource import JSON, PayResource, segment
from ...models.offline_face.contracts import (
    GetContractParams,
    GetContractResponse,
    PresignRequest,
    PresignResponse,
)


class ContractsAPI(PayResource):
    @renamed_keywords(facepay_user="face_pay_user")
    @validate_request
    async def presign(
        self,
        *,
        business_name: str,
        face_pay_user: JSON,
        limit_bank_card: Optional[JSON] = None,
        contract_mode: Optional[str] = None,
    ) -> PresignResponse:
        """接口英文名：POST /v3/offlineface/contracts/presign

        该接口用于申请校园刷脸预签约。

        :param business_name: 业务类型。
        :type business_name: str
        :param face_pay_user: 刷脸用户信息。其中 identification_name、phone、identification.identification_number 填加密前的值，由 Client 加密后发送。
        :type face_pay_user: JSON
        :param limit_bank_card: 签约指定银行卡。其中 bank_card_number、identification_name、identification.identification_number、phone 填加密前的值，由 Client 加密后发送。
        :type limit_bank_card: Optional[JSON]
        :param contract_mode: 签约模式。
        :type contract_mode: Optional[str]
        :returns: PresignResponse 对象中的 presign_token 表示会话id。
        :rtype: PresignResponse

        https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html
        """
        return await self.client._sensitive_request(
            "POST",
            self._url("/v3/offlineface/contracts/presign"),
            PresignRequest(
                business_name=business_name,
                facepay_user=face_pay_user,
                limit_bank_card=limit_bank_card,
                contract_mode=contract_mode,
            ).to_payload(),
            (
                "facepay_user.identification_name",
                "facepay_user.phone",
                "facepay_user.identification.identification_number",
                "limit_bank_card.bank_card_number",
                "limit_bank_card.identification_name",
                "limit_bank_card.identification.identification_number",
                "limit_bank_card.phone",
            ),
            asynchronous=True,
            result_processor=response_parser(PresignResponse),
        )

    @validate_request
    async def get_contract(
        self,
        *,
        contract_id: str,
    ) -> GetContractResponse:
        """接口英文名：GET /v3/offlineface/contracts/{contract_id}

        该接口用于查询校园刷脸签约状态。

        :param contract_id: 签约id。
        :type contract_id: str
        :returns: GetContractResponse 对象，包含 contract_id、mch_id、organization_id、user_id 等字段。
        :rtype: GetContractResponse

        https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/k12-development-guidelines.html
        """
        return await self._arequest(
            "GET",
            f"/v3/offlineface/contracts/{segment(contract_id)}",
            params=parse_query(GetContractParams, {"appid": self.client.app_id}),
            result_processor=response_parser(GetContractResponse),
        )
