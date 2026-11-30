"""普通支付订单资源的兼容导入路径。"""

from .transactions import EmptyResponse, GetOrderResponse

__all__ = ["EmptyResponse", "GetOrderResponse"]
