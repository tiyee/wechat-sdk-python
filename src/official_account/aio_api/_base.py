# Generated from src/official_account/base_api.py by tools/generate_aio_api.py.
"""Shared upload and image requests for official account APIs."""

from pathlib import Path
from typing import BinaryIO, Callable, Optional

from ...core import BaseWeChatAPI
from ...core.request import JSON, File, fields, open_media
from ...core.responses import ResultT


def _read_bounded(stream: BinaryIO, maximum: int, message: str) -> bytes:
    content = bytearray()
    while len(content) <= maximum:
        chunk = stream.read(maximum + 1 - len(content))
        if not chunk:
            return bytes(content)
        content.extend(chunk)
    raise ValueError(message)


class OfficialAccountAPI(BaseWeChatAPI):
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
