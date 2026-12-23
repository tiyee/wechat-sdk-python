# Generated from src/miniapp/api/novel/auth.py by tools/generate_aio_api.py.
"""小程序小说授权接口."""

from typing import Any, List, Optional

from ....core.request import JSON, renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.novel.auth import (
    AddBookAuthByAppIdRequest,
    AddBookAuthByAppIdResponse,
    AddBookAuthRequest,
    AddBookAuthResponse,
    DelBookAuthByAppIdRequest,
    DelBookAuthRequest,
    QueryBookAuthRequest,
    QueryBookAuthResponse,
    QueryBookAuthV2Request,
    QueryBookAuthV2Response,
    StatusResponse,
)
from .._base import MiniAppAPI


class AuthAPI(MiniAppAPI):
    """小程序小说授权接口."""

    @validate_request
    async def add_book_auth(self, books: List[JSON]) -> AddBookAuthResponse:
        """接口英文名：addBookAuth.

        该接口用于新增账号-小说授权。

        Args:
            books (List[JSON]): 要提交的书籍列表。
                每个元素使用以下字段。

                - book_id（str，作品id）
                - grantee_appid（str，被授权账号appid）
                - expire_time（数值）

        Returns:
            AddBookAuthResponse: 包含 results 的 AddBookAuthResponse 对象。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/auth/api_addbookauth.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/auth/api_addbookauth.md
        """
        return await self._arequest(
            "POST",
            "/wxa/book/addbookauth",
            json=AddBookAuthRequest(books=books).to_payload(),
            result_processor=response_parser(AddBookAuthResponse),
        )

    @validate_request
    async def add_book_auth_by_app_id(
        self, infos: List[JSON]
    ) -> AddBookAuthByAppIdResponse:
        """接口英文名：addbookauthbyappid.

        该接口用于新增账号-账号授权。

        Args:
            infos (List[JSON]): 被授权账号列表。
                每个元素使用以下字段。

                - grantee_appid（str，被授权账号appid）
                - expire_time（数值，授权到期时间，unix时间戳，单位秒，按CST时区）

        Returns:
            AddBookAuthByAppIdResponse: results 表示授权结果列表。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/auth/api_addbookauthbyappid.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/auth/api_addbookauthbyappid.md
        """
        return await self._arequest(
            "POST",
            "/wxa/book/addbookauthbyappid",
            json=AddBookAuthByAppIdRequest(infos=infos).to_payload(),
            result_processor=response_parser(AddBookAuthByAppIdResponse),
        )

    @renamed_keywords(grantee_appid="grantee_app_id")
    @validate_request
    async def del_book_auth(self, book_id: str, grantee_app_id: str) -> StatusResponse:
        """接口英文名：delBookAuth.

        该接口用于删除指定的授权关系。

        Args:
            book_id (str): 作品id。
            grantee_app_id (str): 被授权账号appid。

        Returns:
            StatusResponse: errcode 表示删除授权关系的结果。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/auth/api_delbookauth.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/auth/api_delbookauth.md
        """
        return await self._arequest(
            "POST",
            "/wxa/book/delbookauth",
            json=DelBookAuthRequest(
                book_id=book_id, grantee_appid=grantee_app_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(grantee_appid="grantee_app_id")
    @validate_request
    async def del_book_auth_by_app_id(self, grantee_app_id: str) -> StatusResponse:
        """接口英文名：delbookauthbyappid.

        该接口用于删除指定的账号授权关系。

        Args:
            grantee_app_id (str): 被授权账号appid。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/auth/api_delbookauthbyappid.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/auth/api_delbookauthbyappid.md
        """
        return await self._arequest(
            "POST",
            "/wxa/book/delbookauthbyappid",
            json=DelBookAuthByAppIdRequest(grantee_appid=grantee_app_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(type="query_type")
    @validate_request
    async def query_book_auth(
        self,
        offset: int,
        count: int,
        *,
        query_type: Optional[int] = None,
        is_sum: Optional[bool] = None,
        book_id: Optional[str] = None,
    ) -> QueryBookAuthResponse:
        """接口英文名：queryBookAuth.

        该接口用于查看主授权关系列表-查看被授权关系列表。

        Args:
            offset (int): 结果数据偏移位置 从 0 开始，用于翻页。
            count (int): 获取记录的数量, 上限一次 30 条，用于翻页。
            query_type (Optional[int]): 填 0 或者不设置: 查授权列表, 填 1: 查被授权列表（查看被授权关系列表时必填）。
            is_sum (Optional[bool]): 填 true，返回总数，填 false 不返回（查看被授权关系列表时无需填写）。
            book_id (Optional[str]): 过滤出等于该 book_id 的授权结果（查看被授权关系列表时无需填写）。

        Returns:
            QueryBookAuthResponse: 包含 results 的 QueryBookAuthResponse 对象。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/auth/api_querybookauth.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/auth/api_querybookauth.md
        """
        return await self._arequest(
            "POST",
            "/wxa/book/querybookauth",
            json=QueryBookAuthRequest(
                type=query_type,
                offset=offset,
                count=count,
                is_sum=is_sum,
                book_id=book_id,
            ).to_payload(),
            result_processor=response_parser(QueryBookAuthResponse),
        )

    @renamed_keywords(type="query_type", grantor_appid="grantor_app_id")
    @validate_request
    async def query_book_auth_v2(
        self,
        count: int,
        *,
        query_type: Optional[int] = None,
        cursor: Optional[str] = None,
        grantor_app_id: Optional[str] = None,
        book_ids: Optional[List[Any]] = None,
    ) -> QueryBookAuthV2Response:
        """接口英文名：querybookauthv2.

        该接口用于查看账号主授权关系列表。

        Args:
            count (int): 获取记录的数量, 上限一次 100 条，用于分页。
            query_type (Optional[int]): 填 0 或者不设置: 查授权列表, 填 1: 查被授权列表。
            cursor (Optional[str]): 分页游标。
            grantor_app_id (Optional[str]): 用于查询指定授权方授权给当前账户的小说列表，当查询指定授权方所授权的小说列表时需要传。
            book_ids (Optional[List[Any]]): 用于查询指定小说的授权信息，上限一次 30 条。

        Returns:
            QueryBookAuthV2Response: 包含 app_id_results、next_cursor。

        Notes:
            适用账号：以微信实际开通的业务权限为准。
            调用凭据：access_token 或 authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/auth/api_querybookauthv2.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/novel/auth/api_querybookauthv2.md
        """
        return await self._arequest(
            "POST",
            "/wxa/book/querybookauthv2",
            json=QueryBookAuthV2Request(
                type=query_type,
                count=count,
                cursor=cursor,
                grantor_appid=grantor_app_id,
                book_ids=book_ids,
            ).to_payload(),
            result_processor=response_parser(QueryBookAuthV2Response),
        )
