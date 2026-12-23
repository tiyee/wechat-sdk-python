# Generated from src/miniapp/api/novel/business.py by tools/generate_aio_api.py.
"""小程序小说业务管理接口."""

from typing import Any, List, Optional

from ....core.request import JSON, validate_request
from ....core.responses import response_parser
from ...models.novel.business import (
    AuditBookRequest,
    BatchCreateChapterRequest,
    BatchCreateChapterResponse,
    CreateBookRequest,
    CreateBookResponse,
    CreateChapterRequest,
    CreateChapterResponse,
    DeleteBookRequest,
    DeleteChapterRequest,
    GetBookRequest,
    GetBookResponse,
    GetChapterRequest,
    GetChapterResponse,
    ListBookRequest,
    ListBookResponse,
    ListChapterRequest,
    ListChapterResponse,
    ReorderChapterRequest,
    ReplaceChapterRequest,
    ReplaceChapterResponse,
    StatusResponse,
    UpdateBookRequest,
    UpdateChapterSeqRequest,
)
from .._base import MiniAppAPI


class BusinessAPI(MiniAppAPI):
    """小程序小说业务管理接口."""

    @validate_request
    async def audit_book(self, book_id: str) -> StatusResponse:
        """接口英文名：auditBook.

        该接口用于作品提审。

        Args:
            book_id (str): 作品id。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_auditbook.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_auditbook.md
        """
        return await self._arequest(
            "POST",
            "/wxa/book/auditbook",
            json=AuditBookRequest(book_id=book_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def batch_create_chapter(
        self, book_id: str, chapter_list: List[JSON]
    ) -> BatchCreateChapterResponse:
        """接口英文名：batchCreateChapter.

        该接口用于批量上传章节。

        Args:
            book_id (str): 作品id。
            chapter_list (List[JSON]): 章节信息，单次最多上传 10 章。
                每个元素使用以下字段。

                - chapter_title（str，章节标题）
                - content（str，章节内容）
                - original_id（str，提供方章节主键，可用于去重）
                - seq（数值）
                - custom_info（str，自定义信息）

        Returns:
            BatchCreateChapterResponse: 包含 chapter_id、conflict_original_id_list。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_batchcreatechapter.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_batchcreatechapter.md
        """
        return await self._arequest(
            "POST",
            "/wxa/book/batchcreatechapter",
            json=BatchCreateChapterRequest(
                book_id=book_id, chapter_list=chapter_list
            ).to_payload(),
            result_processor=response_parser(BatchCreateChapterResponse),
        )

    @validate_request
    async def create_book(
        self,
        title: str,
        intro: str,
        cover_media_id: str,
        author: str,
        first_category_id: int,
        second_category_id: int,
        third_category_id: int,
        complete_status: int,
        *,
        original_id: Optional[str] = None,
        chapter_order_method: Optional[int] = None,
        custom_info: Optional[str] = None,
        keyword_list: Optional[List[Any]] = None,
        awesome_paragraph: Optional[str] = None,
    ) -> CreateBookResponse:
        """接口英文名：createBook.

        该接口用于创建作品。

        Args:
            title (str): 作品名，示例值："斗破苍穹"。
            intro (str): 作品简介。
            cover_media_id (str): 封面图 media_id，通过新增临时素材接口上传得到。
            author (str): 作者名。
            first_category_id (int): 一级类型id。
            second_category_id (int): 二级类型id。
            third_category_id (int): 三级类型id。
            complete_status (int): 完结状态，1：连载中，2：已完结。
            original_id (Optional[str]): 提供方作品主键，可用于去重。
            chapter_order_method (Optional[int]): 章节排序方式，0：追加，1：seq 递增。
            custom_info (Optional[str]): 自定义信息。
            keyword_list (Optional[List[Any]]): 题材关键词。
            awesome_paragraph (Optional[str]): 精彩片段。

        Returns:
            CreateBookResponse: book_id 表示作品id。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_createbook.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_createbook.md
        """
        return await self._arequest(
            "POST",
            "/wxa/book/createbook",
            json=CreateBookRequest(
                title=title,
                intro=intro,
                cover_media_id=cover_media_id,
                author=author,
                first_category_id=first_category_id,
                second_category_id=second_category_id,
                third_category_id=third_category_id,
                complete_status=complete_status,
                original_id=original_id,
                chapter_order_method=chapter_order_method,
                custom_info=custom_info,
                keyword_list=keyword_list,
                awesome_paragraph=awesome_paragraph,
            ).to_payload(),
            result_processor=response_parser(CreateBookResponse),
        )

    @validate_request
    async def create_chapter(
        self, book_id: str, chapter: JSON
    ) -> CreateChapterResponse:
        """接口英文名：createChapter.

        该接口用于上传章节。

        Args:
            book_id (str): 作品id。
            chapter (JSON): 章节信息。

                - chapter_title（str，章节标题）
                - content（str，章节内容）
                - original_id（str，提供方章节主键，可用于去重）
                - seq（数值）
                - custom_info（str，自定义信息）

        Returns:
            CreateChapterResponse: chapter_id 表示章节id。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_createchapter.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_createchapter.md
        """
        return await self._arequest(
            "POST",
            "/wxa/book/createchapter",
            json=CreateChapterRequest(book_id=book_id, chapter=chapter).to_payload(),
            result_processor=response_parser(CreateChapterResponse),
        )

    @validate_request
    async def delete_book(self, book_id: str) -> StatusResponse:
        """接口英文名：deleteBook.

        该接口用于删除作品。

        Args:
            book_id (str): 作品id。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_deletebook.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_deletebook.md
        """
        return await self._arequest(
            "POST",
            "/wxa/book/deletebook",
            json=DeleteBookRequest(book_id=book_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def delete_chapter(self, book_id: str, chapter_id: str) -> StatusResponse:
        """接口英文名：deleteChapter.

        该接口用于删除章节。

        Args:
            book_id (str): 作品id。
            chapter_id (str): 章节id。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_deletechapter.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_deletechapter.md
        """
        return await self._arequest(
            "POST",
            "/wxa/book/deletechapter",
            json=DeleteChapterRequest(
                book_id=book_id, chapter_id=chapter_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_book(
        self,
        *,
        book_id: Optional[str] = None,
        need_edited_data: Optional[bool] = None,
        original_id: Optional[str] = None,
    ) -> GetBookResponse:
        """接口英文名：getBook.

        该接口用于获取作品信息。

        Args:
            book_id (Optional[str]): 作品id，与提供方作品主键二选一，优先使用该字段。
            need_edited_data (Optional[bool]): true：编辑版信息，false：发布版信息。
            original_id (Optional[str]): 提供方作品主键，与作品id二选一。

        Returns:
            GetBookResponse: book 表示作品信息。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_getbook.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_getbook.md
        """
        return await self._arequest(
            "POST",
            "/wxa/book/getbook",
            json=GetBookRequest(
                book_id=book_id,
                need_edited_data=need_edited_data,
                original_id=original_id,
            ).to_payload(),
            result_processor=response_parser(GetBookResponse),
        )

    @validate_request
    async def get_chapter(
        self,
        *,
        book_id: Optional[str] = None,
        chapter_id: Optional[str] = None,
        need_edited_data: Optional[bool] = None,
    ) -> GetChapterResponse:
        """接口英文名：getChapter.

        该接口用于获取章节信息。

        Args:
            book_id (Optional[str]): 作品id。
            chapter_id (Optional[str]): 章节id。
            need_edited_data (Optional[bool]): true：编辑版信息，false：发布版信息。

        Returns:
            GetChapterResponse: chapter 表示章节信息。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_getchapter.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_getchapter.md
        """
        return await self._arequest(
            "POST",
            "/wxa/book/getchapter",
            json=GetChapterRequest(
                book_id=book_id,
                chapter_id=chapter_id,
                need_edited_data=need_edited_data,
            ).to_payload(),
            result_processor=response_parser(GetChapterResponse),
        )

    @validate_request
    async def list_book(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        last_id: Optional[int] = None,
        need_edited_data: Optional[bool] = None,
    ) -> ListBookResponse:
        """接口英文名：listBook.

        该接口用于获取作品列表。

        Args:
            limit (Optional[int]): 分页拉取的最大返回结果数。
            offset (Optional[int]): 分页拉取的起始偏移量，默认值：0。offset 和 last_id 二选一，优先使用 last_id。
            last_id (Optional[int]): 分页 id。首次调用填 0，后续调用填上次返回参数里的 last_id。offset 和 last_id 二选一，优先使用 last_id。
            need_edited_data (Optional[bool]): true：编辑版信息，false：发布版信息。

        Returns:
            ListBookResponse: 包含 book_list、total_cnt、last_id。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_listbook.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_listbook.md
        """
        return await self._arequest(
            "POST",
            "/wxa/book/listbook",
            json=ListBookRequest(
                limit=limit,
                offset=offset,
                last_id=last_id,
                need_edited_data=need_edited_data,
            ).to_payload(),
            result_processor=response_parser(ListBookResponse),
        )

    @validate_request
    async def list_chapter(
        self,
        book_id: str,
        *,
        need_edited_data: Optional[bool] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = 0,
        volume_index: Optional[int] = None,
    ) -> ListChapterResponse:
        """接口英文名：listChapter.

        该接口用于获取章节列表。

        Args:
            book_id (str): 作品id。
            need_edited_data (Optional[bool]): true：编辑版信息，false：发布版信息。
            limit (Optional[int]): 分页拉取的最大返回结果数。
            offset (Optional[int]): 分页拉取的起始偏移量，默认值：0。
            volume_index (Optional[int]): 分卷下标，若设置则只返回指定卷的章节列表。

        Returns:
            ListChapterResponse: 包含 chapter_list、total_cnt。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_listchapter.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_listchapter.md
        """
        return await self._arequest(
            "POST",
            "/wxa/book/listchapter",
            json=ListChapterRequest(
                book_id=book_id,
                need_edited_data=need_edited_data,
                limit=limit,
                offset=offset,
                volume_index=volume_index,
            ).to_payload(),
            result_processor=response_parser(ListChapterResponse),
        )

    @validate_request
    async def reorder_chapter(
        self, book_id: str, chapter_id: str, target_chapter_id: str, operation: int
    ) -> StatusResponse:
        """接口英文名：reorderChapter.

        该接口用于调整章节顺序。

        Args:
            book_id (str): 作品id。
            chapter_id (str): 章节id。
            target_chapter_id (str): 目标章节id。
            operation (int): 排序操作，1：交换，2：插入到目标章节之前，3：插入到目标章节之后。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_reorderchapter.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_reorderchapter.md
        """
        return await self._arequest(
            "POST",
            "/wxa/book/reorderchapter",
            json=ReorderChapterRequest(
                book_id=book_id,
                chapter_id=chapter_id,
                target_chapter_id=target_chapter_id,
                operation=operation,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def replace_chapter(
        self, book_id: str, chapter_id: str, new_chapter_title: str, new_content: str
    ) -> ReplaceChapterResponse:
        """接口英文名：replaceChapter.

        该接口用于替换章节。

        Args:
            book_id (str): 作品id。
            chapter_id (str): 章节id。
            new_chapter_title (str): 新章节标题。
            new_content (str): 新章节内容。

        Returns:
            ReplaceChapterResponse: new_chapter_id 表示替换后新章节id。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_replacechapter.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_replacechapter.md
        """
        return await self._arequest(
            "POST",
            "/wxa/book/replacechapter",
            json=ReplaceChapterRequest(
                book_id=book_id,
                chapter_id=chapter_id,
                new_chapter_title=new_chapter_title,
                new_content=new_content,
            ).to_payload(),
            result_processor=response_parser(ReplaceChapterResponse),
        )

    @validate_request
    async def update_book(
        self,
        book_id: str,
        *,
        title: Optional[str] = None,
        intro: Optional[str] = None,
        cover_media_id: Optional[str] = None,
        author: Optional[str] = None,
        first_category_id: Optional[int] = None,
        second_category_id: Optional[int] = None,
        third_category_id: Optional[int] = None,
        complete_status: Optional[int] = None,
        chapter_id_list: Optional[List[Any]] = None,
        need_volume: Optional[bool] = None,
        volume_list: Optional[List[JSON]] = None,
        chapter_order_method: Optional[int] = None,
        custom_info: Optional[str] = None,
        update_keyword: Optional[bool] = None,
        keyword_list: Optional[List[Any]] = None,
        awesome_paragraph: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：updateBook.

        该接口用于编辑作品。

        Args:
            book_id (str): 作品id。
            title (Optional[str]): 作品名。
            intro (Optional[str]): 作品简介。
            cover_media_id (Optional[str]): 封面图 media_id，通过 新增临时素材上传得到。
            author (Optional[str]): 作者名。
            first_category_id (Optional[int]): 一级类型id。
            second_category_id (Optional[int]): 二级类型id。
            third_category_id (Optional[int]): 三级类型id。
            complete_status (Optional[int]): 完结状态，1：连载中，2：已完结。
            chapter_id_list (Optional[List[Any]]): 按照预期顺序传入章节id。
            need_volume (Optional[bool]): 是否需要分卷。
            volume_list (Optional[List[JSON]]): 分卷信息。
                每个元素使用以下字段。

                - volume_title（str，分卷名）
                - start_index（数值）
                - end_index（数值）
            chapter_order_method (Optional[int]): 章节排序方式，0：追加，1：seq 递增。
            custom_info (Optional[str]): 自定义信息。
            update_keyword (Optional[bool]): 是否更新题材关键词。
            keyword_list (Optional[List[Any]]): 题材关键词。
            awesome_paragraph (Optional[str]): 精彩片段。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_updatebook.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_updatebook.md
        """
        return await self._arequest(
            "POST",
            "/wxa/book/updatebook",
            json=UpdateBookRequest(
                book_id=book_id,
                title=title,
                intro=intro,
                cover_media_id=cover_media_id,
                author=author,
                first_category_id=first_category_id,
                second_category_id=second_category_id,
                third_category_id=third_category_id,
                complete_status=complete_status,
                chapter_id_list=chapter_id_list,
                need_volume=need_volume,
                volume_list=volume_list,
                chapter_order_method=chapter_order_method,
                custom_info=custom_info,
                update_keyword=update_keyword,
                keyword_list=keyword_list,
                awesome_paragraph=awesome_paragraph,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def update_chapter_seq(
        self, book_id: str, chapter_seq_list: List[JSON]
    ) -> StatusResponse:
        """接口英文名：updateChapterSeq.

        该接口用于调整章节相对顺序。

        Args:
            book_id (str): 作品id。
            chapter_seq_list (List[JSON]): 每项含 chapter_id（str，章节 ID）和 seq（数值，相对顺序）；排序值可不连续。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_updatechapterseq.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_updatechapterseq.md
        """
        return await self._arequest(
            "POST",
            "/wxa/book/updatechapterseq",
            json=UpdateChapterSeqRequest(
                book_id=book_id, chapter_seq_list=chapter_seq_list
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
