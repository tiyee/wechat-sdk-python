"""公众号二维码跳转的数据模型."""

from typing import List, Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse, JSONNumber
from ....core.models import StatusResponse as StatusResponse


class QrCodeJumpGetRuleList(BaseResponse):
    """二维码规则详情条目.

    Attributes:
        prefix: 二维码规则，说明，服务号二维码规则已过滤不展示。
        path: 小程序功能页面。
        state: 发布标志位，1 表示未发布，2 表示已发布。
        open_version: 测试范围。
        debug_url: 测试链接（选填）可填写不多于 5 个用于测试的二维码完整链接，此链接必须符合已填写的二维码规则。
        permit_sub_rule: 准入子规则。
    """

    prefix: Optional[str] = Field(
        None, description="二维码规则，说明，服务号二维码规则已过滤不展示"
    )
    path: Optional[str] = Field(None, description="小程序功能页面")
    state: Optional[JSONNumber] = Field(
        None, description="发布标志位，1 表示未发布，2 表示已发布"
    )
    open_version: Optional[JSONNumber] = Field(None, description="测试范围")
    debug_url: Optional[list[str]] = Field(
        None,
        description="测试链接（选填）可填写不多于 5 个用于测试的二维码完整链接，此链接必须符合已填写的二维码规则",
    )
    permit_sub_rule: Optional[int] = Field(None, description="准入子规则")


class QrCodeJumpGetResponse(BaseResponse):
    """查询已配置的二维码跳转小程序规则的响应数据.

    Attributes:
        rule_list: 二维码规则详情列表。
        qr_code_jump_open: 是否已经打开二维码跳转链接设置。协议字段为 qrcodejump_open。
        list_size: 二维码规则数量。
        qr_code_jump_pub_quota: 本月还可发布的次数。协议字段为 qrcodejump_pub_quota。
        total_count: 二维码规则总数据量，用于分页查询。
    """

    rule_list: Optional[list[QrCodeJumpGetRuleList]] = Field(
        None, description="二维码规则详情列表"
    )
    qr_code_jump_open: Optional[JSONNumber] = Field(
        None, alias="qrcodejump_open", description="是否已经打开二维码跳转链接设置"
    )
    list_size: Optional[int] = Field(None, description="二维码规则数量")
    qr_code_jump_pub_quota: Optional[int] = Field(
        None, alias="qrcodejump_pub_quota", description="本月还可发布的次数"
    )
    total_count: Optional[int] = Field(
        None, description="二维码规则总数据量，用于分页查询"
    )


class QrCodeJumpAddRequest(BaseRequest):
    """新增或修改普通二维码跳转小程序的匹配规则的请求参数.

    Attributes:
        prefix: 二维码规则。
        app_id: 扫了服务号二维码之后要跳转的小程序的appid。
        path: 小程序功能页面。
        is_edit: 编辑标志位，0 表示新增二维码规则，1 表示修改已有二维码规则（注意，已经发布的规则，不支持修改）。
        open_version: 测试范围。 1表示开发版（配置只对开发者生效）；2表示体验版（配置对管理员、体验者生效)；3表示正式版（配置对开发者、管理员和体验者生效）。 增加或修改“扫普通二维码打开小程序”的二维码规则才需要传这个参数）。
        debug_url: 测试链接，至多 5 个用于测试的二维码完整链接，此链接必须符合已填写的二维码规则。
        permit_sub_rule: 是否独占符合二维码前缀匹配规则的所有子规 1 为不占用，2 为占用。
    """

    prefix: str = Field(description="二维码规则。")
    app_id: Optional[str] = Field(
        None, alias="appid", description="扫了服务号二维码之后要跳转的小程序的appid。"
    )
    path: str = Field(description="小程序功能页面。")
    is_edit: int = Field(
        description="编辑标志位，0 表示新增二维码规则，1 表示修改已有二维码规则（注意，已经发布的规则，不支持修改）。"
    )
    open_version: Optional[int] = Field(
        None,
        description="测试范围。 1表示开发版（配置只对开发者生效）；2表示体验版（配置对管理员、体验者生效)；3表示正式版（配置对开发者、管理员和体验者生效）。 增加或修改“扫普通二维码打开小程序”的二维码规则才需要传这个参数。",
    )
    debug_url: Optional[List[str]] = Field(
        None,
        max_length=5,
        description="测试链接，至多 5 个用于测试的二维码完整链接，此链接必须符合已填写的二维码规则。",
    )
    permit_sub_rule: Optional[int] = Field(
        None,
        description="是否独占符合二维码前缀匹配规则的所有子规 1 为不占用，2 为占用。",
    )


class QrCodeJumpDeleteRequest(BaseRequest):
    """删除指定的二维码跳转小程序规则的请求参数.

    Attributes:
        prefix: 二维码规则。
        app_id: 小程序appid。
    """

    prefix: str = Field(description="二维码规则。")
    app_id: Optional[str] = Field(None, alias="appid", description="小程序appid。")


class QrCodeJumpGetRequest(BaseRequest):
    """查询已配置的二维码跳转小程序规则的请求参数.

    Attributes:
        app_id: 小程序的appid。
        get_type: 默认值为0。 0：查询最近新增 10000 条（数量大建议用1或者2）；1：prefix查询；2：分页查询，按新增顺序返回。获取“扫服务号二维码打开小程序”已设置的二维码规则才需要传这个参数。
        prefix_list: prefix查询，get_type=1 必传，最多传 200 个前缀。
        page_num: 页码，get_type=2 必传，从 1 开始。
        page_size: 每页数量，get_type=2 必传，最大为 200。
    """

    app_id: Optional[str] = Field(None, alias="appid", description="小程序的appid。")
    get_type: Optional[int] = Field(
        0,
        description="默认值为0。 0：查询最近新增 10000 条（数量大建议用1或者2）；1：prefix查询；2：分页查询，按新增顺序返回。获取“扫服务号二维码打开小程序”已设置的二维码规则才需要传这个参数。",
    )
    prefix_list: Optional[List[str]] = Field(
        None,
        max_length=200,
        description="prefix查询，get_type=1 必传，最多传 200 个前缀。",
    )
    page_num: Optional[int] = Field(
        None, ge=1, description="页码，get_type=2 必传，从 1 开始。"
    )
    page_size: Optional[int] = Field(
        None, le=200, description="每页数量，get_type=2 必传，最大为 200。"
    )


class QrCodeJumpPublishRequest(BaseRequest):
    """发布已配置的跳转规则，使匹配的二维码可以打开正式版小程序页面的请求参数.

    Attributes:
        prefix: 二维码规则。
    """

    prefix: str = Field(description="二维码规则。")
