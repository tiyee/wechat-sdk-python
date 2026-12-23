# Generated from src/work/api/__init__.py by tools/generate_aio_api.py.
"""Enterprise WeChat API resources."""

from typing import Any, Callable, Optional

import httpx

from ..._transport import _run_sync_io
from ...core.api import BaseWeChatAPI, trusted_download_url
from ...core.responses import ResultT
from .._field_names import wire_body
from .._media import Upload as Upload
from .._media import multipart_media


class WorkAPI(BaseWeChatAPI):
    """企业微信接口共用的请求和响应处理逻辑.

    Attributes:
        BASE_URL: 接口请求的基础地址。
        DOWNLOAD_HOSTS: 允许下载的主机名。
        DOWNLOAD_SUBDOMAINS: 允许下载的子域后缀。
    """

    BASE_URL = "https://qyapi.weixin.qq.com/"
    DOWNLOAD_HOSTS = (
        "work.weixin.qq.com",
        "qyapi.weixin.qq.com",
    )
    DOWNLOAD_SUBDOMAINS = (
        "weixin.qq.com",
        "weiyun.com",
        "qpic.cn",
        "meeting.tencent.com",
        "meeting.qq.com",
    )

    @classmethod
    def _url(cls, path: str) -> httpx.URL:
        """检查相对路径并限制凭据只能发送到企业微信 API 域名.

        Args:
            path (str): 以单个斜杠开头的相对路径。

        Returns:
            httpx.URL: 已校验的请求地址。
        """
        if not isinstance(path, str) or any(ord(c) < 32 or ord(c) == 127 for c in path):
            raise ValueError("Invalid WeCom request path")
        url = super()._url(path)
        if url.copy_with(path="/", query=None) != httpx.URL(WorkAPI.BASE_URL):
            raise ValueError("Unexpected WeCom request origin")
        return url

    async def _arequest(
        self, method, path, *, credential: Optional[str] = "corp", **options
    ):
        """向当前资源所属的微信接口发送请求.

        Args:
            method: HTTP 请求方法。
            path: 接口相对路径。
            credential: 请求所用的凭据类型。
            **options: 本次请求的查询参数、正文、请求头等选项。

        Returns:
            接口响应或处理器返回的业务对象。
        """
        return await super()._arequest(method, path, credential=credential, **options)

    _checked_body = staticmethod(wire_body)

    async def _upload(
        self,
        path: str,
        *,
        media: Upload,
        result_processor: Callable[[Any], ResultT],
        **options,
    ) -> ResultT:
        """上传素材并处理接口响应.

        Args:
            path (str): 接口相对路径。
            media (Upload): 素材文件或可读数据流。
            result_processor (Callable[[Any], ResultT]): 协议校验成功后调用的结果处理器。
            **options: 传递给下层调用的选项。

        Returns:
            ResultT: 处理器转换后的业务结果。
        """
        return await self._arequest(
            "POST",
            path,
            **await _run_sync_io(multipart_media, media),
            result_processor=result_processor,
            **options,
        )

    def _validate_download_url(self, value: object) -> None:
        """检查企业微信返回的下载地址.

        Args:
            value (object): 待校验的下载链接。
        """
        if value not in (None, "") and not trusted_download_url(
            value, self.DOWNLOAD_HOSTS, self.DOWNLOAD_SUBDOMAINS
        ):
            raise self.client.system_error(
                "Unexpected WeCom download URL", client=self.client
            )

    def _downloads(
        self, parser: Callable[[object], ResultT], *keys: str
    ) -> Callable[[object], ResultT]:
        """包装解析器以校验结果中的下载地址.

        Args:
            parser (Callable[[object], ResultT]): 解析原始数据的函数。
            *keys (str): 待检查的字段名。

        Returns:
            Callable[[object], ResultT]: 校验下载地址后的结果处理器。
        """

        def validate(value):
            """递归检查结果中的下载链接.

            Args:
                value: 当前字段的值。
            """
            if isinstance(value, list):
                for item in value:
                    validate(item)
            elif isinstance(value, dict):
                for name, item in value.items():
                    if name in keys:
                        self._validate_download_url(item)
                    else:
                        validate(item)

        def process(data: object) -> ResultT:
            """解析响应并校验下载地址.

            Args:
                data (object): 待处理的数据。

            Returns:
                ResultT: 完成地址校验的响应对象。
            """
            validate(data)
            return parser(data)

        return process
