# Generated from src/pay/api/fund_app/mch_transfer/transfer_bills.py by tools/generate_aio_api.py.
"""微信支付商家转账单接口."""

from typing import Optional

from .....core.request import renamed_keywords, validate_request
from .....core.responses import response_parser
from ...._resource import JSON, PayResource, one_id, segment
from ....models.fund_app.mch_transfer.transfer_bills import (
    CancelResponse,
    CreateTransferRequest,
    CreateTransferResponse,
    GetTransferResponse,
    PreTransferWithAuthorizationRequest,
    PreTransferWithAuthorizationResponse,
    TransferRequest,
    TransferResponse,
)


class TransferBillsAPI(PayResource):
    """微信支付商家转账单接口."""

    @renamed_keywords(openid="open_id")
    @validate_request
    async def create_transfer(
        self,
        *,
        out_bill_no: str,
        transfer_scene_id: str,
        open_id: str,
        user_name: Optional[str] = None,
        transfer_amount: int,
        transfer_remark: str,
        notify_url: Optional[str] = None,
        user_recv_perception: Optional[str] = None,
        transfer_scene_report_infos: list,
        user_recv_style: Optional[JSON] = None,
    ) -> CreateTransferResponse:
        """接口英文名：POST /v3/fund-app/mch-transfer/transfer-bills.

        该接口用于发起转账。

        Args:
            out_bill_no (str): 商户单号。
            transfer_scene_id (str): 转账场景ID。
            open_id (str): 收款用户OpenID。
            user_name (Optional[str]): 收款用户姓名。传入明文，由 Client 加密后发送。
            transfer_amount (int): 转账金额。
            transfer_remark (str): 转账备注。
            notify_url (Optional[str]): 通知地址。
            user_recv_perception (Optional[str]): 用户收款感知。
            transfer_scene_report_infos (list): 转账场景报备信息。
                每个元素使用以下字段。

                - info_type（str，信息类型）
                - info_content（str，信息内容）
            user_recv_style (Optional[JSON]): 用户收款样式。

                - type（str，用户收款样式类型）

        Returns:
            CreateTransferResponse: 包含 out_bill_no、transfer_bill_no、create_time、state 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012716434.md
        """
        return await self.client._sensitive_request(
            "POST",
            self._url("/v3/fund-app/mch-transfer/transfer-bills"),
            CreateTransferRequest(
                appid=self.client._require_credential("app_id"),
                out_bill_no=out_bill_no,
                transfer_scene_id=transfer_scene_id,
                openid=open_id,
                user_name=user_name,
                transfer_amount=transfer_amount,
                transfer_remark=transfer_remark,
                notify_url=notify_url,
                user_recv_perception=user_recv_perception,
                transfer_scene_report_infos=transfer_scene_report_infos,
                user_recv_style=user_recv_style,
            ).to_payload(),
            ("user_name",),
            asynchronous=True,
            result_processor=response_parser(CreateTransferResponse),
        )

    @validate_request
    async def get_transfer(
        self,
        *,
        out_bill_no: Optional[str] = None,
        transfer_bill_no: Optional[str] = None,
    ) -> GetTransferResponse:
        """接口英文名：GET /v3/fund-app/mch-transfer/transfer-bills/out-bill-no/{out_bill_no}.

        该接口用于按商户或微信转账单号查询转账单。

        Args:
            out_bill_no (Optional[str]): 商户单号。
            transfer_bill_no (Optional[str]): 微信转账单号。

        Returns:
            GetTransferResponse: 包含 out_bill_no、transfer_bill_no、state、transfer_amount 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012716437.md
            传入 transfer_bill_no 时使用 GET /v3/fund-app/mch-transfer/transfer-bills/transfer-bill-no/{transfer_bill_no}。
            https://pay.weixin.qq.com/doc/v3/merchant/4012716457.md
        """
        selected = one_id(out_bill_no=out_bill_no, transfer_bill_no=transfer_bill_no)
        if "out_bill_no" in selected:
            path = f"/v3/fund-app/mch-transfer/transfer-bills/out-bill-no/{segment(out_bill_no)}"
        else:
            path = f"/v3/fund-app/mch-transfer/transfer-bills/transfer-bill-no/{segment(transfer_bill_no)}"
        return await self._arequest(
            "GET", path, result_processor=response_parser(GetTransferResponse)
        )

    @validate_request
    async def cancel(self, *, out_bill_no: str) -> CancelResponse:
        """接口英文名：POST /v3/fund-app/mch-transfer/transfer-bills/out-bill-no/{out_bill_no}/cancel.

        该接口用于撤销转账。

        Args:
            out_bill_no (str): 商户单号。

        Returns:
            CancelResponse: 包含 out_bill_no、transfer_bill_no、state、update_time。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4012716458.md
        """
        return await self._arequest(
            "POST",
            f"/v3/fund-app/mch-transfer/transfer-bills/out-bill-no/{segment(out_bill_no)}/cancel",
            result_processor=response_parser(CancelResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def pre_transfer_with_authorization(
        self,
        *,
        out_bill_no: str,
        transfer_scene_id: str,
        open_id: str,
        user_name: Optional[str] = None,
        transfer_amount: int,
        transfer_remark: str,
        notify_url: Optional[str] = None,
        user_recv_perception: Optional[str] = None,
        transfer_scene_report_infos: Optional[list] = None,
        authorization_info: Optional[JSON] = None,
    ) -> PreTransferWithAuthorizationResponse:
        """接口英文名：POST /v3/fund-app/mch-transfer/transfer-bills/pre-transfer-with-authorization.

        该接口用于发起转账并完成免确认收款授权。

        Args:
            out_bill_no (str): 商户单号。
            transfer_scene_id (str): 转账场景ID。
            open_id (str): 收款用户OpenID。
            user_name (Optional[str]): 收款用户姓名。传入明文，由 Client 加密后发送。
            transfer_amount (int): 转账金额。
            transfer_remark (str): 转账备注。
            notify_url (Optional[str]): 通知地址。
            user_recv_perception (Optional[str]): 用户收款感知。
            transfer_scene_report_infos (Optional[list]): 转账场景报备信息。
                每个元素使用以下字段。

                - info_type（str，信息类型）
                - info_content（str，信息内容）
            authorization_info (Optional[JSON]): 免确认收款授权信息。

                - user_display_name（str，用户展示名称）
                - out_authorization_no（str，商户侧授权单号）
                - authorization_notify_url（str，免确认收款授权结果通知地址）

        Returns:
            PreTransferWithAuthorizationResponse: 包含 out_bill_no、transfer_bill_no、create_time、state 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4014399293.md
        """
        return await self.client._sensitive_request(
            "POST",
            self._url(
                "/v3/fund-app/mch-transfer/transfer-bills/pre-transfer-with-authorization"
            ),
            PreTransferWithAuthorizationRequest(
                appid=self.client._require_credential("app_id"),
                out_bill_no=out_bill_no,
                transfer_scene_id=transfer_scene_id,
                openid=open_id,
                user_name=user_name,
                transfer_amount=transfer_amount,
                transfer_remark=transfer_remark,
                notify_url=notify_url,
                user_recv_perception=user_recv_perception,
                transfer_scene_report_infos=transfer_scene_report_infos,
                authorization_info=authorization_info,
            ).to_payload(),
            ("user_name",),
            asynchronous=True,
            result_processor=response_parser(PreTransferWithAuthorizationResponse),
        )

    @validate_request
    async def transfer(
        self,
        *,
        out_bill_no: str,
        transfer_scene_id: str,
        user_name: Optional[str] = None,
        transfer_amount: int,
        transfer_remark: str,
        user_recv_perception: Optional[str] = None,
        transfer_scene_report_infos: list,
        authorization_id: Optional[str] = None,
        out_authorization_no: Optional[str] = None,
    ) -> TransferResponse:
        """接口英文名：POST /v3/fund-app/mch-transfer/transfer-bills/transfer.

        该接口用于用户授权后转账。

        Args:
            out_bill_no (str): 商户单号。
            transfer_scene_id (str): 转账场景ID。
            user_name (Optional[str]): 收款用户姓名。传入明文，由 Client 加密后发送。
            transfer_amount (int): 转账金额。
            transfer_remark (str): 转账备注。
            user_recv_perception (Optional[str]): 用户收款感知。
            transfer_scene_report_infos (list): 每项包含 info_type（信息类型）和 info_content（该类型的报备内容），均为必填字符串，按 transfer_scene_id 对应的场景填写。
            authorization_id (Optional[str]): 微信免确认收款授权单号，与 out_authorization_no 二选一。
            out_authorization_no (Optional[str]): 商户生成的授权单号，与 authorization_id 二选一。

        Returns:
            TransferResponse: 包含 out_bill_no、transfer_bill_no、state、transfer_amount 等字段。

        Notes:
            https://pay.weixin.qq.com/doc/v3/merchant/4014399371.md
        """
        return await self.client._sensitive_request(
            "POST",
            self._url("/v3/fund-app/mch-transfer/transfer-bills/transfer"),
            TransferRequest(
                appid=self.client._require_credential("app_id"),
                out_bill_no=out_bill_no,
                transfer_scene_id=transfer_scene_id,
                user_name=user_name,
                transfer_amount=transfer_amount,
                transfer_remark=transfer_remark,
                user_recv_perception=user_recv_perception,
                transfer_scene_report_infos=transfer_scene_report_infos,
                authorization_id=authorization_id,
                out_authorization_no=out_authorization_no,
            ).to_payload(),
            ("user_name",),
            asynchronous=True,
            result_processor=response_parser(TransferResponse),
        )
