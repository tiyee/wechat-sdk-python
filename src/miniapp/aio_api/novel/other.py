# Generated from src/miniapp/api/novel/other.py by tools/generate_aio_api.py.
from typing import Any, List

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.novel.other import (
    NovelReaderSetRecmdNovelRequest,
    StatusResponse,
)


class OtherAPI(MiniAppAPI):
    @validate_request
    async def novel_reader_set_recmd_novel(
        self, recmd_type: int, book_id_list: List[Any]
    ) -> StatusResponse:
        """接口英文名：novelReaderSetRecmdNovel

        该接口用于设置小说作品的读后推荐。

        :param recmd_type: 推荐小说的类型：1-android(付费小说) 2-ios(全文免费小说)。
        :type recmd_type: int
        :param book_id_list: 推荐小说的 book_id 数组。
        :type book_id_list: List[Any]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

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
