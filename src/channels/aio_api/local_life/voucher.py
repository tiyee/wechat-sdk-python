# Generated from src/channels/api/local_life/voucher.py by tools/generate_aio_api.py.
from typing import List

from wechat_sdk.channels.aio_api._api import ChannelsAPI
from wechat_sdk.channels.models.local_life.voucher import (
    StatusResponse,
    UpdateStockRequest,
    UploadVoucherCodeRequest,
    UploadVoucherCodeResponse,
)
from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser


class VoucherAPI(ChannelsAPI):
    @validate_request
    async def upload_voucher_code(
        self, *, product_id: str, sku_id: str, codes: List[str]
    ) -> UploadVoucherCodeResponse:
        """接口英文名：uploadvouchercode

        该接口用于上传商家为指定团购优惠 SKU 预存的券码。

        :param product_id: 通过本地生活api或页面创建的商品id。
        :type product_id: str
        :param sku_id: 创建的商品时返回的sku_id。
        :type sku_id: str
        :param codes: 商户上传的券code列表。
        :type codes: List[str]
        :returns: UploadVoucherCodeResponse 对象，包含 product_id、total_count、success_count、success_codes 等字段。
        :rtype: UploadVoucherCodeResponse

        https://developers.weixin.qq.com/doc/channels/api/locallife/voucher/api_uploadvouchercode.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/voucher/codes/upload",
            json=UploadVoucherCodeRequest(
                product_id=product_id, sku_id=sku_id, codes=codes
            ).to_payload(),
            result_processor=response_parser(UploadVoucherCodeResponse),
        )

    @validate_request
    async def update_stock(
        self, *, product_id: str, sku_id: str, diff_type: int, num: int
    ) -> StatusResponse:
        """接口英文名：updatestock

        该接口用于增加、减少或设置团购优惠 SKU 的库存。

        :param product_id: 内部商品 ID。
        :type product_id: str
        :param sku_id: 内部 sku_id。
        :type sku_id: str
        :param diff_type: 修改类型。 1=增加，2=减少，3=设置。 建议使用 1 或 2 ，不建议使用 3 ，因为使用 3 在高并发场景可能会出现预期外表现。
        :type diff_type: int
        :param num: 增加、减少或者设置的库存值。
        :type num: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/channels/api/locallife/voucher/api_updatestock.md
        """
        return await self._arequest(
            "POST",
            "/channels/ec/product/stock/update",
            json=UpdateStockRequest(
                product_id=product_id, sku_id=sku_id, diff_type=diff_type, num=num
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
