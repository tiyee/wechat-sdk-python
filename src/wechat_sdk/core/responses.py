"""微信接口使用的泛型响应解析器。"""

from typing import Callable, TypeVar, Union

from .models import BaseResponse, StatusResponse

ResultT = TypeVar("ResultT")
ResponseT = TypeVar("ResponseT", bound=BaseResponse)
InputT = TypeVar("InputT")
AccountResponse = Union[StatusResponse, ResponseT]


def response_parser(model_class: type[ResponseT]) -> Callable[[object], ResponseT]:
    """创建结果处理器，在协议校验完成后解析整份微信回包。"""
    return model_class.model_validate


def with_status_response(
    process: Callable[[InputT], ResponseT],
) -> Callable[[InputT], AccountResponse[ResponseT]]:
    """先识别纯状态回包，其余回包交给接口的业务处理器。"""

    def parse(data: InputT) -> AccountResponse[ResponseT]:
        if (
            isinstance(data, dict)
            and data
            and data.keys() <= StatusResponse.model_fields.keys()
        ):
            return StatusResponse.model_validate(data)
        return process(data)

    return parse


def account_response_parser(
    model_class: type[ResponseT],
) -> Callable[[object], AccountResponse[ResponseT]]:
    """解析账号接口返回的操作状态或业务模型。"""
    return with_status_response(response_parser(model_class))


def media_response_parser(
    model_class: type[ResponseT],
) -> Callable[[object], Union[bytes, AccountResponse[ResponseT]]]:
    """下载接口保留文件字节，并将结构化响应解析为对应模型。"""

    parse_json = account_response_parser(model_class)

    def parse(data: object) -> Union[bytes, AccountResponse[ResponseT]]:
        if isinstance(data, bytes):
            return data
        return parse_json(data)

    return parse
