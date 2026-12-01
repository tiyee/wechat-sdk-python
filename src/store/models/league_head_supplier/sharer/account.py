from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetPromoterRegisterAndBindStatusResponse(BaseResponse):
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
    sharer_info_list: Optional[list[GetBindSharerListSharerInfoList]] = Field(
        None, description="推客的绑定参数列表"
    )
    next_key: Optional[str] = Field(None, description="分页参数")


class GetBindShopListShopList(BaseResponse):
    shop_app_id: Optional[str] = Field(
        None, alias="shop_appid", description="小店的 appid"
    )
    bind_time: Optional[int] = Field(None, description="绑定时间")
    shop_nickname: Optional[str] = Field(None, description="小店的名称")
    shop_head_img: Optional[str] = Field(None, description="小店的头像")


class GetBindShopListResponse(BaseResponse):
    next_key: Optional[str] = Field(None, description="下一页的 key")
    shop_list: Optional[list[GetBindShopListShopList]] = Field(
        None, description="合作的小店列表"
    )
    has_more: Optional[bool] = Field(None, description="否还有下一页")


class GetBindShopPromoterListPromoterList(BaseResponse):
    promoter_id: Optional[str] = Field(None, description="关联账号的id")
    avatar_image_url: Optional[str] = Field(None, description="关联账号头像")
    promoter_type: Optional[int] = Field(
        None,
        description="关联账号类型【1：视频号；4：公众号；5：服务号】； 仅视频号类型有直播和短视频内容",
    )
    promoter_name: Optional[str] = Field(None, description="关联账号名称")


class GetBindShopPromoterListResponse(BaseResponse):
    next_key: Optional[str] = Field(None, description="下一页的 key")
    promoter_list: Optional[list[GetBindShopPromoterListPromoterList]] = Field(
        None, description="合作小店的关联账号列表"
    )
    has_more: Optional[bool] = Field(None, description="是否还有下一页")


class GetBindTalentListTalentList(BaseResponse):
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
    next_key: Optional[str] = Field(None, description="下一页的 key")
    talent_list: Optional[list[GetBindTalentListTalentList]] = Field(
        None, description="合作的带货者列表"
    )
    has_more: Optional[bool] = Field(None, description="是否还有下一页")


class GetPromoterRegisterAndBindStatusRequest(BaseRequest):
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
    sharer_app_id: str = Field(alias="sharer_appid", description="推客的appid。")


class GetBindShopListRequest(BaseRequest):
    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面返回前面一页返回的数据。"
    )
    page_size: int = Field(le=10, description="一页获取多少个合作小店，最大 10。")


class GetBindShopPromoterListRequest(BaseRequest):
    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面返回前面一页返回的数据。"
    )
    page_size: int = Field(le=10, description="一页获取多少个关联账号，最大 10。")
    shop_app_id: str = Field(alias="shop_appid", description="小店appid。")


class GetBindTalentListRequest(BaseRequest):
    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面返回前面一页返回的数据。"
    )
    page_size: int = Field(le=10, description="一页获取多少个合作带货者，最大 10。")
    talent_app_id: Optional[str] = Field(
        None, alias="talent_appid", description="查询某个合作的带货者 appid。"
    )
