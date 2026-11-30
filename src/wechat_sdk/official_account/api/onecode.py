"""微信公众号 onecode 接口。"""

from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.official_account.models.onecode import (
    IntpMarketCodeApplyCodeDownLoadRequest,
    IntpMarketCodeApplyCodeDownLoadResponse,
    IntpMarketCodeApplyCodeQueryRequest,
    IntpMarketCodeApplyCodeQueryResponse,
    IntpMarketCodeApplyCodeRequest,
    IntpMarketCodeApplyCodeResponse,
    IntpMarketCodeCodeActiveQueryRequest,
    IntpMarketCodeCodeActiveQueryResponse,
    IntpMarketcodeCodeactiveRequest,
    IntpMarketCodeTickettocodeRequest,
    IntpMarketCodeTickettocodeResponse,
    StatusResponse,
)

from ..base_api import OfficialAccountAPI


class OneCodeAPI(OfficialAccountAPI):
    @validate_request
    def intp_marketcode_applycode(
        self, code_count: int, isv_application_id: str
    ) -> AccountResponse[IntpMarketCodeApplyCodeResponse]:
        """接口英文名：intp_marketcode_applycode

        该接口用于批量申请指定数量的一物一码营销二维码。

        :param code_count: 申请码的数量，≥10000，≤20000000，10000的整数倍。
        :type code_count: int
        :param isv_application_id: 外部单号，相同isv_application_id视为同一申请单。
        :type isv_application_id: str
        :returns: IntpMarketCodeApplyCodeResponse 对象中的 application_id 表示申请单号。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[IntpMarketCodeApplyCodeResponse]

        适用账号：服务号（需申请）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_applycode.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_applycode.md
        """
        return self._request(
            "POST",
            "/intp/marketcode/applycode",
            json=IntpMarketCodeApplyCodeRequest(
                code_count=code_count, isv_application_id=isv_application_id
            ).to_payload(),
            result_processor=account_response_parser(IntpMarketCodeApplyCodeResponse),
        )

    @validate_request
    def intp_marketcode_applycodedownload(
        self, application_id: int, code_start: int, code_end: int
    ) -> AccountResponse[IntpMarketCodeApplyCodeDownLoadResponse]:
        """接口英文名：intp_marketcode_applycodedownload

        该接口用于按申请单和码号区间下载已生成的营销二维码包。

        :param application_id: 申请单号。
        :type application_id: int
        :param code_start: 开始位置，来自查询二维码申请接口。
        :type code_start: int
        :param code_end: 结束位置，来自查询二维码申请接口。
        :type code_end: int
        :returns: IntpMarketCodeApplyCodeDownLoadResponse 对象中的 buffer 表示文件buffer，需要先base64 decode，再做解密操作（解密参见3.1）。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[IntpMarketCodeApplyCodeDownLoadResponse]

        适用账号：服务号（需申请）。
        申请单状态为 FINISH 后按区间下载，返回模型保留原始 buffer。
        官方页面：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_applycodedownload.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_applycodedownload.md
        """
        return self._request(
            "POST",
            "/intp/marketcode/applycodedownload",
            json=IntpMarketCodeApplyCodeDownLoadRequest(
                application_id=application_id, code_start=code_start, code_end=code_end
            ).to_payload(),
            result_processor=account_response_parser(
                IntpMarketCodeApplyCodeDownLoadResponse
            ),
        )

    @validate_request
    def intp_marketcode_applycodequery(
        self,
        *,
        application_id: Optional[int] = None,
        isv_application_id: Optional[str] = None,
    ) -> AccountResponse[IntpMarketCodeApplyCodeQueryResponse]:
        """接口英文名：intp_marketcode_applycodequery

        该接口用于查询营销二维码申请单的状态和详情。

        :param application_id: 申请单号。
        :type application_id: Optional[int]
        :param isv_application_id: 外部单号，相同isv_application_id视为同一申请单。
        :type isv_application_id: Optional[str]
        :returns: IntpMarketCodeApplyCodeQueryResponse 对象，包含 status、application_id、isv_application_id、code_generate_list 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[IntpMarketCodeApplyCodeQueryResponse]

        适用账号：服务号（需申请）。
        按申请单号 application_id 或外部单号 isv_application_id 查询。
        官方页面：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_applycodequery.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_applycodequery.md
        """
        return self._request(
            "POST",
            "/intp/marketcode/applycodequery",
            json=IntpMarketCodeApplyCodeQueryRequest(
                application_id=application_id, isv_application_id=isv_application_id
            ).to_payload(),
            result_processor=account_response_parser(
                IntpMarketCodeApplyCodeQueryResponse
            ),
        )

    @validate_request
    def intp_marketcode_codeactive(
        self,
        application_id: int,
        activity_name: str,
        product_brand: str,
        product_title: str,
        product_code: str,
        wxa_appid: str,
        wxa_path: str,
        code_start: int,
        code_end: int,
        *,
        wxa_type: Optional[int] = 0,
    ) -> StatusResponse:
        """接口英文名：intp_marketcode_codeactive

        该接口用于为指定码号区间的营销二维码绑定活动信息并激活。

        :param application_id: 申请单号。
        :type application_id: int
        :param activity_name: 活动名称,数据分析活动区分依据，请规范命名。
        :type activity_name: str
        :param product_brand: 商品品牌,数据分析品牌区分依据，请规范命名。
        :type product_brand: str
        :param product_title: 商品标题,数据分析商品区分依据，请规范命名。
        :type product_title: str
        :param product_code: 商品条码,EAN商品条码，请规范填写。
        :type product_code: str
        :param wxa_appid: 小程序的appid,扫码跳转小程序的appid。
        :type wxa_appid: str
        :param wxa_path: 小程序的path,扫码跳转小程序的path。
        :type wxa_path: str
        :param code_start: 激活码段的起始位,如0（包含该值）。
        :type code_start: int
        :param code_end: 激活码段的结束位,如9999（包含该值）。
        :type code_end: int
        :param wxa_type: 小程序版本,默认为0正式版，开发版为1，体验版为2。
        :type wxa_type: Optional[int]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：服务号（需申请）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_codeactive.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_codeactive.md
        """
        return self._request(
            "POST",
            "/intp/marketcode/codeactive",
            json=IntpMarketcodeCodeactiveRequest(
                application_id=application_id,
                activity_name=activity_name,
                product_brand=product_brand,
                product_title=product_title,
                product_code=product_code,
                wxa_appid=wxa_appid,
                wxa_path=wxa_path,
                wxa_type=wxa_type,
                code_start=code_start,
                code_end=code_end,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def intp_marketcode_codeactivequery(
        self,
        *,
        application_id: Optional[int] = None,
        code_index: Optional[int] = None,
        code_url: Optional[str] = None,
        code: Optional[str] = None,
    ) -> AccountResponse[IntpMarketCodeCodeActiveQueryResponse]:
        """接口英文名：intp_marketcode_codeactivequery

        该接口用于查询营销二维码的激活状态和关联信息。

        :param application_id: 申请单号。
        :type application_id: Optional[int]
        :param code_index: 该码在批次中的偏移量,传入application_id时必填。
        :type code_index: Optional[int]
        :param code_url: 28位普通码字符,code与code_url二选一。
        :type code_url: Optional[str]
        :param code: 九位的字符串原始码,code与code_url二选一。
        :type code: Optional[str]
        :returns: IntpMarketCodeCodeActiveQueryResponse 对象，包含 code、application_id、isv_application_id、activity_name 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[IntpMarketCodeCodeActiveQueryResponse]

        适用账号：服务号（需申请）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_codeactivequery.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_codeactivequery.md
        """
        return self._request(
            "POST",
            "/intp/marketcode/codeactivequery",
            json=IntpMarketCodeCodeActiveQueryRequest(
                application_id=application_id,
                code_index=code_index,
                code_url=code_url,
                code=code,
            ).to_payload(),
            result_processor=account_response_parser(
                IntpMarketCodeCodeActiveQueryResponse
            ),
        )

    @validate_request
    def intp_marketcode_tickettocode(
        self, openid: str, code_ticket: str
    ) -> AccountResponse[IntpMarketCodeTickettocodeResponse]:
        """接口英文名：intp_marketcode_tickettocode

        该接口用于将用户扫码得到的临时票据兑换为营销码。

        :param openid: 用户的openid。
        :type openid: str
        :param code_ticket: 跳转时带上的code_ticket参数。
        :type code_ticket: str
        :returns: IntpMarketCodeTickettocodeResponse 对象，包含 code、application_id、isv_application_id、activity_name 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[IntpMarketCodeTickettocodeResponse]

        适用账号：服务号（需申请）。
        官方页面：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_tickettocode.html
        官方 Markdown：https://developers.weixin.qq.com/doc/service/api/onecode/api_intp_marketcode_tickettocode.md
        """
        return self._request(
            "POST",
            "/intp/marketcode/tickettocode",
            inject_access_token=False,
            json=IntpMarketCodeTickettocodeRequest(
                openid=openid, code_ticket=code_ticket
            ).to_payload(),
            result_processor=account_response_parser(
                IntpMarketCodeTickettocodeResponse
            ),
        )
