# Generated from src/channels/api/local_life/voucher.py by tools/generate_aio_api.py.
"""视频号本地生活券管理接口."""

from typing import List

from ....core.request import validate_request
from ....core.responses import response_parser
from ...models.local_life.voucher import (
    StatusResponse,
    UpdateStockRequest,
    UploadVoucherCodeRequest,
    UploadVoucherCodeResponse,
)
from .._api import ChannelsAPI


class VoucherAPI(ChannelsAPI):
    """视频号本地生活券管理接口."""

    @validate_request
    async def upload_voucher_code(
        self, *, product_id: str, sku_id: str, codes: List[str]
    ) -> UploadVoucherCodeResponse:
        """接口英文名：uploadvouchercode.

        该接口用于上传商家为指定团购优惠 SKU 预存的券码。

        Args:
            product_id (str): 通过本地生活api或页面创建的商品id。
            sku_id (str): 创建的商品时返回的sku_id。
            codes (List[str]): 商户上传的券code列表。

        Returns:
            UploadVoucherCodeResponse: 包含 product_id、total_count、success_count、success_codes 等字段。

        Notes:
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
        """接口英文名：updatestock.

        该接口用于增加、减少或设置团购优惠 SKU 的库存。

        Args:
            product_id (str): 内部商品 ID。
            sku_id (str): 内部 sku_id。
            diff_type (int): 修改类型。 1=增加，2=减少，3=设置。 建议使用 1 或 2 ，不建议使用 3 ，因为使用 3 在高并发场景可能会出现预期外表现。
            num (int): 增加、减少或者设置的库存值。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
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
