from typing import List, Optional, Union

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class BooksFields(RequestFields, total=False):
    book_id: Optional[str]
    grantee_appid: Optional[str]
    expire_time: Optional[JSONNumber]


class InfosFields(RequestFields, total=False):
    grantee_appid: Optional[str]
    expire_time: Optional[JSONNumber]


class AddBookAuthResults(BaseResponse):
    err_code: Optional[Union[int, str]] = Field(
        None, alias="errcode", description="内层errcode，表示每条授权关系是成功/失败"
    )


class AddBookAuthResponse(BaseResponse):
    results: Optional[list[AddBookAuthResults]] = Field(
        None, description="书籍授权结果"
    )


class AddBookAuthByAppIdResponse(BaseResponse):
    results: Optional[list[JSONValue]] = Field(None, description="授权结果列表")


DelBookAuthResponse = StatusResponse


class QueryBookAuthResults(BaseResponse):
    book_id: Optional[str] = Field(None, description="作品id")
    grantor_app_id: Optional[str] = Field(
        None, alias="grantor_appid", description="主授权账号appid"
    )
    grantee_app_id: Optional[str] = Field(
        None, alias="grantee_appid", description="被授权账号appid"
    )
    expire_time: Optional[int] = Field(
        None, description="授权到期时间，unix时间戳，单位秒，按CST时区"
    )
    sum: Optional[int] = Field(
        None, description="总数，is_sum = true 返回（（查看被授权关系列表时不返回）"
    )


class QueryBookAuthResponse(BaseResponse):
    results: Optional[list[QueryBookAuthResults]] = Field(
        None, description="书籍授权结果"
    )


class QueryBookAuthV2AppIDResults(BaseResponse):
    grantor_app_id: Optional[str] = Field(
        None, alias="grantor_appid", description="主授权账号appid"
    )
    grantee_app_id: Optional[str] = Field(
        None, alias="grantee_appid", description="被授权账号appid"
    )
    expire_time: Optional[int] = Field(
        None, description="授权到期时间，unix时间戳，单位秒，按CST时区"
    )
    book_id: Optional[str] = Field(
        None, description="作品id，查询指定授权方授权给当前账户的小说列表时会返回"
    )


class QueryBookAuthV2BookResults(BaseResponse):
    book_id: Optional[str] = Field(None, description="书籍标识")
    grantor_app_id: Optional[str] = Field(
        None, alias="grantor_appid", description="授权方 AppID"
    )
    grantee_app_id: Optional[str] = Field(
        None, alias="grantee_appid", description="被授权方 AppID"
    )
    expire_time: Optional[int] = Field(None, description="过期时间")


class QueryBookAuthV2Response(BaseResponse):
    app_id_results: Optional[list[QueryBookAuthV2AppIDResults]] = Field(
        None,
        alias="appid_results",
        description="被授权方列表, 结果按授权过期时间从早到晚排序",
    )
    next_cursor: Optional[str] = Field(None, description="下一页游标")
    book_results: Optional[list[QueryBookAuthV2BookResults]] = Field(
        None, description="书籍查询结果"
    )


class AddBookAuthRequest(BaseRequest):
    books: List[RequestObject[BooksFields]] = Field(description="要提交的书籍列表。")


class AddBookAuthByAppIdRequest(BaseRequest):
    infos: List[RequestObject[InfosFields]] = Field(description="被授权账号列表。")


class DelBookAuthRequest(BaseRequest):
    book_id: str = Field(description="作品id。")
    grantee_app_id: str = Field(alias="grantee_appid", description="被授权账号appid。")


class DelBookAuthByAppIdRequest(BaseRequest):
    grantee_app_id: str = Field(alias="grantee_appid", description="被授权账号appid。")


class QueryBookAuthRequest(BaseRequest):
    type: Optional[int] = Field(
        None,
        description="填 0 或者不设置: 查授权列表, 填 1: 查被授权列表（查看被授权关系列表时必填）。",
    )
    offset: int = Field(ge=0, description="结果数据偏移位置 从 0 开始，用于翻页。")
    count: int = Field(le=30, description="获取记录的数量, 上限一次 30 条，用于翻页。")
    is_sum: Optional[bool] = Field(
        None,
        description="填 true，返回总数，填 false 不返回（查看被授权关系列表时无需填写）。",
    )
    book_id: Optional[str] = Field(
        None,
        description="过滤出等于该 book_id 的授权结果（查看被授权关系列表时无需填写）。",
    )


class QueryBookAuthV2Request(BaseRequest):
    type: Optional[int] = Field(
        None, description="填 0 或者不设置: 查授权列表, 填 1: 查被授权列表。"
    )
    count: int = Field(
        le=100, description="获取记录的数量, 上限一次 100 条，用于分页。"
    )
    cursor: Optional[str] = Field(None, description="分页游标。")
    grantor_app_id: Optional[str] = Field(
        None,
        alias="grantor_appid",
        description="用于查询指定授权方授权给当前账户的小说列表，当查询指定授权方所授权的小说列表时需要传。",
    )
    book_ids: Optional[List[JSONValue]] = Field(
        None, max_length=30, description="用于查询指定小说的授权信息，上限一次 30 条。"
    )
