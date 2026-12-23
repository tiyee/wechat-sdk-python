"""微信支付 V2 交易账单下载接口默认返回 bytes."""

from pydantic import Field

from ....core.models import CompactDateString
from ._request import V2Request


class DownloadRequest(V2Request):
    """下载交易账单的请求参数.

    Attributes:
        bill_date: 对账单日期。
    """

    bill_date: CompactDateString = Field(description="对账单日期。")
