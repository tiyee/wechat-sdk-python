"""微信小店分享员账号的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import BaseRequest, BaseResponse, JSONNumber
from .....core.models import StatusResponse as StatusResponse


class GetPromoterRegisterAndBindStatusResponse(BaseResponse):
    """获取推客的注册状态以及和机构的绑定状态的响应数据.

    Attributes:
        bind_status: 和机构的绑定状态，0：未绑定 1：已绑定。
        register_status: 当前推客的注册状态。
        register_business_type: register_status等于 0 或者 1时，调用注册流程时，openBusinessView需要的businessType。
        register_query_string: 注册时需要的queryString参数。
        bind_business_type: bind_status等于0时，调用绑定流程时，openBusinessView需要的businessType。
        bind_query_string: 绑定时需要的queryString参数。
        sharer_app_id: 如果推客和机构已经绑定，就返回对应推客的 appid。协议字段为 sharer_appid。
    """

    bind_status: Optional[int] = Field(
        None, description="和机构的绑定状态，0：未绑定 1：已绑定"
    )
    register_status: Optional[int] = Field(None, description="当前推客的注册状态")
    register_business_type: Optional[str] = Field(
        None,
        description="register_status等于 0 或者 1时，调用注册流程时，openBusinessView需要的businessType",
    )
    register_query_string: Optional[str] = Field(
        None, description="注册时需要的queryString参数"
    )
    bind_business_type: Optional[str] = Field(
        None,
        description="bind_status等于0时，调用绑定流程时，openBusinessView需要的businessType",
    )
    bind_query_string: Optional[str] = Field(
        None, description="绑定时需要的queryString参数"
    )
    sharer_app_id: Optional[str] = Field(
        None,
        alias="sharer_appid",
        description="如果推客和机构已经绑定，就返回对应推客的 appid",
    )


class GetBindSharerListSharerInfoList(BaseResponse):
    """推客的绑定参数条目.

    Attributes:
        sharer_app_id: 推客的 appid。协议字段为 sharer_appid。
        bind_time: 绑定时间戳。
        commission_ratio: 分佣比例。
        commission_type: 分佣类型【0：平台分佣 1：机构分佣】。
        nickname: 推客的昵称。
        head_img_url: 推客的头像。
    """

    sharer_app_id: Optional[str] = Field(
        None, alias="sharer_appid", description="推客的 appid"
    )
    bind_time: Optional[int] = Field(None, description="绑定时间戳")
    commission_ratio: Optional[JSONNumber] = Field(None, description="分佣比例")
    commission_type: Optional[int] = Field(
        None, description="分佣类型【0：平台分佣 1：机构分佣】"
    )
    nickname: Optional[str] = Field(None, description="推客的昵称")
    head_img_url: Optional[str] = Field(None, description="推客的头像")


class GetBindSharerListResponse(BaseResponse):
    """获取机构绑定的推客信息的响应数据.

    Attributes:
        sharer_info_list: 推客的绑定参数列表。
        next_key: 分页参数。
    """

    sharer_info_list: Optional[list[GetBindSharerListSharerInfoList]] = Field(
        None, description="推客的绑定参数列表"
    )
    next_key: Optional[str] = Field(None, description="分页参数")


class GetBindShopListShopList(BaseResponse):
    """合作的小店条目.

    Attributes:
        shop_app_id: 小店的 appid。协议字段为 shop_appid。
        bind_time: 绑定时间。
        shop_nickname: 小店的名称。
        shop_head_img: 小店的头像。
    """

    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="小店的 appid"
    )
    bind_time: Optional[int] = Field(None, description="绑定时间")
    shop_nickname: Optional[str] = Field(None, description="小店的名称")
    shop_head_img: Optional[str] = Field(None, description="小店的头像")


class GetBindShopListResponse(BaseResponse):
    """获取合作的小店列表的响应数据.

    Attributes:
        next_key: 下一页的 key。
        shop_list: 合作的小店列表。
        has_more: 是否还有下一页。
    """

    next_key: Optional[str] = Field(None, description="下一页的 key")
    shop_list: Optional[list[GetBindShopListShopList]] = Field(
        None, description="合作的小店列表"
    )
    has_more: Optional[bool] = Field(None, description="否还有下一页")


class GetBindShopPromoterListPromoterList(BaseResponse):
    """合作小店的关联账号条目.

    Attributes:
        promoter_id: 关联账号的id。
        avatar_image_url: 关联账号头像。
        promoter_type: 关联账号类型【1：视频号；4：公众号；5：服务号】； 仅视频号类型有直播和短视频内容。
        promoter_name: 关联账号名称。
    """

    promoter_id: Optional[str] = Field(None, description="关联账号的id")
    avatar_image_url: Optional[str] = Field(None, description="关联账号头像")
    promoter_type: Optional[int] = Field(
        None,
        description="关联账号类型【1：视频号；4：公众号；5：服务号】； 仅视频号类型有直播和短视频内容",
    )
    promoter_name: Optional[str] = Field(None, description="关联账号名称")


class GetBindShopPromoterListResponse(BaseResponse):
    """获取合作小店的关联账号列表的响应数据.

    Attributes:
        next_key: 下一页的 key。
        promoter_list: 合作小店的关联账号列表。
        has_more: 是否还有下一页。
    """

    next_key: Optional[str] = Field(None, description="下一页的 key")
    promoter_list: Optional[list[GetBindShopPromoterListPromoterList]] = Field(
        None, description="合作小店的关联账号列表"
    )
    has_more: Optional[bool] = Field(None, description="是否还有下一页")


class GetBindTalentListTalentList(BaseResponse):
    """合作的带货者条目.

    Attributes:
        talent_app_id: 带货者的id。协议字段为 talent_appid。
        bind_time: 绑定时间。
        talent_nickname: 带货者的昵称。
        talent_head_img: 带货者的头像。
        related_finder_export_name_list: 关联的视频号username。协议字段为 related_finder_exportname_list。
        related_mp_biz_app_id_list: 关联的公众号appid。协议字段为 related_mp_biz_appid_list。
    """

    talent_app_id: Optional[str] = Field(
        None, alias="talent_appid", description="带货者的id"
    )
    bind_time: Optional[int] = Field(None, description="绑定时间")
    talent_nickname: Optional[str] = Field(None, description="带货者的昵称")
    talent_head_img: Optional[str] = Field(None, description="带货者的头像")
    related_finder_export_name_list: Optional[list[str]] = Field(
        None, alias="related_finder_exportname_list", description="关联的视频号username"
    )
    related_mp_biz_app_id_list: Optional[list[str]] = Field(
        None, alias="related_mp_biz_appid_list", description="关联的公众号appid"
    )


class GetBindTalentListResponse(BaseResponse):
    """获取合作的带货者列表的响应数据.

    Attributes:
        next_key: 下一页的 key。
        talent_list: 合作的带货者列表。
        has_more: 是否还有下一页。
    """

    next_key: Optional[str] = Field(None, description="下一页的 key")
    talent_list: Optional[list[GetBindTalentListTalentList]] = Field(
        None, description="合作的带货者列表"
    )
    has_more: Optional[bool] = Field(None, description="是否还有下一页")


class GetPromoterRegisterAndBindStatusRequest(BaseRequest):
    """获取推客的注册状态以及和机构的绑定状态的请求参数.

    Attributes:
        sharer_open_id: 推客在小程序中的 openid。协议字段为 sharer_openid。
        sharer_app_id: 推客在微信电商平台注册的身份标识，和 sharer_openid 二选一。协议字段为 sharer_appid。
        is_simple_register: 是否简易注册。简易注册允许推客使用机构自行分佣；使用平台分佣时，推客须开通商户号作为收款账户。
    """

    sharer_open_id: Optional[str] = Field(
        None, alias="sharer_openid", description="推客在小程序中的 openid。"
    )
    sharer_app_id: Optional[str] = Field(
        None,
        alias="sharer_appid",
        description="推客在微信电商平台注册的身份标识，和 sharer_openid 二选一。",
    )
    is_simple_register: bool = Field(
        description="是否简易注册。简易注册允许推客使用机构自行分佣；使用平台分佣时，推客须开通商户号作为收款账户。"
    )


class SetSharerCommissionInfoRequest(BaseRequest):
    """设置推客的分佣类型和比例的请求参数.

    Attributes:
        sharer_app_id: 推客在微信电商平台注册的身份标识。协议字段为 sharer_appid。
        commission_ratio: 平台分佣时的分佣比例，范围为【100000 - 1000000】，代表【10%-100%】。
        commission_type: 分佣类型【 0：平台分佣， 1:机构自己分佣】。
    """

    sharer_app_id: str = Field(
        alias="sharer_appid", description="推客在微信电商平台注册的身份标识。"
    )
    commission_ratio: int = Field(
        ge=100000,
        le=1000000,
        description="平台分佣时的分佣比例，范围为【100000 - 1000000】，代表【10%-100%】。",
    )
    commission_type: int = Field(
        description="分佣类型【 0：平台分佣， 1:机构自己分佣】。"
    )


class GetBindSharerListRequest(BaseRequest):
    """获取机构绑定的推客信息的请求参数.

    Attributes:
        next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        page_size: 一页获取多少个推客，最大 20。
        sharer_app_id: 查询某个推客，传入推客的appid。协议字段为 sharer_appid。
        sharer_open_id: 查询某个推客，传入推客的小程序openid。协议字段为 sharer_openid。
    """

    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面返回前面一页返回的数据。"
    )
    page_size: int = Field(le=20, description="一页获取多少个推客，最大 20。")
    sharer_app_id: Optional[str] = Field(
        None, alias="sharer_appid", description="查询某个推客，传入推客的appid。"
    )
    sharer_open_id: Optional[str] = Field(
        None,
        alias="sharer_openid",
        description="查询某个推客，传入推客的小程序openid。",
    )


class MmecPromoterHeadSupplierUnbindPromoterRequest(BaseRequest):
    """机构解绑推客的请求参数.

    Attributes:
        sharer_app_id: 推客的appid。协议字段为 sharer_appid。
    """

    sharer_app_id: str = Field(alias="sharer_appid", description="推客的appid。")


class GetBindShopListRequest(BaseRequest):
    """获取合作的小店列表的请求参数.

    Attributes:
        next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        page_size: 一页获取多少个合作小店，最大 10。
    """

    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面返回前面一页返回的数据。"
    )
    page_size: int = Field(le=10, description="一页获取多少个合作小店，最大 10。")


class GetBindShopPromoterListRequest(BaseRequest):
    """获取合作小店的关联账号列表的请求参数.

    Attributes:
        next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        page_size: 一页获取多少个关联账号，最大 10。
        shop_app_id: 小店appid。协议字段为 shop_appid。
    """

    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面返回前面一页返回的数据。"
    )
    page_size: int = Field(le=10, description="一页获取多少个关联账号，最大 10。")
    shop_app_id: str = Field(alias="shop_appid", description="小店appid。")


class GetBindTalentListRequest(BaseRequest):
    """获取合作的带货者列表的请求参数.

    Attributes:
        next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        page_size: 一页获取多少个合作带货者，最大 10。
        talent_app_id: 查询某个合作的带货者 appid。协议字段为 talent_appid。
    """

    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面返回前面一页返回的数据。"
    )
    page_size: int = Field(le=10, description="一页获取多少个合作带货者，最大 10。")
    talent_app_id: Optional[str] = Field(
        None, alias="talent_appid", description="查询某个合作的带货者 appid。"
    )
