"""Enterprise WeChat API resources."""

from typing import Any, Callable

from pydantic import ValidationError
from pydantic_core import PydanticCustomError

from wechat_sdk.core.api import BaseWeChatAPI, trusted_download_url
from wechat_sdk.core.responses import ResultT

from .._field_names import wire_body, wire_key
from .._media import Upload as Upload
from .._media import multipart_media


class WorkAPI(BaseWeChatAPI):
    BASE_URL = "https://qyapi.weixin.qq.com/"
    DOWNLOAD_HOSTS = (
        "work.weixin.qq.com",
        "qyapi.weixin.qq.com",
    )
    DOWNLOAD_SUBDOMAINS = (
        "weixin.qq.com",
        "weiyun.com",
        "qpic.cn",
        "meeting.tencent.com",
        "meeting.qq.com",
    )

    def _request(self, method, path, *, credential="corp", **options):
        return super()._request(method, path, credential=credential, **options)

    @staticmethod
    def _checked_body(schema, fields, *, required=(), any_of=()):
        """按请求模型及当前协议分支检查必填字段，完整保留业务请求体。"""
        payload = wire_body(schema, fields)
        errors = []
        for key in sorted(schema.__required_keys__.union(required)):
            wire_name = wire_key(schema, key)
            if wire_name not in payload:
                errors.append({"type": "missing", "loc": (key,), "input": None})
            elif payload[wire_name] is None:
                errors.append(
                    {
                        "type": PydanticCustomError(
                            "null_field", "Field cannot be null"
                        ),
                        "loc": (key,),
                        "input": None,
                    }
                )
        if any_of and all(payload.get(wire_key(schema, key)) is None for key in any_of):
            errors.append(
                {
                    "type": PydanticCustomError(
                        "missing_alternative",
                        "Provide at least one of {keys}",
                        {"keys": ", ".join(any_of)},
                    ),
                    "loc": (),
                    "input": None,
                }
            )
        if errors:
            raise ValidationError.from_exception_data(
                schema.__name__, errors, hide_input=True
            )
        return payload

    def _upload(
        self,
        path: str,
        *,
        media: Upload,
        result_processor: Callable[[Any], ResultT],
        **options,
    ) -> ResultT:
        return self._request(
            "POST",
            path,
            **multipart_media(media),
            result_processor=result_processor,
            **options,
        )

    def _validate_download_url(self, value: object) -> None:
        if value not in (None, "") and not trusted_download_url(
            value, self.DOWNLOAD_HOSTS, self.DOWNLOAD_SUBDOMAINS
        ):
            raise self.client.system_error(
                "Unexpected WeCom download URL", client=self.client
            )

    def _downloads(
        self, parser: Callable[[object], ResultT], *keys: str
    ) -> Callable[[object], ResultT]:
        def validate(value):
            if isinstance(value, list):
                for item in value:
                    validate(item)
            elif isinstance(value, dict):
                for name, item in value.items():
                    if name in keys:
                        self._validate_download_url(item)
                    else:
                        validate(item)

        def process(data: object) -> ResultT:
            validate(data)
            return parser(data)

        return process
