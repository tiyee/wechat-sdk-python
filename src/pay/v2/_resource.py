from typing import TYPE_CHECKING, TypeVar, Union

from .._resource import MerchantAPI

if TYPE_CHECKING:
    from .client import PayV2Client


DecodedT = TypeVar("DecodedT")
ResultT = TypeVar("ResultT")


def xml_positive_int(value: Union[int, str], field: str) -> int:
    """Read a positive XML integer without changing its signed representation."""
    digits = str(value)
    if digits.isascii() and digits.isdecimal():
        number = int(digits)
        if number > 0:
            return number
    raise ValueError(f"{field} must be a positive integer")


class V2Resource(MerchantAPI["PayV2Client"]):
    def __init__(self, client: "PayV2Client") -> None:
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
        response_decoder=None,
        default_processor=None,
        asynchronous=False,
    ):
        response_decoder = values.pop("response_decoder", response_decoder)
        result_processor = values.pop("result_processor", None)
        if response_decoder is None and result_processor is None:
            result_processor = default_processor
        request = self._arequest if asynchronous else self._request
        return request(
            "POST",
            path,
            data=values,
            response_decoder=response_decoder,
            result_processor=result_processor,
        )
