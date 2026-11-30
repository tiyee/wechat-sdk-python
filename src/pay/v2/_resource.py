from typing import TYPE_CHECKING, TypeVar

from .._resource import MerchantAPI

if TYPE_CHECKING:
    from .client import PayV2Client


DecodedT = TypeVar("DecodedT")
ResultT = TypeVar("ResultT")


class V2Resource(MerchantAPI["PayV2Client"]):
    def __init__(self, client: "PayV2Client") -> None:
        from .client import PayV2Client

        if not isinstance(client, PayV2Client):
            raise TypeError(
                f"{type(self).__name__} requires PayV2Client, got {type(client).__name__}"
            )
        super().__init__(client)

    def _call(self, path, values, *, response_decoder=None, default_processor=None):
        response_decoder = values.pop("response_decoder", response_decoder)
        result_processor = values.pop("result_processor", None)
        if response_decoder is None and result_processor is None:
            result_processor = default_processor
        return self.client._call(
            self._url(path),
            values,
            response_decoder=response_decoder,
            result_processor=result_processor,
        )
