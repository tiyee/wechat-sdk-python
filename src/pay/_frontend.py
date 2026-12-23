"""Query encoding and payment score launches shared by V2 and V3."""

from typing import Mapping
from urllib.parse import quote, urlencode

from .launch_types import ScoreParams


def _query(values: Mapping[str, object]) -> str:
    """将业务字段编码为 URL 查询字符串.

    Args:
        values (Mapping[str, object]): 待处理的字段值。

    Returns:
        str: 编码后的查询字符串。
    """
    return urlencode(values, quote_via=quote)


def _score_view(
    channel: str, business_type: str, path: str, values: dict[str, str]
) -> ScoreParams:
    """构造指定渠道的支付分跳转参数.

    Args:
        channel (str): 业务渠道。
        business_type (str): 业务类型。
        path (str): 接口相对路径。
        values (dict[str, str]): 待处理的字段值。

    Returns:
        ScoreParams: 适用于所选渠道的支付分参数。
    """
    if channel == "miniapp":
        return {"businessType": business_type, "extraData": values}
    if channel == "miniapp_legacy":
        return {"appId": "wxd8f3793ea3b935b8", "path": path, "extraData": values}
    if channel not in {"jsapi", "app"}:
        raise ValueError("Unknown payment score channel")
    if channel == "jsapi":
        return {"businessType": business_type, "queryString": _query(values)}
    return {"businessType": business_type, "query": _query(values)}
