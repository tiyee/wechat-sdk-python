# Generated from src/official_account/base_api.py by tools/generate_aio_api.py.
"""Shared upload and image requests for official account APIs."""

from pathlib import Path
from typing import BinaryIO, Callable, Optional

from ...core import BaseWeChatAPI
from ...core.request import JSON, File, fields, open_media
from ...core.responses import ResultT


def _read_bounded(stream: BinaryIO, maximum: int, message: str) -> bytes:
    """按字节上限读取文件内容.

    Args:
        stream (BinaryIO): 可读二进制流。
        maximum (int): 允许的最大值。
        message (str): 消息内容。

    Returns:
        bytes: 未超过大小限制的文件内容。
    """
    content = bytearray()
    while len(content) <= maximum:
        chunk = stream.read(maximum + 1 - len(content))
        if not chunk:
            return bytes(content)
        content.extend(chunk)
    raise ValueError(message)


class OfficialAccountAPI(BaseWeChatAPI):
    """公众号接口共用的请求和响应处理逻辑."""

    async def _upload(
        self,
        path: str,
        field: str,
        media: File,
        *,
        params: JSON,
        data: Optional[JSON] = None,
        maximum_bytes: Optional[int] = None,
        result_processor: Callable[[JSON], ResultT],
    ) -> ResultT:
        """上传素材并处理接口响应.

        Args:
            path (str): 接口相对路径。
            field (str): 目标字段名。
            media (File): 素材文件或可读数据流。
            params (JSON): URL 查询参数。
            data (Optional[JSON]): 待处理的数据。
            maximum_bytes (Optional[int]): 允许的最大字节数。
            result_processor (Callable[[JSON], ResultT]): 协议校验成功后调用的结果处理器。

        Returns:
            ResultT: 处理器转换后的业务结果。
        """
        with open_media(media) as stream:
            file = stream
            if maximum_bytes is not None:
                # 与 multipart 编码器一致，可定位的流从头读取。
                try:
                    stream.seek(0)
                except (AttributeError, OSError):
                    pass
                content = _read_bounded(
                    stream, maximum_bytes, f"上传文件不能超过 {maximum_bytes} 字节"
                )
                name = getattr(stream, "name", None)
                file = (Path(name).name if isinstance(name, str) else "upload", content)
            return await self._arequest(
                "POST",
                path,
                params=params,
                files={field: file},
                data=data,
                result_processor=result_processor,
            )

    async def _upload_article_image(
        self, media: File, *, result_processor: Callable[[JSON], ResultT]
    ) -> ResultT:
        """上传图文消息中的图片.

        Args:
            media (File): 素材文件或可读数据流。
            result_processor (Callable[[JSON], ResultT]): 协议校验成功后调用的结果处理器。

        Returns:
            ResultT: 处理器转换后的业务结果。
        """
        with open_media(media) as stream:
            content = _read_bounded(
                stream, 1024 * 1024 - 1, "Article images must be smaller than 1 MiB"
            )
            if content.startswith(b"\xff\xd8\xff"):
                extension = "jpg"
            elif content.startswith(b"\x89PNG\r\n\x1a\n"):
                extension = "png"
            else:
                raise ValueError("Article images must be JPEG or PNG")
            name = getattr(stream, "name", None)
            filename = (
                Path(name).name if isinstance(name, str) else f"image.{extension}"
            )
            mime = "image/jpeg" if extension == "jpg" else "image/png"
            return await self._arequest(
                "POST",
                "/cgi-bin/media/uploadimg",
                files={"media": (filename, content, mime)},
                result_processor=result_processor,
            )

    async def _image_request(
        self,
        path: str,
        img: Optional[File],
        *,
        params: JSON,
        ratios: Optional[str] = None,
        result_processor: Callable[[JSON], ResultT],
    ) -> ResultT:
        """发送图片处理请求.

        Args:
            path (str): 接口相对路径。
            img (Optional[File]): 图片内容。
            params (JSON): URL 查询参数。
            ratios (Optional[str]): 图片裁剪比例。
            result_processor (Callable[[JSON], ResultT]): 协议校验成功后调用的结果处理器。

        Returns:
            ResultT: 处理器转换后的业务结果。
        """
        if img is None and params.get("img_url") is None:
            raise ValueError("Supply either img or img_url")
        if img is not None:
            return await self._upload(
                path,
                "img",
                img,
                params=params,
                data=fields(ratios=ratios),
                result_processor=result_processor,
            )
        # A filename of None creates a multipart text field, like curl -F.
        files = {"ratios": (None, ratios)} if ratios is not None else None
        return await self._arequest(
            "POST",
            path,
            params=params,
            files=files,
            result_processor=result_processor,
        )
