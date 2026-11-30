"""微信接口使用的泛型响应解析器。"""

from typing import Callable, TypeVar, Union

from .models import BaseResponse, StatusResponse

ResultT = TypeVar("ResultT")
ResponseT = TypeVar("ResponseT", bound=BaseResponse)
AccountResponse = Union[StatusResponse, ResponseT]


def response_parser(model_class: type[ResponseT]) -> Callable[[object], ResponseT]:
    """创建结果处理器，在协议校验完成后解析整份微信回包。"""
    return model_class.model_validate


# 兼容从 core 导入的旧解析器名称。
account_response_parser = response_parser


def media_response_parser(
    model_class: type[ResponseT],
) -> Callable[[object], Union[bytes, ResponseT]]:
    """下载接口保留文件字节，并将结构化响应解析为对应模型。"""

    parse_json = response_parser(model_class)

    def parse(data: object) -> Union[bytes, ResponseT]:
        if isinstance(data, bytes):
            return data
        return parse_json(data)

    return parse
