"""Encoding shared by WeChat Pay resource methods.

Attributes:
    JSON: 微信接口的 JSON 对象类型。
"""

import json
from typing import TYPE_CHECKING, Any, Dict, Optional
from urllib.parse import quote

import httpx

from ..core.api import ApiClientT, BaseWeChatAPI, trusted_download_url

if TYPE_CHECKING:
    from .client import PayV3Client

JSON = Dict[str, Any]


class MerchantAPI(BaseWeChatAPI[ApiClientT]):
    """定义微信支付商户接口的请求域名.

    Attributes:
        BASE_URL: 接口请求的基础地址。
    """

    BASE_URL = "https://api.mch.weixin.qq.com/"


class PayResource(MerchantAPI["PayV3Client"]):
    """绑定微信支付V3客户端并校验下载地址.

    Attributes:
        DOWNLOAD_HOSTS: 允许下载的主机名。
    """

    DOWNLOAD_HOSTS = {"api.mch.weixin.qq.com", "api2.mch.weixin.qq.com"}

    def __init__(self, client: "PayV3Client") -> None:
        """将当前接口资源绑定到客户端.

        Args:
            client ('PayV3Client'): 当前商户的 PayV3Client 实例。

        Raises:
            TypeError: 客户端类型与支付接口版本不匹配。
        """
        from .client import PayV3Client

        if not isinstance(client, PayV3Client):
            raise TypeError(
                f"{type(self).__name__} requires PayV3Client, got {type(client).__name__}"
            )
        super().__init__(client)

    @classmethod
    def _download_url(cls, download_url: str) -> httpx.URL:
        """校验并解析微信支付下载地址.

        Args:
            download_url (str): 微信返回的下载地址。

        Returns:
            httpx.URL: 允许访问的下载地址。
        """
        if not trusted_download_url(download_url, cls.DOWNLOAD_HOSTS):
            raise ValueError("Expected an official HTTPS WeChat Pay download URL")
        return httpx.URL(download_url)


def fields(**values: Any) -> JSON:
    """筛选需提交的业务字段.

    Args:
        **values (Any): 待处理的字段值。

    Returns:
        JSON: 需要提交的字段字典。
    """
    return {key: value for key, value in values.items() if value is not None}


def query(**values: Any) -> JSON:
    """构造支付接口的查询参数.

    Args:
        **values (Any): 待处理的字段值。

    Returns:
        JSON: 按接口要求编码的查询参数。
    """
    return {
        key: json.dumps(value, ensure_ascii=False, separators=(",", ":"))
        if isinstance(value, (dict, list))
        else value
        for key, value in fields(**values).items()
    }


def segment(value: object) -> str:
    """校验并编码 URL 路径片段.

    Args:
        value (object): 要拼接到支付接口路径中的标识。

    Returns:
        str: 可安全拼接到请求地址的路径片段。
    """
    if value is None or not str(value).strip() or str(value) in {".", ".."}:
        raise ValueError("Expected a nonempty resource identifier")
    return quote(str(value), safe="")


def one_id(**identifiers: Optional[str]) -> JSON:
    """从候选字段中选择唯一的有效标识.

    Args:
        **identifiers (Optional[str]): 可选标识符及其取值。

    Returns:
        JSON: 仅包含所选标识的字典。
    """
    selected = fields(**identifiers)
    if len(selected) != 1 or not all(
        isinstance(value, str) and value.strip() for value in selected.values()
    ):
        raise ValueError(
            f"Supply exactly one nonempty identifier from {', '.join(identifiers)}"
        )
    return selected
