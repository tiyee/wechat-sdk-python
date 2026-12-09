# Generated from src/pay/v2/api/face.py by tools/generate_aio_api.py.
from typing import Any, Callable, Union, overload

import httpx

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ..._resource import fields
from .._resource import DecodedT, ResultT, V2Resource
from ..models.face import GetWxPayFaceAuthInfoRequest, GetWxPayFaceAuthInfoResponse


class FaceAPI(V2Resource):
    BASE_URL = "https://payapp.weixin.qq.com/"

    @overload
    async def get_wx_pay_face_auth_info(
        self,
        *,
        store_id: str,
        store_name: str,
        device_id: str,
        raw_data: str,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: Callable[[DecodedT], ResultT],
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def get_wx_pay_face_auth_info(
        self,
        *,
        store_id: str,
        store_name: str,
        device_id: str,
        raw_data: str,
        result_processor: Callable[[dict[str, Any]], ResultT],
        response_decoder: None = None,
        **options: Any,
    ) -> ResultT: ...
    @overload
    async def get_wx_pay_face_auth_info(
        self,
        *,
        store_id: str,
        store_name: str,
        device_id: str,
        raw_data: str,
        response_decoder: Callable[[httpx.Response], DecodedT],
        result_processor: None = None,
        **options: Any,
    ) -> DecodedT: ...
    @overload
    async def get_wx_pay_face_auth_info(
        self,
        *,
        store_id: str,
        store_name: str,
        device_id: str,
        raw_data: str,
        response_decoder: None = None,
        result_processor: None = None,
        **options: Any,
    ) -> GetWxPayFaceAuthInfoResponse: ...

    @renamed_keywords(rawdata="raw_data")
    @validate_request
    async def get_wx_pay_face_auth_info(
        self,
        *,
        store_id: str,
        store_name: str,
        device_id: str,
        raw_data: str,
        **options: Any,
    ) -> Union[GetWxPayFaceAuthInfoResponse, ResultT, DecodedT]:
        """接口英文名：get_wxpayface_authinfo

        该接口用于获取常规刷脸终端调用凭证。

        :param store_id: 门店编号。
        :type store_id: str
        :param store_name: 门店名称。
        :type store_name: str
        :param device_id: 终端设备标识。
        :type device_id: str
        :param raw_data: 刷脸终端 SDK 返回的初始化数据。
        :type raw_data: str
        :param options: 其他业务字段。response_decoder 可自定义解码，result_processor 接收解码结果。
        :type options: Any
        :returns: 默认返回 GetWxPayFaceAuthInfoResponse 对象，包含 auth_info、expires_in。自定义处理时返回最后一个回调的结果。
        :rtype: Union[GetWxPayFaceAuthInfoResponse, ResultT, DecodedT]

        https://pay.weixin.qq.com/wiki/doc/wxfacepay/develop/android/facepay.html
        """
        return await self._call(
            "/face/get_wxpayface_authinfo",
            fields(
                store_id=store_id,
                store_name=store_name,
                device_id=device_id,
                rawdata=raw_data,
                **options,
            ),
            asynchronous=True,
            request_model=GetWxPayFaceAuthInfoRequest,
            default_processor=response_parser(GetWxPayFaceAuthInfoResponse),
        )
