from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseResponse


class GetGiftProductProductAttrs(BaseResponse):
    attr_key: Optional[str] = Field(None, description="属性键key（属性自定义用）")
    attr_value: Optional[str] = Field(None, description="属性值（属性自定义用）")
