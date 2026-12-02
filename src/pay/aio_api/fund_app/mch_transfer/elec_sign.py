# Generated from src/pay/api/fund_app/mch_transfer/elec_sign.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.pay._resource import PayResource, one_id, segment
from wechat_sdk.pay.models.fund_app.mch_transfer.elec_sign import (
    CreateReceiptRequest,
    CreateReceiptResponse,
    GetReceiptResponse,
)


class ElecSignAPI(PayResource):
    @validate_request
    async def create_receipt(
        self,
        *,
        out_bill_no: Optional[str] = None,
        transfer_bill_no: Optional[str] = None,
    ) -> CreateReceiptResponse:
        """接口英文名：POST /v3/fund-app/mch-transfer/elecsign/out-bill-no

        该接口用于按商户或微信转账单号申请电子回单。

        :param out_bill_no: 商户转账单号。
        :type out_bill_no: Optional[str]
        :param transfer_bill_no: 微信转账单号。
        :type transfer_bill_no: Optional[str]
        :returns: CreateReceiptResponse 对象，包含 state、create_time。
        :rtype: CreateReceiptResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012716452.md
        传入 transfer_bill_no 时使用 POST /v3/fund-app/mch-transfer/elecsign/transfer-bill-no。
        https://pay.weixin.qq.com/doc/v3/merchant/4012716456.md
        """
        selected = one_id(out_bill_no=out_bill_no, transfer_bill_no=transfer_bill_no)
        if "out_bill_no" in selected:
            path = "/v3/fund-app/mch-transfer/elecsign/out-bill-no"
        else:
            path = "/v3/fund-app/mch-transfer/elecsign/transfer-bill-no"
        return await self._arequest(
            "POST",
            path,
            json=CreateReceiptRequest(**selected).to_payload(),
            result_processor=response_parser(CreateReceiptResponse),
        )

    @validate_request
    async def get_receipt(
        self,
        *,
        out_bill_no: Optional[str] = None,
        transfer_bill_no: Optional[str] = None,
    ) -> GetReceiptResponse:
        """接口英文名：GET /v3/fund-app/mch-transfer/elecsign/out-bill-no/{out_bill_no}

        该接口用于按商户或微信转账单号查询电子回单。

        :param out_bill_no: 商户转账单号。
        :type out_bill_no: Optional[str]
        :param transfer_bill_no: 微信转账单号。
        :type transfer_bill_no: Optional[str]
        :returns: GetReceiptResponse 对象，包含 state、create_time、update_time、hash_type 等字段。
        :rtype: GetReceiptResponse

        https://pay.weixin.qq.com/doc/v3/merchant/4012716436.md
        传入 transfer_bill_no 时使用 GET /v3/fund-app/mch-transfer/elecsign/transfer-bill-no/{transfer_bill_no}。
        https://pay.weixin.qq.com/doc/v3/merchant/4012716455.md
        """
        selected = one_id(out_bill_no=out_bill_no, transfer_bill_no=transfer_bill_no)
        if "out_bill_no" in selected:
            path = (
                f"/v3/fund-app/mch-transfer/elecsign/out-bill-no/{segment(out_bill_no)}"
            )
        else:
            path = f"/v3/fund-app/mch-transfer/elecsign/transfer-bill-no/{segment(transfer_bill_no)}"
        return await self._arequest(
            "GET",
            path,
            result_processor=self._with_download_urls(
                response_parser(GetReceiptResponse), "download_url"
            ),
        )

    @validate_request
    async def download(
        self, *, download_url: str, hash_type: str, hash_value: str
    ) -> bytes:
        """接口英文名：GET {download_url}

        该接口用于下载电子回单。

        :param download_url: 微信返回的文件下载地址。
        :type download_url: str
        :param hash_type: 申请下载时返回的摘要算法。
        :type hash_type: str
        :param hash_value: 申请下载时返回的文件摘要。
        :type hash_value: str
        :returns: 下载文件的原始字节。
        :rtype: bytes

        https://pay.weixin.qq.com/doc/v3/merchant/4013866774.md
        """
        return await self.client._download(
            self._download_url(download_url),
            hash_type,
            hash_value,
            asynchronous=True,
            bill=False,
        )
