from typing import Any, List, Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.novel.business import (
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


class BusinessAPI(MiniAppAPI):
    @validate_request
    def auditbook(self, book_id: str) -> StatusResponse:
        """接口英文名：auditBook

        该接口用于作品提审。

        :param book_id: 作品id。
        :type book_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_auditbook.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_auditbook.md
        """
        return self._request(
            "POST",
            "/wxa/book/auditbook",
            json=AuditBookRequest(book_id=book_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def batchcreatechapter(
        self, book_id: str, chapter_list: List[JSON]
    ) -> AccountResponse[BatchCreateChapterResponse]:
        """接口英文名：batchCreateChapter

        该接口用于批量上传章节。

        :param book_id: 作品id。
        :type book_id: str
        :param chapter_list: 章节信息，单次最多上传 10 章。
            每个元素使用以下字段。

            - chapter_title（str，章节标题）
            - content（str，章节内容）
            - original_id（str，提供方章节主键，可用于去重）
            - seq（数值）
            - custom_info（str，自定义信息）

        :type chapter_list: List[JSON]
        :returns: BatchCreateChapterResponse 对象，包含 chapter_id、conflict_original_id_list。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[BatchCreateChapterResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_batchcreatechapter.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_batchcreatechapter.md
        """
        return self._request(
            "POST",
            "/wxa/book/batchcreatechapter",
            json=BatchCreateChapterRequest(
                book_id=book_id, chapter_list=chapter_list
            ).to_payload(),
            result_processor=account_response_parser(BatchCreateChapterResponse),
        )

    @validate_request
    def createbook(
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
    ) -> AccountResponse[CreateBookResponse]:
        """接口英文名：createBook

        该接口用于创建作品。

        :param title: 作品名，示例值："斗破苍穹"。
        :type title: str
        :param intro: 作品简介。
        :type intro: str
        :param cover_media_id: 封面图 media_id，通过新增临时素材接口上传得到。
        :type cover_media_id: str
        :param author: 作者名。
        :type author: str
        :param first_category_id: 一级类型id。
        :type first_category_id: int
        :param second_category_id: 二级类型id。
        :type second_category_id: int
        :param third_category_id: 三级类型id。
        :type third_category_id: int
        :param complete_status: 完结状态，1：连载中，2：已完结。
        :type complete_status: int
        :param original_id: 提供方作品主键，可用于去重。
        :type original_id: Optional[str]
        :param chapter_order_method: 章节排序方式，0：追加，1：seq 递增。
        :type chapter_order_method: Optional[int]
        :param custom_info: 自定义信息。
        :type custom_info: Optional[str]
        :param keyword_list: 题材关键词。
        :type keyword_list: Optional[List[Any]]
        :param awesome_paragraph: 精彩片段。
        :type awesome_paragraph: Optional[str]
        :returns: CreateBookResponse 对象中的 book_id 表示作品id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CreateBookResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_createbook.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_createbook.md
        """
        return self._request(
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
            result_processor=account_response_parser(CreateBookResponse),
        )

    @validate_request
    def createchapter(
        self, book_id: str, chapter: JSON
    ) -> AccountResponse[CreateChapterResponse]:
        """接口英文名：createChapter

        该接口用于上传章节。

        :param book_id: 作品id。
        :type book_id: str
        :param chapter: 章节信息。

            - chapter_title（str，章节标题）
            - content（str，章节内容）
            - original_id（str，提供方章节主键，可用于去重）
            - seq（数值）
            - custom_info（str，自定义信息）

        :type chapter: JSON
        :returns: CreateChapterResponse 对象中的 chapter_id 表示章节id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CreateChapterResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_createchapter.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_createchapter.md
        """
        return self._request(
            "POST",
            "/wxa/book/createchapter",
            json=CreateChapterRequest(book_id=book_id, chapter=chapter).to_payload(),
            result_processor=account_response_parser(CreateChapterResponse),
        )

    @validate_request
    def deletebook(self, book_id: str) -> StatusResponse:
        """接口英文名：deleteBook

        该接口用于删除作品。

        :param book_id: 作品id。
        :type book_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_deletebook.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_deletebook.md
        """
        return self._request(
            "POST",
            "/wxa/book/deletebook",
            json=DeleteBookRequest(book_id=book_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def deletechapter(self, book_id: str, chapter_id: str) -> StatusResponse:
        """接口英文名：deleteChapter

        该接口用于删除章节。

        :param book_id: 作品id。
        :type book_id: str
        :param chapter_id: 章节id。
        :type chapter_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_deletechapter.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_deletechapter.md
        """
        return self._request(
            "POST",
            "/wxa/book/deletechapter",
            json=DeleteChapterRequest(
                book_id=book_id, chapter_id=chapter_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def getbook(
        self,
        *,
        book_id: Optional[str] = None,
        need_edited_data: Optional[bool] = None,
        original_id: Optional[str] = None,
    ) -> AccountResponse[GetBookResponse]:
        """接口英文名：getBook

        该接口用于获取作品信息。

        :param book_id: 作品id，与提供方作品主键二选一，优先使用该字段。
        :type book_id: Optional[str]
        :param need_edited_data: true：编辑版信息，false：发布版信息。
        :type need_edited_data: Optional[bool]
        :param original_id: 提供方作品主键，与作品id二选一。
        :type original_id: Optional[str]
        :returns: GetBookResponse 对象中的 book 表示作品信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetBookResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_getbook.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_getbook.md
        """
        return self._request(
            "POST",
            "/wxa/book/getbook",
            json=GetBookRequest(
                book_id=book_id,
                need_edited_data=need_edited_data,
                original_id=original_id,
            ).to_payload(),
            result_processor=account_response_parser(GetBookResponse),
        )

    @validate_request
    def getchapter(
        self,
        *,
        book_id: Optional[str] = None,
        chapter_id: Optional[str] = None,
        need_edited_data: Optional[bool] = None,
    ) -> AccountResponse[GetChapterResponse]:
        """接口英文名：getChapter

        该接口用于获取章节信息。

        :param book_id: 作品id。
        :type book_id: Optional[str]
        :param chapter_id: 章节id。
        :type chapter_id: Optional[str]
        :param need_edited_data: true：编辑版信息，false：发布版信息。
        :type need_edited_data: Optional[bool]
        :returns: GetChapterResponse 对象中的 chapter 表示章节信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetChapterResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_getchapter.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_getchapter.md
        """
        return self._request(
            "POST",
            "/wxa/book/getchapter",
            json=GetChapterRequest(
                book_id=book_id,
                chapter_id=chapter_id,
                need_edited_data=need_edited_data,
            ).to_payload(),
            result_processor=account_response_parser(GetChapterResponse),
        )

    @validate_request
    def listbook(
        self,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        last_id: Optional[int] = None,
        need_edited_data: Optional[bool] = None,
    ) -> AccountResponse[ListBookResponse]:
        """接口英文名：listBook

        该接口用于获取作品列表。

        :param limit: 分页拉取的最大返回结果数。
        :type limit: Optional[int]
        :param offset: 分页拉取的起始偏移量，默认值：0。offset 和 last_id 二选一，优先使用 last_id。
        :type offset: Optional[int]
        :param last_id: 分页 id。首次调用填 0，后续调用填上次返回参数里的 last_id。offset 和 last_id 二选一，优先使用 last_id。
        :type last_id: Optional[int]
        :param need_edited_data: true：编辑版信息，false：发布版信息。
        :type need_edited_data: Optional[bool]
        :returns: ListBookResponse 对象，包含 book_list、total_cnt、last_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ListBookResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_listbook.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_listbook.md
        """
        return self._request(
            "POST",
            "/wxa/book/listbook",
            json=ListBookRequest(
                limit=limit,
                offset=offset,
                last_id=last_id,
                need_edited_data=need_edited_data,
            ).to_payload(),
            result_processor=account_response_parser(ListBookResponse),
        )

    @validate_request
    def listchapter(
        self,
        book_id: str,
        *,
        need_edited_data: Optional[bool] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = 0,
        volume_index: Optional[int] = None,
    ) -> AccountResponse[ListChapterResponse]:
        """接口英文名：listChapter

        该接口用于获取章节列表。

        :param book_id: 作品id。
        :type book_id: str
        :param need_edited_data: true：编辑版信息，false：发布版信息。
        :type need_edited_data: Optional[bool]
        :param limit: 分页拉取的最大返回结果数。
        :type limit: Optional[int]
        :param offset: 分页拉取的起始偏移量，默认值：0。
        :type offset: Optional[int]
        :param volume_index: 分卷下标，若设置则只返回指定卷的章节列表。
        :type volume_index: Optional[int]
        :returns: ListChapterResponse 对象，包含 chapter_list、total_cnt。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ListChapterResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_listchapter.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_listchapter.md
        """
        return self._request(
            "POST",
            "/wxa/book/listchapter",
            json=ListChapterRequest(
                book_id=book_id,
                need_edited_data=need_edited_data,
                limit=limit,
                offset=offset,
                volume_index=volume_index,
            ).to_payload(),
            result_processor=account_response_parser(ListChapterResponse),
        )

    @validate_request
    def reorderchapter(
        self, book_id: str, chapter_id: str, target_chapter_id: str, operation: int
    ) -> StatusResponse:
        """接口英文名：reorderChapter

        该接口用于调整章节顺序。

        :param book_id: 作品id。
        :type book_id: str
        :param chapter_id: 章节id。
        :type chapter_id: str
        :param target_chapter_id: 目标章节id。
        :type target_chapter_id: str
        :param operation: 排序操作，1：交换，2：插入到目标章节之前，3：插入到目标章节之后。
        :type operation: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_reorderchapter.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_reorderchapter.md
        """
        return self._request(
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
    def replacechapter(
        self, book_id: str, chapter_id: str, new_chapter_title: str, new_content: str
    ) -> AccountResponse[ReplaceChapterResponse]:
        """接口英文名：replaceChapter

        该接口用于替换章节。

        :param book_id: 作品id。
        :type book_id: str
        :param chapter_id: 章节id。
        :type chapter_id: str
        :param new_chapter_title: 新章节标题。
        :type new_chapter_title: str
        :param new_content: 新章节内容。
        :type new_content: str
        :returns: ReplaceChapterResponse 对象中的 new_chapter_id 表示替换后新章节id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ReplaceChapterResponse]

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_replacechapter.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_replacechapter.md
        """
        return self._request(
            "POST",
            "/wxa/book/replacechapter",
            json=ReplaceChapterRequest(
                book_id=book_id,
                chapter_id=chapter_id,
                new_chapter_title=new_chapter_title,
                new_content=new_content,
            ).to_payload(),
            result_processor=account_response_parser(ReplaceChapterResponse),
        )

    @validate_request
    def updatebook(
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
        """接口英文名：updateBook

        该接口用于编辑作品。

        :param book_id: 作品id。
        :type book_id: str
        :param title: 作品名。
        :type title: Optional[str]
        :param intro: 作品简介。
        :type intro: Optional[str]
        :param cover_media_id: 封面图 media_id，通过 新增临时素材上传得到。
        :type cover_media_id: Optional[str]
        :param author: 作者名。
        :type author: Optional[str]
        :param first_category_id: 一级类型id。
        :type first_category_id: Optional[int]
        :param second_category_id: 二级类型id。
        :type second_category_id: Optional[int]
        :param third_category_id: 三级类型id。
        :type third_category_id: Optional[int]
        :param complete_status: 完结状态，1：连载中，2：已完结。
        :type complete_status: Optional[int]
        :param chapter_id_list: 按照预期顺序传入章节id。
        :type chapter_id_list: Optional[List[Any]]
        :param need_volume: 是否需要分卷。
        :type need_volume: Optional[bool]
        :param volume_list: 分卷信息。
            每个元素使用以下字段。

            - volume_title（str，分卷名）
            - start_index（数值）
            - end_index（数值）

        :type volume_list: Optional[List[JSON]]
        :param chapter_order_method: 章节排序方式，0：追加，1：seq 递增。
        :type chapter_order_method: Optional[int]
        :param custom_info: 自定义信息。
        :type custom_info: Optional[str]
        :param update_keyword: 是否更新题材关键词。
        :type update_keyword: Optional[bool]
        :param keyword_list: 题材关键词。
        :type keyword_list: Optional[List[Any]]
        :param awesome_paragraph: 精彩片段。
        :type awesome_paragraph: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_updatebook.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_updatebook.md
        """
        return self._request(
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
    def updatechapterseq(
        self, book_id: str, chapter_seq_list: List[JSON]
    ) -> StatusResponse:
        """接口英文名：updateChapterSeq

        该接口用于调整章节相对顺序。

        :param book_id: 作品id。
        :type book_id: str
        :param chapter_seq_list: 每项含 chapter_id（str，章节 ID）和 seq（数值，相对顺序）；排序值可不连续。
        :type chapter_seq_list: List[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_updatechapterseq.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/business/api_updatechapterseq.md
        """
        return self._request(
            "POST",
            "/wxa/book/updatechapterseq",
            json=UpdateChapterSeqRequest(
                book_id=book_id, chapter_seq_list=chapter_seq_list
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
