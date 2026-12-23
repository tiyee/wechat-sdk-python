"""小程序小说授权的数据模型."""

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
    """要提交的书籍条目.

    Attributes:
        book_id: 书籍 ID。
        grantee_appid: 被授权账号的 AppID。
        expire_time: 授权到期时间，使用秒级 Unix 时间戳。
    """

    book_id: Optional[str]
    grantee_appid: Optional[str]
    expire_time: Optional[JSONNumber]


class InfosFields(RequestFields, total=False):
    """被授权账号条目.

    Attributes:
        grantee_appid: 被授权账号的 AppID。
        expire_time: 授权到期时间，使用秒级 Unix 时间戳。
    """

    grantee_appid: Optional[str]
    expire_time: Optional[JSONNumber]


class AddBookAuthResults(BaseResponse):
    """书籍授权结果条目.

    Attributes:
        err_code: 内层errcode，表示每条授权关系是成功/失败。
    """

    err_code: Optional[Union[int, str]] = Field(
        None, alias="errcode", description="内层errcode，表示每条授权关系是成功/失败"
    )


class AddBookAuthResponse(BaseResponse):
    """新增账号-小说授权的响应数据.

    Attributes:
        results: 书籍授权结果。
    """

    results: Optional[list[AddBookAuthResults]] = Field(
        None, description="书籍授权结果"
    )


class AddBookAuthByAppIdResponse(BaseResponse):
    """新增账号-账号授权的响应数据.

    Attributes:
        results: 授权结果列表。
    """

    results: Optional[list[JSONValue]] = Field(None, description="授权结果列表")


DelBookAuthResponse = StatusResponse


class QueryBookAuthResults(BaseResponse):
    """书籍授权结果条目.

    Attributes:
        book_id: 作品id。
        grantor_app_id: 主授权账号appid。协议字段为 grantor_appid。
        grantee_app_id: 被授权账号appid。协议字段为 grantee_appid。
        expire_time: 授权到期时间，unix时间戳，单位秒，按CST时区。
        sum: 总数，is_sum = true 返回（（查看被授权关系列表时不返回））。
    """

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
    """查看主授权关系列表-查看被授权关系列表的响应数据.

    Attributes:
        results: 书籍授权结果。
    """

    results: Optional[list[QueryBookAuthResults]] = Field(
        None, description="书籍授权结果"
    )


class QueryBookAuthV2AppIDResults(BaseResponse):
    """书籍授权列表中的被授权方.

    Attributes:
        grantor_app_id: 主授权账号appid。协议字段为 grantor_appid。
        grantee_app_id: 被授权账号appid。协议字段为 grantee_appid。
        expire_time: 授权到期时间，unix时间戳，单位秒，按CST时区。
        book_id: 作品id，查询指定授权方授权给当前账户的小说列表时会返回。
    """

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
    """书籍查询结果条目.

    Attributes:
        book_id: 书籍标识。
        grantor_app_id: 授权方 AppID。协议字段为 grantor_appid。
        grantee_app_id: 被授权方 AppID。协议字段为 grantee_appid。
        expire_time: 过期时间。
    """

    book_id: Optional[str] = Field(None, description="书籍标识")
    grantor_app_id: Optional[str] = Field(
        None, alias="grantor_appid", description="授权方 AppID"
    )
    grantee_app_id: Optional[str] = Field(
        None, alias="grantee_appid", description="被授权方 AppID"
    )
    expire_time: Optional[int] = Field(None, description="过期时间")


class QueryBookAuthV2Response(BaseResponse):
    """查看账号主授权关系列表的响应数据.

    Attributes:
        app_id_results: 被授权方列表, 结果按授权过期时间从早到晚排序。协议字段为 appid_results。
        next_cursor: 下一页游标。
        book_results: 书籍查询结果。
    """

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
    """新增账号-小说授权的请求参数.

    Attributes:
        books: 要提交的书籍列表。
    """

    books: List[RequestObject[BooksFields]] = Field(description="要提交的书籍列表。")


class AddBookAuthByAppIdRequest(BaseRequest):
    """新增账号-账号授权的请求参数.

    Attributes:
        infos: 被授权账号列表。
    """

    infos: List[RequestObject[InfosFields]] = Field(description="被授权账号列表。")


class DelBookAuthRequest(BaseRequest):
    """删除指定的授权关系的请求参数.

    Attributes:
        book_id: 作品id。
        grantee_app_id: 被授权账号appid。协议字段为 grantee_appid。
    """

    book_id: str = Field(description="作品id。")
    grantee_app_id: str = Field(alias="grantee_appid", description="被授权账号appid。")


class DelBookAuthByAppIdRequest(BaseRequest):
    """删除指定的账号授权关系的请求参数.

    Attributes:
        grantee_app_id: 被授权账号appid。协议字段为 grantee_appid。
    """

    grantee_app_id: str = Field(alias="grantee_appid", description="被授权账号appid。")


class QueryBookAuthRequest(BaseRequest):
    """查看主授权关系列表-查看被授权关系列表的请求参数.

    Attributes:
        type: 填 0 或者不设置: 查授权列表, 填 1: 查被授权列表（查看被授权关系列表时必填）。
        offset: 结果数据偏移位置 从 0 开始，用于翻页。
        count: 获取记录的数量, 上限一次 30 条，用于翻页。
        is_sum: 填 true，返回总数，填 false 不返回（查看被授权关系列表时无需填写）。
        book_id: 过滤出等于该 book_id 的授权结果（查看被授权关系列表时无需填写）。
    """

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
    """查看账号主授权关系列表的请求参数.

    Attributes:
        type: 填 0 或者不设置: 查授权列表, 填 1: 查被授权列表。
        count: 获取记录的数量, 上限一次 100 条，用于分页。
        cursor: 分页游标。
        grantor_app_id: 用于查询指定授权方授权给当前账户的小说列表，当查询指定授权方所授权的小说列表时需要传。协议字段为 grantor_appid。
        book_ids: 用于查询指定小说的授权信息，上限一次 30 条。
    """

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
