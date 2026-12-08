# Generated from src/pay/api/fund_app/mch_transfer/transfer_bills.py by tools/generate_aio_api.py.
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
        """接口英文名：POST /v3/fund-app/mch-transfer/transfer-bills

        该接口用于发起转账。

        :param out_bill_no: 商户单号。
        :type out_bill_no: str
        :param transfer_scene_id: 转账场景ID。
        :type transfer_scene_id: str
        :param open_id: 收款用户OpenID。
        :type open_id: str
        :param user_name: 收款用户姓名。传入明文，由 Client 加密后发送。
        :type user_name: Optional[str]
        :param transfer_amount: 转账金额。
        :type transfer_amount: int
        :param transfer_remark: 转账备注。
        :type transfer_remark: str
        :param notify_url: 通知地址。
        :type notify_url: Optional[str]
        :param user_recv_perception: 用户收款感知。
        :type user_recv_perception: Optional[str]
        :param transfer_scene_report_infos: 转账场景报备信息。
            每个元素使用以下字段。

            - info_type（str，信息类型）
            - info_content（str，信息内容）

        :type transfer_scene_report_infos: list
        :param user_recv_style: 用户收款样式。

            - type（str，用户收款样式类型）

        :type user_recv_style: Optional[JSON]
        :returns: CreateTransferResponse 对象，包含 out_bill_no、transfer_bill_no、create_time、state 等字段。
        :rtype: CreateTransferResponse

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
        """接口英文名：GET /v3/fund-app/mch-transfer/transfer-bills/out-bill-no/{out_bill_no}

        该接口用于按商户或微信转账单号查询转账单。

        :param out_bill_no: 商户单号。
        :type out_bill_no: Optional[str]
        :param transfer_bill_no: 微信转账单号。
        :type transfer_bill_no: Optional[str]
        :returns: GetTransferResponse 对象，包含 out_bill_no、transfer_bill_no、state、transfer_amount 等字段。
        :rtype: GetTransferResponse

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
        """接口英文名：POST /v3/fund-app/mch-transfer/transfer-bills/out-bill-no/{out_bill_no}/cancel

        该接口用于撤销转账。

        :param out_bill_no: 商户单号。
        :type out_bill_no: str
        :returns: CancelResponse 对象，包含 out_bill_no、transfer_bill_no、state、update_time。
        :rtype: CancelResponse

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
        """接口英文名：POST /v3/fund-app/mch-transfer/transfer-bills/pre-transfer-with-authorization

        该接口用于发起转账并完成免确认收款授权。

        :param out_bill_no: 商户单号。
        :type out_bill_no: str
        :param transfer_scene_id: 转账场景ID。
        :type transfer_scene_id: str
        :param open_id: 收款用户OpenID。
        :type open_id: str
        :param user_name: 收款用户姓名。传入明文，由 Client 加密后发送。
        :type user_name: Optional[str]
        :param transfer_amount: 转账金额。
        :type transfer_amount: int
        :param transfer_remark: 转账备注。
        :type transfer_remark: str
        :param notify_url: 通知地址。
        :type notify_url: Optional[str]
        :param user_recv_perception: 用户收款感知。
        :type user_recv_perception: Optional[str]
        :param transfer_scene_report_infos: 转账场景报备信息。
            每个元素使用以下字段。

            - info_type（str，信息类型）
            - info_content（str，信息内容）

        :type transfer_scene_report_infos: Optional[list]
        :param authorization_info: 免确认收款授权信息。

            - user_display_name（str，用户展示名称）
            - out_authorization_no（str，商户侧授权单号）
            - authorization_notify_url（str，免确认收款授权结果通知地址）

        :type authorization_info: Optional[JSON]
        :returns: PreTransferWithAuthorizationResponse 对象，包含 out_bill_no、transfer_bill_no、create_time、state 等字段。
        :rtype: PreTransferWithAuthorizationResponse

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
        """接口英文名：POST /v3/fund-app/mch-transfer/transfer-bills/transfer

        该接口用于用户授权后转账。

        :param out_bill_no: 商户单号。
        :type out_bill_no: str
        :param transfer_scene_id: 转账场景ID。
        :type transfer_scene_id: str
        :param user_name: 收款用户姓名。传入明文，由 Client 加密后发送。
        :type user_name: Optional[str]
        :param transfer_amount: 转账金额。
        :type transfer_amount: int
        :param transfer_remark: 转账备注。
        :type transfer_remark: str
        :param user_recv_perception: 用户收款感知。
        :type user_recv_perception: Optional[str]
        :param transfer_scene_report_infos: 每项包含 info_type（信息类型）和 info_content（该类型的报备内容），均为必填字符串，按 transfer_scene_id 对应的场景填写。
        :type transfer_scene_report_infos: list
        :param authorization_id: 微信免确认收款授权单号，与 out_authorization_no 二选一。
        :type authorization_id: Optional[str]
        :param out_authorization_no: 商户生成的授权单号，与 authorization_id 二选一。
        :type out_authorization_no: Optional[str]
        :returns: TransferResponse 对象，包含 out_bill_no、transfer_bill_no、state、transfer_amount 等字段。
        :rtype: TransferResponse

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
