from typing_extensions import Required, TypedDict

from ...core.models import JSONObject
from ...core.models import StatusResponse as StatusResponse


class CreateBody(TypedDict, total=False):
    """创建菜单的 JSON 业务字段。"""

    button: Required[list[JSONObject]]
