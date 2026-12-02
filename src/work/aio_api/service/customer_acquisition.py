# Generated from src/work/api/service/customer_acquisition.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.service.customer_acquisition import (
    GetBillListBody,
    GetBillListResponse,
)


class CustomerAcquisitionAPI(WorkAPI):
    async def get_bill_list(
        self, **fields: Unpack[GetBillListBody]
    ) -> GetBillListResponse:
        """接口英文名：get_bill_list

        该接口用于获取代支付流水。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetBillListBody]
        :returns: GetBillListResponse 对象，保留微信返回的业务字段。
        :rtype: GetBillListResponse

        https://developer.work.weixin.qq.com/document/path/99602
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/service/customer_acquisition/get_bill_list",
            json=self._checked_body(GetBillListBody, fields),
            credential="suite",
            result_processor=response_parser(GetBillListResponse),
        )
