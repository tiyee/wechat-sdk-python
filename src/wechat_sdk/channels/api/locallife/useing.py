from typing import List, Optional

from wechat_sdk.channels.api._api import ChannelsAPI
from wechat_sdk.channels.models.locallife.useing import (
    ConsumeVoucherRequest,
    ConsumeVoucherResponse,
    FindVoucherRequest,
    FindVoucherResponse,
    GetVoucherRequest,
    GetVoucherResponse,
)
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
)


class UseingAPI(ChannelsAPI):
    @validate_request
    def getvoucher(
        self,
        *,
        encrypted_code: Optional[str] = None,
        code: Optional[str] = None,
        sku_id: Optional[str] = None,
    ) -> AccountResponse[GetVoucherResponse]:
        """接口英文名：getvoucher

        该接口用于查询用户的团购优惠详情。

        :param encrypted_code: 用户订单详情页展示的二维码，需要进行URL解码。
        :type encrypted_code: Optional[str]
        :param code: 用户的券code，查询用户的券接口返回的code。
        :type code: Optional[str]
        :param sku_id: 使用encrypted_code查询时，不用传sku_id。
        :type sku_id: Optional[str]
        :returns: GetVoucherResponse 对象中的 voucher 表示用户券详情。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetVoucherResponse]

        https://developers.weixin.qq.com/doc/channels/api/locallife/useing/api_getvoucher.md
        """
        return self._request(
            "POST",
            "/channels/ec/voucher/get",
            json=GetVoucherRequest(
                encrypted_code=encrypted_code, code=code, sku_id=sku_id
            ).to_payload(),
            result_processor=account_response_parser(GetVoucherResponse),
        )

    @validate_request
    def findvoucher(
        self,
        *,
        openid: str,
        page_size: int,
        page_ctx: str,
        status: Optional[int] = None,
    ) -> AccountResponse[FindVoucherResponse]:
        """接口英文名：findvoucher

        该接口用于查询用户的团购优惠列表。

        :param openid: 用户openid。
        :type openid: str
        :param page_size: 页大小值限制: 1 ≤ value ≤ 50。
        :type page_size: int
        :param page_ctx: 翻页上下文，第一次请求填空，后续请求值为上次请求的返回。
        :type page_ctx: str
        :param status: 不填代表查所有券。
        :type status: Optional[int]
        :returns: FindVoucherResponse 对象，包含 openid、voucher_list、page_ctx。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[FindVoucherResponse]

        https://developers.weixin.qq.com/doc/channels/api/locallife/useing/api_findvoucher.md
        """
        return self._request(
            "POST",
            "/channels/ec/voucher/get_list",
            json=FindVoucherRequest(
                openid=openid, status=status, page_size=page_size, page_ctx=page_ctx
            ).to_payload(),
            result_processor=account_response_parser(FindVoucherResponse),
        )

    @validate_request
    def consumevoucher(
        self,
        *,
        consume_request_no: str,
        consume_channel: int,
        encrypted_codes: Optional[List[str]] = None,
        codes: Optional[List[str]] = None,
        sku_id: Optional[str] = None,
        consume_store_name: Optional[str] = None,
        out_store_id: Optional[str] = None,
        reserve_no: Optional[str] = None,
    ) -> AccountResponse[ConsumeVoucherResponse]:
        """接口英文名：consumevoucher

        该接口用于核销用户的团购优惠。

        :param consume_request_no: 核销操作幂等串，商户自定义，请保证在小店下唯一 size最长128字节。
        :type consume_request_no: str
        :param consume_channel: 核销渠道。
        :type consume_channel: int
        :param encrypted_codes: 用户订单详情页跳转商家上小程序时可以从path上获取。
        :type encrypted_codes: Optional[List[str]]
        :param codes: 用户的券code，用户订单详情页面的二维码扫码后获得，查询用户的团购优惠详情接口返回的code。
        :type codes: Optional[List[str]]
        :param sku_id: 如果不是使用encrypted_code核销，sku_id必传。
        :type sku_id: Optional[str]
        :param consume_store_name: 如果需要在C端展示券的核销门店名称，可以选填（仅作为展示）size最长128字节。
        :type consume_store_name: Optional[str]
        :param out_store_id: 核销门店id，商家自定义的门店id（仅作为商家门店标记）。
        :type out_store_id: Optional[str]
        :param reserve_no: 如果商家在预约白名单内，且商品开启了预约，则一定要先预约才能核销。
        :type reserve_no: Optional[str]
        :returns: ConsumeVoucherResponse 对象，包含 voucher_list、fail_voucher_list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ConsumeVoucherResponse]

        核销结果不明时先查询券状态，需要重试时沿用原 consume_request_no。

        https://developers.weixin.qq.com/doc/channels/api/locallife/useing/api_consumevoucher.md
        """
        return self._request(
            "POST",
            "/channels/ec/voucher/consume",
            json=ConsumeVoucherRequest(
                consume_request_no=consume_request_no,
                encrypted_codes=encrypted_codes,
                codes=codes,
                sku_id=sku_id,
                consume_store_name=consume_store_name,
                consume_channel=consume_channel,
                out_store_id=out_store_id,
                reserve_no=reserve_no,
            ).to_payload(),
            result_processor=account_response_parser(ConsumeVoucherResponse),
        )
