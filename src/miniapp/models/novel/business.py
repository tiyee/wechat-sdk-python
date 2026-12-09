from typing import List, Optional, Union

from pydantic import Field, model_validator

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class ChapterListFields(RequestFields, total=False):
    chapter_title: Optional[str]
    content: Optional[str]
    original_id: Optional[str]
    seq: Optional[JSONNumber]
    custom_info: Optional[str]


class ChapterFields(RequestFields, total=False):
    chapter_title: Optional[str]
    content: Optional[str]
    original_id: Optional[str]
    seq: Optional[JSONNumber]
    custom_info: Optional[str]


class VolumeListFields(RequestFields, total=False):
    volume_title: Optional[str]
    start_index: Optional[JSONNumber]
    end_index: Optional[JSONNumber]


class ChapterSeqListFields(RequestFields, total=False):
    chapter_id: Optional[str]
    seq: Optional[JSONNumber]


class BatchCreateChapterResponse(BaseResponse):
    chapter_id: Optional[list[JSONValue]] = Field(None, description="章节id")
    conflict_original_id_list: Optional[list[JSONValue]] = Field(
        None, description="冲突的章节主键列表"
    )
    chapter_id_list: Optional[list[str]] = Field(None, description="章节标识列表")


class CreateBookResponse(BaseResponse):
    book_id: Optional[str] = Field(None, description="作品id")


class CreateChapterResponse(BaseResponse):
    chapter_id: Optional[str] = Field(None, description="章节id")


class GetBookBookVolumeList(BaseResponse):
    volume_title: Optional[str] = Field(None, description="分卷名")
    start_index: Optional[JSONNumber] = Field(None, description="分卷起始章节下标")
    end_index: Optional[JSONNumber] = Field(None, description="分卷截止章节下标")


class GetBookBookAuditInfo(BaseResponse):
    audit_status: Optional[int] = Field(
        None, description="0：未提审，1：审核中，2：审核不通过，3：审核通过"
    )
    create_time: Optional[int] = Field(None, description="提审时间戳")
    audit_time: Optional[int] = Field(None, description="审核时间戳")
    reason: Optional[str] = Field(None, description="审核原因")
    suggestion: Optional[str] = Field(None, description="修改建议")


class GetBookBook(BaseResponse):
    book_id: Optional[str] = Field(None, description="作品id")
    title: Optional[str] = Field(None, description="作品名")
    intro: Optional[str] = Field(None, description="作品简介")
    cover_url: Optional[str] = Field(None, description="封面图url")
    author: Optional[str] = Field(None, description="作者名")
    first_category_id: Optional[int] = Field(None, description="一级类型id")
    first_category_name: Optional[str] = Field(None, description="一级类型名")
    second_category_id: Optional[int] = Field(None, description="二级类型id")
    second_category_name: Optional[str] = Field(None, description="二级类型名")
    third_category_id: Optional[int] = Field(None, description="三级类型id")
    third_category_name: Optional[str] = Field(None, description="三级类型名")
    complete_status: Optional[int] = Field(
        None, description="完结状态，1：连载中，2：已完结"
    )
    upload_scene: Optional[JSONNumber] = Field(
        None, description="上传场景，1：本地上传，2：API上传"
    )
    chapter_cnt: Optional[JSONNumber] = Field(None, description="章节数")
    volume_cnt: Optional[JSONNumber] = Field(None, description="分卷数")
    volume_list: Optional[list[GetBookBookVolumeList]] = Field(
        None, description="分卷信息"
    )
    total_word_cnt: Optional[int] = Field(None, description="作品总字数")
    audit_info: Optional[GetBookBookAuditInfo] = Field(None, description="审核信息")
    create_time: Optional[int] = Field(None, description="创建时间戳")
    original_id: Optional[str] = Field(None, description="提供方作品主键")
    chapter_order_method: Optional[JSONNumber] = Field(
        None, description="章节排序方式，0：追加，1：seq 递增"
    )
    custom_info: Optional[str] = Field(None, description="自定义信息")
    ban_status: Optional[int] = Field(None, description="管控状态，0：正常，1：下架")


class GetBookResponse(BaseResponse):
    book: Optional[Union[list[GetBookBook], GetBookBook]] = Field(
        None, description="作品信息"
    )


class GetChapterChapter(BaseResponse):
    chapter_id: Optional[str] = Field(None, description="章节id")
    chapter_title: Optional[str] = Field(None, description="章节标题")
    word_cnt: Optional[JSONNumber] = Field(None, description="字数")
    create_time: Optional[int] = Field(None, description="创建时间戳")
    audit_info: Optional[GetBookBookAuditInfo] = Field(None, description="审核信息")
    volume_index: Optional[JSONNumber] = Field(
        None, description="所属分卷下标，-1 表示不属于任何分卷"
    )
    original_id: Optional[str] = Field(None, description="提供方章节主键")
    seq: Optional[JSONNumber] = Field(None, description="章节相对顺序")
    custom_info: Optional[str] = Field(None, description="自定义信息")
    ban_status: Optional[int] = Field(None, description="管控状态，0：正常，1：下架")


class GetChapterResponse(BaseResponse):
    chapter: Optional[GetChapterChapter] = Field(None, description="章节信息")


class ListBookBookList(BaseResponse):
    book_id: Optional[str] = Field(None, description="作品id")
    title: Optional[JSONNumber] = Field(None, description="作品名")
    intro: Optional[str] = Field(None, description="作品简介")
    cover_url: Optional[str] = Field(None, description="封面图url")
    author: Optional[str] = Field(None, description="作者名")
    first_category_id: Optional[int] = Field(None, description="一级类型id")
    second_category_id: Optional[int] = Field(None, description="二级类型id")
    third_category_id: Optional[int] = Field(None, description="三级类型id")
    complete_status: Optional[int] = Field(
        None, description="完结状态，1：连载中，2：已完结"
    )
    upload_scene: Optional[JSONNumber] = Field(
        None, description="上传场景，1：本地上传，2：API上传"
    )
    chapter_cnt: Optional[int] = Field(None, description="章节数量")
    volume_cnt: Optional[int] = Field(None, description="分卷数量")
    total_word_cnt: Optional[int] = Field(None, description="作品总字数")
    audit_info: Optional[GetBookBookAuditInfo] = Field(None, description="审核信息")
    create_time: Optional[int] = Field(None, description="创建时间戳")
    original_id: Optional[str] = Field(None, description="提供方作品主键")
    chapter_order_method: Optional[JSONNumber] = Field(
        None, description="章节排序方式，0：追加，1：seq 递增"
    )
    custom_info: Optional[str] = Field(None, description="自定义信息")
    ban_status: Optional[int] = Field(None, description="管控状态，0：正常，1：下架")


class ListBookResponse(BaseResponse):
    book_list: Optional[list[ListBookBookList]] = Field(
        None, description="作品信息列表"
    )
    total_cnt: Optional[int] = Field(None, description="作品总数")
    last_id: Optional[int] = Field(None, description="分页 id")


class ListChapterChapterList(BaseResponse):
    chapter_id: Optional[str] = Field(None, description="章节id")
    chapter_title: Optional[str] = Field(None, description="章节标题")
    word_cnt: Optional[JSONNumber] = Field(None, description="字数")
    create_time: Optional[int] = Field(None, description="创建时间戳")
    audit_info: Optional[GetBookBookAuditInfo] = Field(None, description="审核信息")
    volume_index: Optional[JSONNumber] = Field(
        None, description="所属分卷下标，-1 表示不属于任何分卷"
    )
    original_id: Optional[str] = Field(None, description="提供方章节主键")
    seq: Optional[JSONNumber] = Field(None, description="章节相对顺序")
    custom_info: Optional[str] = Field(None, description="自定义信息")
    ban_status: Optional[int] = Field(None, description="管控状态，0：正常，1：下架")


class ListChapterResponse(BaseResponse):
    chapter_list: Optional[list[ListChapterChapterList]] = Field(
        None, description="章节信息列表"
    )
    total_cnt: Optional[int] = Field(None, description="章节总数")


class ReplaceChapterResponse(BaseResponse):
    new_chapter_id: Optional[str] = Field(None, description="替换后新章节id")


class AuditBookRequest(BaseRequest):
    book_id: str = Field(description="作品id。")


class BatchCreateChapterRequest(BaseRequest):
    book_id: str = Field(description="作品id。")
    chapter_list: List[RequestObject[ChapterListFields]] = Field(
        max_length=10, description="章节信息，单次最多上传 10 章。"
    )


class CreateBookRequest(BaseRequest):
    title: str = Field(description='作品名，示例值："斗破苍穹"。')
    intro: str = Field(description="作品简介。")
    cover_media_id: str = Field(
        description="封面图 media_id，通过新增临时素材接口上传得到。"
    )
    author: str = Field(description="作者名。")
    first_category_id: int = Field(description="一级类型id。")
    second_category_id: int = Field(description="二级类型id。")
    third_category_id: int = Field(description="三级类型id。")
    complete_status: int = Field(description="完结状态，1：连载中，2：已完结。")
    original_id: Optional[str] = Field(None, description="提供方作品主键，可用于去重。")
    chapter_order_method: Optional[int] = Field(
        None, description="章节排序方式，0：追加，1：seq 递增。"
    )
    custom_info: Optional[str] = Field(None, description="自定义信息。")
    keyword_list: Optional[List[JSONValue]] = Field(None, description="题材关键词。")
    awesome_paragraph: Optional[str] = Field(None, description="精彩片段。")


class CreateChapterRequest(BaseRequest):
    book_id: str = Field(description="作品id。")
    chapter: RequestObject[ChapterFields] = Field(description="章节信息。")


class DeleteBookRequest(BaseRequest):
    book_id: str = Field(description="作品id。")


class DeleteChapterRequest(BaseRequest):
    book_id: str = Field(description="作品id。")
    chapter_id: str = Field(description="章节id。")


class GetBookRequest(BaseRequest):
    book_id: Optional[str] = Field(
        None, description="作品id，与提供方作品主键二选一，优先使用该字段。"
    )
    need_edited_data: Optional[bool] = Field(
        None, description="true：编辑版信息，false：发布版信息。"
    )
    original_id: Optional[str] = Field(
        None, description="提供方作品主键，与作品id二选一。"
    )


class GetChapterRequest(BaseRequest):
    book_id: Optional[str] = Field(None, description="作品id。")
    chapter_id: Optional[str] = Field(None, description="章节id。")
    need_edited_data: Optional[bool] = Field(
        None, description="true：编辑版信息，false：发布版信息。"
    )


class ListBookRequest(BaseRequest):
    limit: Optional[int] = Field(None, description="分页拉取的最大返回结果数。")
    offset: Optional[int] = Field(
        None,
        description="分页拉取的起始偏移量，默认值：0。offset 和 last_id 二选一，优先使用 last_id。",
    )
    last_id: Optional[int] = Field(
        None,
        description="分页 id。首次调用填 0，后续调用填上次返回参数里的 last_id。offset 和 last_id 二选一，优先使用 last_id。",
    )
    need_edited_data: Optional[bool] = Field(
        None, description="true：编辑版信息，false：发布版信息。"
    )

    @model_validator(mode="after")
    def default_offset(self):
        if self.offset is None and self.last_id is None:
            self.offset = 0
        return self


class ListChapterRequest(BaseRequest):
    book_id: str = Field(description="作品id。")
    need_edited_data: Optional[bool] = Field(
        None, description="true：编辑版信息，false：发布版信息。"
    )
    limit: Optional[int] = Field(None, description="分页拉取的最大返回结果数。")
    offset: Optional[int] = Field(0, description="分页拉取的起始偏移量，默认值：0。")
    volume_index: Optional[int] = Field(
        None, description="分卷下标，若设置则只返回指定卷的章节列表。"
    )


class ReorderChapterRequest(BaseRequest):
    book_id: str = Field(description="作品id。")
    chapter_id: str = Field(description="章节id。")
    target_chapter_id: str = Field(description="目标章节id。")
    operation: int = Field(
        description="排序操作，1：交换，2：插入到目标章节之前，3：插入到目标章节之后。"
    )


class ReplaceChapterRequest(BaseRequest):
    book_id: str = Field(description="作品id。")
    chapter_id: str = Field(description="章节id。")
    new_chapter_title: str = Field(description="新章节标题。")
    new_content: str = Field(description="新章节内容。")


class UpdateBookRequest(BaseRequest):
    book_id: str = Field(description="作品id。")
    title: Optional[str] = Field(None, description="作品名。")
    intro: Optional[str] = Field(None, description="作品简介。")
    cover_media_id: Optional[str] = Field(
        None, description="封面图 media_id，通过 新增临时素材上传得到。"
    )
    author: Optional[str] = Field(None, description="作者名。")
    first_category_id: Optional[int] = Field(None, description="一级类型id。")
    second_category_id: Optional[int] = Field(None, description="二级类型id。")
    third_category_id: Optional[int] = Field(None, description="三级类型id。")
    complete_status: Optional[int] = Field(
        None, description="完结状态，1：连载中，2：已完结。"
    )
    chapter_id_list: Optional[List[JSONValue]] = Field(
        None, description="按照预期顺序传入章节id。"
    )
    need_volume: Optional[bool] = Field(None, description="是否需要分卷。")
    volume_list: Optional[List[RequestObject[VolumeListFields]]] = Field(
        None, description="分卷信息。"
    )
    chapter_order_method: Optional[int] = Field(
        None, description="章节排序方式，0：追加，1：seq 递增。"
    )
    custom_info: Optional[str] = Field(None, description="自定义信息。")
    update_keyword: Optional[bool] = Field(None, description="是否更新题材关键词。")
    keyword_list: Optional[List[JSONValue]] = Field(None, description="题材关键词。")
    awesome_paragraph: Optional[str] = Field(None, description="精彩片段。")


class UpdateChapterSeqRequest(BaseRequest):
    book_id: str = Field(description="作品id。")
    chapter_seq_list: List[RequestObject[ChapterSeqListFields]] = Field(
        description="每项含 chapter_id（str，章节 ID）和 seq（数值，相对顺序）；排序值可不连续。"
    )
