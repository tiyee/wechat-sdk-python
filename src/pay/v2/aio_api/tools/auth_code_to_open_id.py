# Generated from src/pay/v2/api/tools/auth_code_to_open_id.py by tools/generate_aio_api.py.
"""微信支付 V2 付款码查询 OpenID 接口."""

from typing import Any, Callable, Union, overload

import httpx

from .....core.request import validate_request
from .....core.responses import response_parser
from ...._resource import fields
from ..._resource import DecodedT, ResultT, V2Resource
from ...models.tools.auth_code_to_open_id import GetOpenIdRequest, GetOpenIDResponse


class AuthCodeToOpenIdAPI(V2Resource):
    """微信支付 V2 付款码查询 OpenID 接口."""

    @overload
    async def get_open_id(
        self,
        *,
        auth_code: str,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: Callable[[DecodedT], ResultT],
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def get_open_id(
        self,
        *,
        auth_code: str,
        result_processor: Callable[[dict[str, Any]], ResultT],
        response_decoder: None = None,
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def get_open_id(
        self,
        *,
        auth_code: str,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: None = None,
        **options: Any,
    ) -> DecodedT: ...
    @overload
    async def get_open_id(
        self,
        *,
        auth_code: str,
        response_decoder: None = None,
        result_processor: None = None,
        **options: Any,
    ) -> GetOpenIDResponse: ...

    @validate_request
    async def get_open_id(
        self, *, auth_code: str, **options: Any
    ) -> Union[GetOpenIDResponse, ResultT, DecodedT]:
        """接口英文名：POST /tools/authcodetoopenid.

        该接口用于付款码查询 OpenID。

        Args:
            auth_code (str): 付款码。
            **options (Any): 其他业务字段。response_decoder 可自定义解码，result_processor 接收解码结果。

        Returns:
            Union[GetOpenIDResponse, ResultT, DecodedT]: 默认返回 GetOpenIDResponse 对象，其中的 open_id 表示用户标识。自定义处理时返回最后一个回调的结果。

        Notes:
            https://pay.weixin.qq.com/doc/v2/merchant/4011940944.md
        """
        return await self._call(
            "/tools/authcodetoopenid",
            fields(auth_code=auth_code, **options),
            asynchronous=True,
            request_model=GetOpenIdRequest,
            default_processor=response_parser(GetOpenIDResponse),
        )

    get_openid = get_open_id
