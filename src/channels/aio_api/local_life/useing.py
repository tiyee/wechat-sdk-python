# Generated from src/channels/api/local_life/useing.py by tools/generate_aio_api.py.
"""视频号本地生活核销接口."""

from typing import List, Optional

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.local_life.useing import (
    ConsumeVoucherRequest,
    ConsumeVoucherResponse,
    FindVoucherRequest,
    FindVoucherResponse,
    GetVoucherRequest,
    GetVoucherResponse,
)
from .._api import ChannelsAPI


class UseingAPI(ChannelsAPI):
    """视频号本地生活核销接口."""

    @validate_request
    async def get_voucher(
        self,
        *,
        encrypted_code: Optional[str] = None,
        code: Optional[str] = None,
        sku_id: Optional[str] = None,
    ) -> GetVoucherResponse:
        """接口英文名：getvoucher.

        该接口用于查询用户的团购优惠详情。

        Args:
            encrypted_code (Optional[str]): 用户订单详情页展示的二维码，需要进行URL解码。
            code (Optional[str]): 用户的券code，查询用户的券接口返回的code。
            sku_id (Optional[str]): 使用encrypted_code查询时，不用传sku_id。

        Returns:
            GetVoucherResponse: voucher 表示用户券详情。

        Notes:
            https://developers.weixin.qq.com/doc/channels/api/locallife/useing/api_getvoucher.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/voucher/get",
            json=GetVoucherRequest(
                encrypted_code=encrypted_code, code=code, sku_id=sku_id
            ).to_payload(),
            result_processor=response_parser(GetVoucherResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def find_voucher(
        self,
        *,
        open_id: str,
        page_size: int,
        page_ctx: str,
        status: Optional[int] = None,
    ) -> FindVoucherResponse:
        """接口英文名：findvoucher.

        该接口用于查询用户的团购优惠列表。

        Args:
            open_id (str): 用户openid。
            page_size (int): 页大小值限制: 1 ≤ value ≤ 50。
            page_ctx (str): 翻页上下文，第一次请求填空，后续请求值为上次请求的返回。
            status (Optional[int]): 不填代表查所有券。

        Returns:
            FindVoucherResponse: 包含 open_id、voucher_list、page_ctx。

        Notes:
            https://developers.weixin.qq.com/doc/channels/api/locallife/useing/api_findvoucher.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/voucher/get_list",
            json=FindVoucherRequest(
                openid=open_id, status=status, page_size=page_size, page_ctx=page_ctx
            ).to_payload(),
            result_processor=response_parser(FindVoucherResponse),
        )

    @validate_request
    async def consume_voucher(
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
    ) -> ConsumeVoucherResponse:
        """接口英文名：consumevoucher.

        该接口用于核销用户的团购优惠。

        Args:
            consume_request_no (str): 核销操作幂等串，商户自定义，请保证在小店下唯一 size最长128字节。
            consume_channel (int): 核销渠道。
            encrypted_codes (Optional[List[str]]): 用户订单详情页跳转商家上小程序时可以从path上获取。
            codes (Optional[List[str]]): 用户的券code，用户订单详情页面的二维码扫码后获得，查询用户的团购优惠详情接口返回的code。
            sku_id (Optional[str]): 如果不是使用encrypted_code核销，sku_id必传。
            consume_store_name (Optional[str]): 如果需要在C端展示券的核销门店名称，可以选填（仅作为展示）size最长128字节。
            out_store_id (Optional[str]): 核销门店id，商家自定义的门店id（仅作为商家门店标记）。
            reserve_no (Optional[str]): 如果商家在预约白名单内，且商品开启了预约，则一定要先预约才能核销。

        Returns:
            ConsumeVoucherResponse: 包含 voucher_list、fail_voucher_list。

        Notes:
            核销结果不明时先查询券状态，需要重试时沿用原 consume_request_no。

            https://developers.weixin.qq.com/doc/channels/api/locallife/useing/api_consumevoucher.md
        """
        return await self._arequest(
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
            result_processor=response_parser(ConsumeVoucherResponse),
        )
