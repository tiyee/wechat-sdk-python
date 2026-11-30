"""Encoding shared by WeChat Pay resource methods."""

import json
from typing import TYPE_CHECKING, Any, Dict, Optional
from urllib.parse import quote

import httpx

from ..core.api import ApiClientT, BaseWeChatAPI, trusted_download_url

if TYPE_CHECKING:
    from .client import PayV3Client

JSON = Dict[str, Any]


class MerchantAPI(BaseWeChatAPI[ApiClientT]):
    BASE_URL = "https://api.mch.weixin.qq.com/"

    def __init__(self, client: ApiClientT) -> None:
        super().__init__(client)
        self._init_children()

    def _init_children(self) -> None:
        """Groups bind their nested resources to the same client."""


class PayResource(MerchantAPI["PayV3Client"]):
    DOWNLOAD_HOSTS = {"api.mch.weixin.qq.com", "api2.mch.weixin.qq.com"}

    def __init__(self, client: "PayV3Client") -> None:
        from .client import PayV3Client

        if not isinstance(client, PayV3Client):
            raise TypeError(
                f"{type(self).__name__} requires PayV3Client, got {type(client).__name__}"
            )
        super().__init__(client)

    @classmethod
    def _download_url(cls, download_url: str) -> httpx.URL:
        if not trusted_download_url(download_url, cls.DOWNLOAD_HOSTS):
            raise ValueError("Expected an official HTTPS WeChat Pay download URL")
        return httpx.URL(download_url)


def fields(**values: Any) -> JSON:
    return {key: value for key, value in values.items() if value is not None}


def query(**values: Any) -> JSON:
    return {
        key: json.dumps(value, ensure_ascii=False, separators=(",", ":"))
        if isinstance(value, (dict, list))
        else value
        for key, value in fields(**values).items()
    }


def segment(value: object) -> str:
    if value is None or not str(value).strip() or str(value) in {".", ".."}:
        raise ValueError("Expected a nonempty resource identifier")
    return quote(str(value), safe="")


def one_id(**identifiers: Optional[str]) -> JSON:
    selected = fields(**identifiers)
    if len(selected) != 1 or not all(
        isinstance(value, str) and value.strip() for value in selected.values()
    ):
        raise ValueError(
            f"Supply exactly one nonempty identifier from {', '.join(identifiers)}"
        )
    return selected
