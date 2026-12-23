"""微信接口使用的泛型响应解析器."""

from typing import Callable, TypeVar, Union

from .models import BaseResponse, StatusResponse

ResultT = TypeVar("ResultT")
ResponseT = TypeVar("ResponseT", bound=BaseResponse)
AccountResponse = Union[StatusResponse, ResponseT]


def response_parser(model_class: type[ResponseT]) -> Callable[[object], ResponseT]:
    """创建结果处理器，在协议校验完成后解析整份微信回包.

    Args:
        model_class (type[ResponseT]): 用于解析响应的模型类。

    Returns:
        Callable[[object], ResponseT]: 按指定模型解析微信响应的函数。
    """
    return model_class.model_validate


# 兼容从 core 导入的旧解析器名称。
account_response_parser = response_parser


def media_response_parser(
    model_class: type[ResponseT],
) -> Callable[[object], Union[bytes, ResponseT]]:
    """下载接口保留文件字节，并将结构化响应解析为对应模型.

    Args:
        model_class (type[ResponseT]): 用于解析响应的模型类。

    Returns:
        Callable[[object], Union[bytes, ResponseT]]: 按响应类型返回文件字节或模型的函数。
    """
    parse_json = response_parser(model_class)

    def parse(data: object) -> Union[bytes, ResponseT]:
        """解析下载内容或结构化响应.

        Args:
            data (object): 待处理的数据。

        Returns:
            Union[bytes, ResponseT]: 原始文件字节或校验后的响应模型。
        """
        if isinstance(data, bytes):
            return data
        return parse_json(data)

    return parse
