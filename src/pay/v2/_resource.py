"""微信支付 V2 接口资源的通用处理逻辑."""

from typing import TYPE_CHECKING, TypeVar

from .._resource import MerchantAPI
from .models._request import V2Request

if TYPE_CHECKING:
    from .client import PayV2Client


DecodedT = TypeVar("DecodedT")
ResultT = TypeVar("ResultT")


class V2Resource(MerchantAPI["PayV2Client"]):
    """绑定微信支付V2客户端并发送XML请求."""

    def __init__(self, client: "PayV2Client") -> None:
        """将当前接口资源绑定到客户端.

        Args:
            client ('PayV2Client'): 当前商户的 PayV2Client 实例。

        Raises:
            TypeError: 客户端类型与支付接口版本不匹配。
        """
        from .client import PayV2Client

        if not isinstance(client, PayV2Client):
            raise TypeError(
                f"{type(self).__name__} requires PayV2Client, got {type(client).__name__}"
            )
        super().__init__(client)

    def _call(
        self,
        path,
        values,
        *,
        request_model: type[V2Request],
        response_decoder=None,
        default_processor=None,
        asynchronous=False,
    ):
        """发送微信支付 V2 接口请求.

        Args:
            path: 接口相对路径。
            values: 待处理的字段值。
            request_model (type[V2Request]): 请求数据模型。
            response_decoder: 将 HTTP 响应解码为业务数据的函数。
            default_processor: 未指定处理器时使用的转换函数。
            asynchronous: 是否使用异步请求。

        Returns:
            处理器转换后的业务结果，异步调用时为相应的可等待对象。
        """
        response_decoder = values.pop("response_decoder", response_decoder)
        result_processor = values.pop("result_processor", None)
        if response_decoder is None and result_processor is None:
            result_processor = default_processor
        request = self._arequest if asynchronous else self._request
        return request(
            "POST",
            path,
            data=request_model.model_validate(values).to_payload(),
            response_decoder=response_decoder,
            result_processor=result_processor,
        )
