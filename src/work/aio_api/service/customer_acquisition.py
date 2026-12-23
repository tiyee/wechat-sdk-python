# Generated from src/work/api/service/customer_acquisition.py by tools/generate_aio_api.py.
"""企业微信服务商获客助手接口."""

from typing_extensions import Unpack

from ....core.responses import response_parser
from ...models.service.customer_acquisition import (
    GetBillListBody,
    GetBillListResponse,
)
from .. import WorkAPI


class CustomerAcquisitionAPI(WorkAPI):
    """企业微信服务商获客助手接口."""

    async def get_bill_list(
        self, **fields: Unpack[GetBillListBody]
    ) -> GetBillListResponse:
        """接口英文名：get_bill_list.

        该接口用于获取代支付流水。

        Args:
            **fields (Unpack[GetBillListBody]): 必填参数为 begin_time、end_time、auth_corp_id。按 GetBillListBody 的 Python 字段名传参，嵌套字典使用微信协议字段名。

        Returns:
            GetBillListResponse: 包含 next_cursor、bill_list。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99602
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/customer_acquisition/get_bill_list",
            json=self._checked_body(GetBillListBody, fields),
            credential="suite",
            result_processor=response_parser(GetBillListResponse),
        )
