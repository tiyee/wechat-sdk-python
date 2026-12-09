"""微信支付 V2 资金账单下载接口默认返回 bytes。"""

from pydantic import Field

from ....core.models import CompactDateString
from ._request import V2Request


class DownloadRequest(V2Request):
    bill_date: CompactDateString = Field(description="资金账单日期。")
    account_type: str = Field(min_length=1, description="资金账户类型。")
