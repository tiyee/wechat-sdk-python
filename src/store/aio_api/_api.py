# Generated from src/store/api/_api.py by tools/generate_aio_api.py.
"""Request encodings shared by WeChat Store resources."""

from contextlib import nullcontext
from typing import TYPE_CHECKING, Any, Callable, Optional, Tuple, Union

from ...core import BaseWeChatAPI
from ...core.api import trusted_download_url
from ...core.request import JSON, BinaryStream, File, open_media
from ...core.responses import (
    ResponseT,
    ResultT,
    response_parser,
)
from ..exceptions import StoreSystemError

if TYPE_CHECKING:
    from ..client import StoreClient as StoreClient

Upload = Union[bytes, File, Tuple[str, Union[bytes, BinaryStream], str]]


class StoreAPI(BaseWeChatAPI["StoreClient"]):
    """微信小店接口共用的请求和响应处理逻辑.

    Attributes:
        BASE_URL: 接口请求的基础地址。
    """

    BASE_URL = "https://api.weixin.qq.com/"

    async def _encryptable_request(
        self,
        method: str,
        path: str,
        *,
        result_processor: Callable[[Any], ResultT],
        **options: Any,
    ) -> ResultT:
        """根据加密配置发送接口请求.

        Args:
            method (str): HTTP 请求方法。
            path (str): 接口相对路径。
            result_processor (Callable[[Any], ResultT]): 协议校验成功后调用的结果处理器。
            **options (Any): 本次请求的查询参数、正文、请求头等选项。

        Returns:
            ResultT: 处理器转换后的业务结果。
        """
        return await self.client._encryptable_request(
            method,
            type(self),
            path,
            asynchronous=True,
            result_processor=result_processor,
            **options,
        )

    async def _upload(
        self,
        path: str,
        field: str,
        upload: Upload,
        *,
        params: Optional[JSON] = None,
        data: Optional[JSON] = None,
        result_processor: Callable[[JSON], ResultT],
    ) -> ResultT:
        """上传素材并处理接口响应.

        Args:
            path (str): 接口相对路径。
            field (str): 目标字段名。
            upload (Upload): 上传的文件数据。
            params (Optional[JSON]): URL 查询参数。
            data (Optional[JSON]): 待处理的数据。
            result_processor (Callable[[JSON], ResultT]): 协议校验成功后调用的结果处理器。

        Returns:
            ResultT: 处理器转换后的业务结果。
        """
        source = (
            nullcontext(upload)
            if isinstance(upload, (tuple, bytes))
            else open_media(upload)
        )
        with source as stream:
            return await self._arequest(
                "POST",
                path,
                params=params,
                files={field: stream},
                data=data,
                result_processor=result_processor,
            )

    def _download_response_parser(
        self,
        model: type[ResponseT],
        host: str,
        *url_path: str,
        subdomains: bool = False,
    ) -> Callable[[JSON], ResponseT]:
        """构造检查下载地址的响应解析器.

        Args:
            model (type[ResponseT]): 校验数据的模型。
            host (str): 目标主机名。
            *url_path (str): 参与签名的 URL 路径。
            subdomains (bool): 允许的子域范围。

        Returns:
            Callable[[JSON], ResponseT]: 校验下载地址并构造响应模型的函数。
        """
        parse = response_parser(model)

        def process(data: JSON) -> ResponseT:
            """解析响应并校验下载地址.

            Args:
                data (JSON): 待处理的数据。

            Returns:
                ResponseT: 完成地址校验的响应对象。
            """
            value: object = data
            for key in url_path:
                value = value.get(key) if isinstance(value, dict) else None
            self._check_download_url(value, host, subdomains=subdomains)
            return parse(data)

        return process

    def _check_download_url(
        self, value: object, host: str, *, subdomains: bool = False
    ) -> None:
        """检查下载地址的协议和域名.

        Args:
            value (object): 微信返回的下载链接。
            host (str): 目标主机名。
            subdomains (bool): 允许的子域范围。
        """
        if trusted_download_url(value, (host,), (host,) if subdomains else ()):
            return
        raise StoreSystemError(
            "Unexpected WeChat Store download URL", client=self.client
        )
