"""微信小店商品公共字段的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import BaseResponse


class GetGiftProductProductAttrs(BaseResponse):
    """礼物商品的属性.

    Attributes:
        attr_key: 属性键key（属性自定义用）。
        attr_value: 属性值（属性自定义用）。
    """

    attr_key: Optional[str] = Field(None, description="属性键key（属性自定义用）")
    attr_value: Optional[str] = Field(None, description="属性值（属性自定义用）")
