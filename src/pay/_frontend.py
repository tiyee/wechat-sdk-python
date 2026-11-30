"""Query encoding and payment score launches shared by V2 and V3."""

from typing import Mapping
from urllib.parse import quote, urlencode

from .launch_types import ScoreParams


def _query(values: Mapping[str, object]) -> str:
    return urlencode(values, quote_via=quote)


def _score_view(
    channel: str, business_type: str, path: str, values: dict[str, str]
) -> ScoreParams:
    if channel == "miniapp":
        return {"businessType": business_type, "extraData": values}
    if channel == "miniapp_legacy":
        return {"appId": "wxd8f3793ea3b935b8", "path": path, "extraData": values}
    if channel not in {"jsapi", "app"}:
        raise ValueError("Unknown payment score channel")
    if channel == "jsapi":
        return {"businessType": business_type, "queryString": _query(values)}
    return {"businessType": business_type, "query": _query(values)}
