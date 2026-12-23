"""企业微信菜单的数据模型."""

from typing_extensions import Required, TypedDict

from ...core.models import JSONObject
from ...core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建菜单的 JSON 业务字段.

    Attributes:
        button: 菜单按钮。
    """

    button: Required[list[JSONObject]]
