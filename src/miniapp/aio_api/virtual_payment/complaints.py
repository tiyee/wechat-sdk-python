# Generated from src/miniapp/api/virtual_payment/complaints.py by tools/generate_aio_api.py.
"""小程序虚拟支付投诉接口."""

from typing import Any, List, Optional

from ....core.models import EmptyRequest, StatusResponse
from ....core.request import (
    parse_query,
    renamed_keywords,
    validate_request,
)
from ....core.responses import response_parser
from ...models.virtual_payment.complaints import (
    CompleteComplaintRequest,
    GetComplaintDetailRequest,
    GetComplaintDetailResponse,
    GetComplaintListRequest,
    GetComplaintListResponse,
    GetNegotiationHistoryRequest,
    GetNegotiationHistoryResponse,
    GetUploadFileSignRequest,
    GetUploadFileSignResponse,
    QueryPunishmentReasonsResponse,
    ResponseComplaintRequest,
    UploadVpFileRequest,
    UploadVpFileResponse,
)
from ...models.virtual_payment.signatures import (
    PaymentSignatureParams,
)
from ._base import VirtualPaymentGroupAPI


class ComplaintsAPI(VirtualPaymentGroupAPI):
    """小程序虚拟支付投诉接口."""

    @validate_request
    async def complete_complaint(
        self,
        env: int,
        complaint_id: str,
        *,
        pay_sig: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：complete_complaint.

        该接口用于完成投诉处理。

        Args:
            env (int): 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
            complaint_id (str): 投诉id，获取投诉列表接口返回。
            pay_sig (Optional[str]): 支付签名。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_complete_complaint.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_complete_complaint.md
        """
        return await self._xpay(
            "/xpay/complete_complaint",
            CompleteComplaintRequest(env=env, complaint_id=complaint_id).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_complaint_detail(
        self,
        env: int,
        complaint_id: str,
        *,
        pay_sig: Optional[str] = None,
    ) -> GetComplaintDetailResponse:
        """接口英文名：get_complaint_detail.

        该接口用于获取投诉详情。

        Args:
            env (int): 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
            complaint_id (str): 投诉id，get_complaint_list接口返回。
            pay_sig (Optional[str]): 支付签名。

        Returns:
            GetComplaintDetailResponse: complaint 表示与get_complaint_list接口的complaints一致。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_get_complaint_detail.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_get_complaint_detail.md
        """
        return await self._xpay(
            "/xpay/get_complaint_detail",
            GetComplaintDetailRequest(env=env, complaint_id=complaint_id).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(GetComplaintDetailResponse),
        )

    @validate_request
    async def get_complaint_list(
        self,
        env: int,
        begin_date: str,
        end_date: str,
        offset: int,
        limit: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> GetComplaintListResponse:
        """接口英文名：get_complaint_list.

        该接口用于获取投诉列表。

        Args:
            env (int): 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
            begin_date (str): 筛选开始时间，格式为yyyy-mm-dd,如"2023-01-01"。
            end_date (str): 筛选结束时间，格式为yyyy-mm-dd,如"2023-01-01"。
            offset (int): 筛选偏移，从0开始。
            limit (int): 筛选最多返回条数。
            pay_sig (Optional[str]): 支付签名。

        Returns:
            GetComplaintListResponse: 包含 total、complaints。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_get_complaint_list.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_get_complaint_list.md
        """
        return await self._xpay(
            "/xpay/get_complaint_list",
            GetComplaintListRequest(
                env=env,
                begin_date=begin_date,
                end_date=end_date,
                offset=offset,
                limit=limit,
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(GetComplaintListResponse),
        )

    @validate_request
    async def get_negotiation_history(
        self,
        env: int,
        complaint_id: str,
        offset: int,
        limit: int,
        *,
        pay_sig: Optional[str] = None,
    ) -> GetNegotiationHistoryResponse:
        """接口英文名：get_negotiation_history.

        该接口用于获取协商历史。

        Args:
            env (int): 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
            complaint_id (str): 投诉id，get_complaint_list接口返回。
            offset (int): 筛选偏移，从0开始。
            limit (int): 筛选最多返回条数。
            pay_sig (Optional[str]): 支付签名。

        Returns:
            GetNegotiationHistoryResponse: 包含 total、history。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_get_negotiation_history.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_get_negotiation_history.md
        """
        return await self._xpay(
            "/xpay/get_negotiation_history",
            GetNegotiationHistoryRequest(
                env=env, complaint_id=complaint_id, offset=offset, limit=limit
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(GetNegotiationHistoryResponse),
        )

    @renamed_keywords(wxpay_url="wx_pay_url")
    @validate_request
    async def get_upload_file_sign(
        self,
        env: int,
        wx_pay_url: str,
        convert_cos: bool,
        complaint_id: str,
        *,
        pay_sig: Optional[str] = None,
    ) -> GetUploadFileSignResponse:
        """接口英文名：get_upload_file_sign.

        该接口用于获取微信支付反馈投诉图片的签名头部。

        Args:
            env (int): 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
            wx_pay_url (str): 微信支付的图片地址格式为"。
            convert_cos (bool): 是否转存到cos，转存后可以获得图片的临时下载地址，30分钟有效。
            complaint_id (str): 对应的反馈投诉id。
            pay_sig (Optional[str]): 支付签名。

        Returns:
            GetUploadFileSignResponse: cos_url 表示当convert_cos为true时才有意义，返回转存后的url地址，30分钟有效。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_get_upload_file_sign.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_get_upload_file_sign.md
        """
        return await self._xpay(
            "/xpay/get_upload_file_sign",
            GetUploadFileSignRequest(
                env=env,
                wxpay_url=wx_pay_url,
                convert_cos=convert_cos,
                complaint_id=complaint_id,
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=self._with_download_urls(
                response_parser(GetUploadFileSignResponse), "cos_url"
            ),
        )

    @validate_request
    async def query_punishment_reasons(
        self,
        *,
        pay_sig: Optional[str] = None,
    ) -> QueryPunishmentReasonsResponse:
        """接口英文名：query_punishment_reasons.

        该接口用于商户被管控原因查询。

        Args:
            pay_sig (Optional[str]): 支付签名。

        Returns:
            QueryPunishmentReasonsResponse: 包含 nickname、merchant_code、limited_functions、other_limited_functions 等字段。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_punishment_reasons.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_query_punishment_reasons.md
        """
        return await self._xpay(
            "/xpay/query_punishment_reasons",
            EmptyRequest().to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(QueryPunishmentReasonsResponse),
        )

    @validate_request
    async def response_complaint(
        self,
        env: int,
        complaint_id: str,
        response_content: str,
        response_images: List[Any],
        *,
        pay_sig: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：response_complaint.

        该接口用于回复用户。

        Args:
            env (int): 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
            complaint_id (str): 投诉id，get_complaint_list接口返回。
            response_content (str): 回复内容。
            response_images (List[Any]): 每一项的内容为string，传upload_vp_file接口返回的file_id。
            pay_sig (Optional[str]): 支付签名。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_response_complaint.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_response_complaint.md
        """
        return await self._xpay(
            "/xpay/response_complaint",
            ResponseComplaintRequest(
                env=env,
                complaint_id=complaint_id,
                response_content=response_content,
                response_images=response_images,
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def upload_vp_file(
        self,
        env: int,
        base64_img: str,
        img_url: str,
        file_name: str,
        *,
        pay_sig: Optional[str] = None,
    ) -> UploadVpFileResponse:
        """接口英文名：upload_vp_file.

        该接口用于上传媒体文件。

        Args:
            env (int): 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
            base64_img (str): 经base64编码后的图片内容，使用这个字段最多只能传1m的图片，超过1m请使用img_url字段。
            img_url (str): 图片url，需要能直接下载，不能是返回302等返回码的地址，最高允许传2m图片（优先使用img_url）。
            file_name (str): 图片名称。
            pay_sig (Optional[str]): 支付签名。

        Returns:
            UploadVpFileResponse: file_id 表示返回文件id。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_upload_vp_file.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/VirtualPayment/api_upload_vp_file.md
        """
        return await self._xpay(
            "/xpay/upload_vp_file",
            UploadVpFileRequest(
                env=env, base64_img=base64_img, img_url=img_url, file_name=file_name
            ).to_payload(),
            parse_query(PaymentSignatureParams, {"pay_sig": pay_sig}),
            result_processor=response_parser(UploadVpFileResponse),
        )
