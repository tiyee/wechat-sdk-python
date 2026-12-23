# Generated from src/official_account/api/one_code.py by tools/generate_aio_api.py.
"""公众号一物一码接口."""

from typing import Optional

from ...core.request import renamed_keywords, validate_request
from ...core.responses import response_parser
from ..models.one_code import (
    IntpMarketCodeApplyCodeDownloadRequest,
    IntpMarketCodeApplyCodeDownloadResponse,
    IntpMarketCodeApplyCodeQueryRequest,
    IntpMarketCodeApplyCodeQueryResponse,
    IntpMarketCodeApplyCodeRequest,
    IntpMarketCodeApplyCodeResponse,
    IntpMarketCodeCodeActiveQueryRequest,
    IntpMarketCodeCodeActiveQueryResponse,
    IntpMarketCodeCodeActiveRequest,
    IntpMarketCodeTicketToCodeRequest,
    IntpMarketCodeTicketToCodeResponse,
    StatusResponse,
)
from ._base import OfficialAccountAPI


class OneCodeAPI(OfficialAccountAPI):
    """公众号一物一码接口."""

    @validate_request
    async def intp_market_code_apply_code(
        self, code_count: int, isv_application_id: str
    ) -> IntpMarketCodeApplyCodeResponse:
        """接口英文名：intp_marketcode_applycode.

        该接口用于批量申请指定数量的一物一码营销二维码。

        Args:
            code_count (int): 申请码的数量，≥10000，≤20000000，10000的整数倍。
            isv_application_id (str): 外部单号，相同isv_application_id视为同一申请单。

        Returns:
            IntpMarketCodeApplyCodeResponse: application_id 表示申请单号。

        Notes:
            适用账号：服务号（需申请）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_applycode.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_applycode.md
        """
        return await self._arequest(
            "POST",
            "/intp/marketcode/applycode",
            json=IntpMarketCodeApplyCodeRequest(
                code_count=code_count, isv_application_id=isv_application_id
            ).to_payload(),
            result_processor=response_parser(IntpMarketCodeApplyCodeResponse),
        )

    @validate_request
    async def intp_market_code_apply_code_download(
        self, application_id: int, code_start: int, code_end: int
    ) -> IntpMarketCodeApplyCodeDownloadResponse:
        """接口英文名：intp_marketcode_applycodedownload.

        该接口用于按申请单和码号区间下载已生成的营销二维码包。

        Args:
            application_id (int): 申请单号。
            code_start (int): 开始位置，来自查询二维码申请接口。
            code_end (int): 结束位置，来自查询二维码申请接口。

        Returns:
            IntpMarketCodeApplyCodeDownloadResponse: buffer 表示文件buffer，需要先base64 decode，再做解密操作（解密参见3.1）。

        Notes:
            适用账号：服务号（需申请）。
            申请单状态为 FINISH 后按区间下载，返回模型保留原始 buffer。
            官方页面：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_applycodedownload.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_applycodedownload.md
        """
        return await self._arequest(
            "POST",
            "/intp/marketcode/applycodedownload",
            json=IntpMarketCodeApplyCodeDownloadRequest(
                application_id=application_id, code_start=code_start, code_end=code_end
            ).to_payload(),
            result_processor=response_parser(IntpMarketCodeApplyCodeDownloadResponse),
        )

    @validate_request
    async def intp_market_code_apply_code_query(
        self,
        *,
        application_id: Optional[int] = None,
        isv_application_id: Optional[str] = None,
    ) -> IntpMarketCodeApplyCodeQueryResponse:
        """接口英文名：intp_marketcode_applycodequery.

        该接口用于查询营销二维码申请单的状态和详情。

        Args:
            application_id (Optional[int]): 申请单号。
            isv_application_id (Optional[str]): 外部单号，相同isv_application_id视为同一申请单。

        Returns:
            IntpMarketCodeApplyCodeQueryResponse: 包含 status、application_id、isv_application_id、code_generate_list 等字段。

        Notes:
            适用账号：服务号（需申请）。
            按申请单号 application_id 或外部单号 isv_application_id 查询。
            官方页面：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_applycodequery.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_applycodequery.md
        """
        return await self._arequest(
            "POST",
            "/intp/marketcode/applycodequery",
            json=IntpMarketCodeApplyCodeQueryRequest(
                application_id=application_id, isv_application_id=isv_application_id
            ).to_payload(),
            result_processor=response_parser(IntpMarketCodeApplyCodeQueryResponse),
        )

    @renamed_keywords(wxa_appid="wxa_app_id")
    @validate_request
    async def intp_market_code_code_active(
        self,
        application_id: int,
        activity_name: str,
        product_brand: str,
        product_title: str,
        product_code: str,
        wxa_app_id: str,
        wxa_path: str,
        code_start: int,
        code_end: int,
        *,
        wxa_type: Optional[int] = 0,
    ) -> StatusResponse:
        """接口英文名：intp_marketcode_codeactive.

        该接口用于为指定码号区间的营销二维码绑定活动信息并激活。

        Args:
            application_id (int): 申请单号。
            activity_name (str): 活动名称,数据分析活动区分依据，请规范命名。
            product_brand (str): 商品品牌,数据分析品牌区分依据，请规范命名。
            product_title (str): 商品标题,数据分析商品区分依据，请规范命名。
            product_code (str): 商品条码,EAN商品条码，请规范填写。
            wxa_app_id (str): 小程序的appid,扫码跳转小程序的appid。
            wxa_path (str): 小程序的path,扫码跳转小程序的path。
            code_start (int): 激活码段的起始位,如0（包含该值）。
            code_end (int): 激活码段的结束位,如9999（包含该值）。
            wxa_type (Optional[int]): 小程序版本,默认为0正式版，开发版为1，体验版为2。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：服务号（需申请）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_codeactive.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_codeactive.md
        """
        return await self._arequest(
            "POST",
            "/intp/marketcode/codeactive",
            json=IntpMarketCodeCodeActiveRequest(
                application_id=application_id,
                activity_name=activity_name,
                product_brand=product_brand,
                product_title=product_title,
                product_code=product_code,
                wxa_appid=wxa_app_id,
                wxa_path=wxa_path,
                wxa_type=wxa_type,
                code_start=code_start,
                code_end=code_end,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def intp_market_code_code_active_query(
        self,
        *,
        application_id: Optional[int] = None,
        code_index: Optional[int] = None,
        code_url: Optional[str] = None,
        code: Optional[str] = None,
    ) -> IntpMarketCodeCodeActiveQueryResponse:
        """接口英文名：intp_marketcode_codeactivequery.

        该接口用于查询营销二维码的激活状态和关联信息。

        Args:
            application_id (Optional[int]): 申请单号。
            code_index (Optional[int]): 该码在批次中的偏移量,传入application_id时必填。
            code_url (Optional[str]): 28位普通码字符,code与code_url二选一。
            code (Optional[str]): 九位的字符串原始码,code与code_url二选一。

        Returns:
            IntpMarketCodeCodeActiveQueryResponse: 包含 code、application_id、isv_application_id、activity_name 等字段。

        Notes:
            适用账号：服务号（需申请）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_codeactivequery.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_codeactivequery.md
        """
        return await self._arequest(
            "POST",
            "/intp/marketcode/codeactivequery",
            json=IntpMarketCodeCodeActiveQueryRequest(
                application_id=application_id,
                code_index=code_index,
                code_url=code_url,
                code=code,
            ).to_payload(),
            result_processor=response_parser(IntpMarketCodeCodeActiveQueryResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def intp_market_code_ticket_to_code(
        self, open_id: str, code_ticket: str
    ) -> IntpMarketCodeTicketToCodeResponse:
        """接口英文名：intp_marketcode_tickettocode.

        该接口用于将用户扫码得到的临时票据兑换为营销码。

        Args:
            open_id (str): 用户的openid。
            code_ticket (str): 跳转时带上的code_ticket参数。

        Returns:
            IntpMarketCodeTicketToCodeResponse: 包含 code、application_id、isv_application_id、activity_name 等字段。

        Notes:
            适用账号：服务号（需申请）。
            官方页面：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_tickettocode.html
            官方 Markdown：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_tickettocode.md
        """
        return await self._arequest(
            "POST",
            "/intp/marketcode/tickettocode",
            inject_access_token=False,
            json=IntpMarketCodeTicketToCodeRequest(
                openid=open_id, code_ticket=code_ticket
            ).to_payload(),
            result_processor=response_parser(IntpMarketCodeTicketToCodeResponse),
        )
