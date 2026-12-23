"""小程序直播角色管理的数据模型."""

from typing import List, Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse, JSONNumber
from ....core.models import StatusResponse as StatusResponse


class GetRoleListParams(BaseRequest):
    """查询成员列表的查询参数.

    Attributes:
        offset: 起始偏移量, 默认0。
        limit: 查询个数，最大30，默认10。
        keyword: 搜索的微信号或昵称，不传则返回全部。
    """

    offset: Optional[int] = Field(0, ge=0, description="起始偏移量, 默认0")
    limit: Optional[int] = Field(
        10, ge=0, le=30, description="查询个数，最大30，默认10"
    )
    keyword: Optional[str] = Field(
        None, description="搜索的微信号或昵称，不传则返回全部"
    )


class GetRoleListList(BaseResponse):
    """角色条目.

    Attributes:
        heading_img: 微信用户头像url。协议字段为 headingimg。
        nickname: 微信用户昵称。
        open_id: 用户在当前应用的 OpenID。协议字段为 openid。
        role_list: 具有的身份，[0-超级管理员，1-管理员，2-主播，3-运营者]。协议字段为 roleList。
        update_timestamp: 更新时间。协议字段为 updateTimestamp。
        username: 微信号。
    """

    heading_img: Optional[str] = Field(
        None, alias="headingimg", description="微信用户头像url"
    )
    nickname: Optional[str] = Field(None, description="微信用户昵称")
    open_id: Optional[str] = Field(
        None, alias="openid", description="用户在当前应用的 OpenID"
    )
    role_list: Optional[list[JSONNumber]] = Field(
        None,
        alias="roleList",
        description="具有的身份，[0-超级管理员，1-管理员，2-主播，3-运营者]",
    )
    update_timestamp: Optional[str] = Field(
        None, alias="updateTimestamp", description="更新时间"
    )
    username: Optional[str] = Field(None, description="微信号")


class GetRoleListResponse(BaseResponse):
    """查询成员列表的响应数据.

    Attributes:
        total: 总个数。
        list: 角色列表。
    """

    total: Optional[int] = Field(None, description="总个数")
    list: Optional[List[GetRoleListList]] = Field(None, description="角色列表")


class GetRoleListDwResponse(BaseResponse):
    """设置成员角色的响应数据.

    Attributes:
        code_url: 如果主播未实名认证，需要先前往“小程序直播”小程序进行实名验证。协议字段为 codeurl。
    """

    code_url: Optional[str] = Field(
        None,
        alias="codeurl",
        description="如果主播未实名认证，需要先前往“小程序直播”小程序进行实名验证",
    )


class DeleteRoleRequest(BaseRequest):
    """移除成员角色的请求参数.

    Attributes:
        username: 用户的微信号。
        role: 删除用户的角色。
    """

    username: str = Field(description="用户的微信号。")
    role: int = Field(description="删除用户的角色。")


class GetRoleListDwRequest(BaseRequest):
    """设置成员角色的请求参数.

    Attributes:
        username: 用户的微信号。
        role: 设置用户的角色。
    """

    username: str = Field(description="用户的微信号。")
    role: int = Field(description="设置用户的角色。")
