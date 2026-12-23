# Generated from src/miniapp/api/novel/other.py by tools/generate_aio_api.py.
"""小程序小说辅助服务接口."""

from typing import Any, List

from ....core.request import validate_request
from ....core.responses import response_parser
from ...models.novel.other import (
    NovelReaderSetRecmdNovelRequest,
    StatusResponse,
)
from .._base import MiniAppAPI


class OtherAPI(MiniAppAPI):
    """小程序小说辅助服务接口."""

    @validate_request
    async def novel_reader_set_recmd_novel(
        self, recmd_type: int, book_id_list: List[Any]
    ) -> StatusResponse:
        """接口英文名：novelReaderSetRecmdNovel.

        该接口用于设置小说作品的读后推荐。

        Args:
            recmd_type (int): 推荐小说的类型：1-android(付费小说) 2-ios(全文免费小说)。
            book_id_list (List[Any]): 推荐小说的 book_id 数组。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/other/api_novelreadersetrecmdnovel.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/other/api_novelreadersetrecmdnovel.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/novelreader/setrecmdnovel",
            json=NovelReaderSetRecmdNovelRequest(
                recmd_type=recmd_type, book_id_list=book_id_list
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
