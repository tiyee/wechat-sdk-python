from typing import List, Optional, Union

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetWindowAuthAuthInfo(BaseResponse):
    auth_url: Optional[str] = Field(None, description="授权链接")
    auth_wxa_username: Optional[str] = Field(None, description="小程序name")
    auth_wxa_app_id: Optional[str] = Field(
        None, alias="auth_wxa_appid", description="appid"
    )
    auth_wxa_path: Optional[str] = Field(None, description="授权路径")


class GetWindowAuthResponse(BaseResponse):
    auth_info: Optional[GetWindowAuthAuthInfo] = Field(None, description="授权链接信息")
    open_finder_id: Optional[str] = Field(
        None, alias="openfinderid", description="视频号openfinderid"
    )
    open_talent_id: Optional[str] = Field(
        None, alias="opentalentid", description="达人绑定的带货助手平台的opentalentid"
    )


class GetWindowAuthStatusResponse(BaseResponse):
    window_auth_status: Optional[int] = Field(
        None, description="是否授权，0: 未授权, 1: 已授权"
    )
    open_finder_id: Optional[str] = Field(
        None, alias="openfinderid", description="对应的 openfinderid"
    )
    open_talent_id: Optional[str] = Field(
        None, alias="opentalentid", description="对应的 opentalentid"
    )
    nickname: Optional[str] = Field(None, description="达人昵称")
    head_img_url: Optional[str] = Field(None, description="达人头像")


class GetWindowDetailProductDetailProductInfoDescInfo(BaseResponse):
    imgs: Optional[list[str]] = Field(
        None, max_length=20, description="商品详情图片(最多20张)"
    )
    desc: Optional[str] = Field(None, description="商品详情文字")


class GetWindowDetailProductDetailProductInfoCats(BaseResponse):
    cat_id: Optional[Union[int, str]] = Field(None, description="类目id")


class GetWindowDetailProductDetailProductInfoCatsV2(BaseResponse):
    cat_id: Optional[Union[int, str]] = Field(None, description="类目id")


class GetWindowDetailProductDetailProductInfo(BaseResponse):
    title: Optional[str] = Field(None, description="标题")
    sub_title: Optional[str] = Field(None, description="副标题")
    head_imgs: Optional[list[str]] = Field(
        None, max_length=9, description="主图，多张，列表，最多9张，每张不超过2MB"
    )
    desc_info: Optional[GetWindowDetailProductDetailProductInfoDescInfo] = Field(
        None, description="商品详情信息，如商品详情图片，商品详情文字"
    )
    cats: Optional[list[GetWindowDetailProductDetailProductInfoCats]] = Field(
        None, description="类目信息"
    )
    cats_v2: Optional[list[GetWindowDetailProductDetailProductInfoCatsV2]] = Field(
        None, description="新类目树--类目信息"
    )
    product_promotion_link: Optional[str] = Field(
        None, description="用于在小程序跳转小店场景添加商品时传递跟佣信息"
    )


class GetWindowDetailProductDetail(BaseResponse):
    app_id: Optional[str] = Field(None, alias="appid", description="所属小店appid")
    product_id: Optional[Union[str, int]] = Field(None, description="商品id")
    product_info: Optional[GetWindowDetailProductDetailProductInfo] = Field(
        None, description="商品内容"
    )


class GetWindowDetailResponse(BaseResponse):
    product_detail: Optional[GetWindowDetailProductDetail] = Field(
        None, description="商品所有信息"
    )


class GetAllWindowList(BaseResponse):
    app_id: Optional[str] = Field(None, alias="appid", description="机构appid")
    product_id: Optional[int] = Field(None, description="机构商品ID")
    product_window_id: Optional[int] = Field(
        None, description="商品在橱窗的ID，用来移除橱窗操作"
    )
    is_operation_allowed: Optional[bool] = Field(
        None, description="是否有操作权限，true-可操作"
    )


class GetAllWindowResponse(BaseResponse):
    list: Optional[List[GetAllWindowList]] = Field(None, description="商品概要列表")
    next_offset: Optional[int] = Field(None, description="下一页的位置")
    has_more: Optional[bool] = Field(None, description="后面是否还有商品")
    total_num: Optional[int] = Field(None, description="商品总数")


class AddWindowRequest(BaseRequest):
    finder_id: Optional[str] = Field(
        None, description="视频号finder_id，未填openfinderid时必填，后续废弃。"
    )
    product_id: int = Field(description="原始商品ID。")
    open_finder_id: Optional[str] = Field(
        None,
        alias="openfinderid",
        description="视频号openfinderid，操作达人视频号橱窗时必填，和opentalentid二选一。",
    )
    is_hide_for_window: Optional[bool] = Field(
        False, description="是否需要在个人橱窗页隐藏 (默认为false)。"
    )
    product_link: Optional[str] = Field(
        None,
        description="机构商品须传联盟商品链接，取对应合作商品或达人佣金计划返回的 head_supplier_item_link。",
    )
    open_talent_id: Optional[str] = Field(
        None,
        alias="opentalentid",
        description="带货达人opentalentid，操作达人带货助手橱窗时必填，和openfinderid二选一。",
    )


class GetWindowAuthRequest(BaseRequest):
    finder_id: Optional[str] = Field(None, description="视频号finder_id【三选一】。")
    open_id: Optional[str] = Field(
        None,
        alias="openid",
        description="小程序用户openid，需在机构端绑定小程序【三选一】。",
    )
    talent_app_id: Optional[str] = Field(
        None, alias="talent_appid", description="带货达人appid，【三选一】。"
    )


class GetWindowAuthStatusRequest(BaseRequest):
    finder_id: Optional[str] = Field(
        None,
        description="视频号finder_id，登录视频号助手可以获取，未填openfinderid时必填，后续废弃。",
    )
    open_finder_id: Optional[str] = Field(
        None, alias="openfinderid", description="视频号openfinderid，【四选一】。"
    )
    talent_app_id: Optional[str] = Field(
        None, alias="talent_appid", description="带货达人appid，【四选一】。"
    )
    open_talent_id: Optional[str] = Field(
        None, alias="opentalentid", description="带货达人opentalentid，【四选一】。"
    )


class GetWindowDetailRequest(BaseRequest):
    app_id: Optional[str] = Field(None, alias="appid", description="调用账号的 AppID")
    finder_id: Optional[str] = Field(
        None, description="视频号finder_id，未填openfinderid时必填，后续废弃。"
    )
    product_id: Optional[int] = Field(
        None,
        description="商品id，和product_window_id二选一，可从查询橱窗上机构商品列表接口中获取。",
    )
    open_finder_id: Optional[str] = Field(
        None,
        alias="openfinderid",
        description="视频号openfinderid，操作达人视频号橱窗时必填，和opentalentid二选一。",
    )
    product_window_id: Optional[int] = Field(
        None,
        description="橱窗商品ID，和product_id二选一【推荐使用】，可从查询橱窗上机构商品列表接口中获取。",
    )
    open_talent_id: Optional[str] = Field(
        None,
        alias="opentalentid",
        description="带货达人opentalentid，操作达人带货助手橱窗时必填，和openfinderid二选一。",
    )


class GetAllWindowRequest(BaseRequest):
    finder_id: Optional[str] = Field(
        None, description="视频号finder_id,未填openfinderid时必填，后续废弃。"
    )
    offset: int = Field(ge=0, description="起始位置（从0开始）。")
    page_size: Optional[int] = Field(
        100, le=500, description="每页数量(默认100, 最大500)。"
    )
    need_total_num: Optional[bool] = Field(
        False, description="是否需要返回橱窗上机构商品总数，默认为false。"
    )
    open_finder_id: Optional[str] = Field(
        None,
        alias="openfinderid",
        description="带货达人opentalentid，操作达人带货助手橱窗时必填，和openfinderid二选一。",
    )
    is_get_all: Optional[bool] = Field(
        False, description="是否需要查询达人所有橱窗商品，默认为false。"
    )
    open_talent_id: Optional[str] = Field(
        None,
        alias="opentalentid",
        description="视频号openfinderid，操作达人视频号橱窗时必填，和opentalentid二选一。",
    )


class RemoveWindowRequest(BaseRequest):
    finder_id: Optional[str] = Field(
        None, description="视频号finder_id，未填openfinderid时必填，后续废弃。"
    )
    product_id: Optional[int] = Field(
        None,
        description="商品id，和product_window_id二选一，可从查询橱窗上机构商品列表接口中获取。",
    )
    open_finder_id: Optional[str] = Field(
        None,
        alias="openfinderid",
        description="视频号openfinderid，操作达人视频号橱窗时必填，和opentalentid二选一。",
    )
    product_window_id: Optional[int] = Field(
        None,
        description="橱窗商品ID，和product_id二选一【推荐使用】，可从查询橱窗上机构商品列表接口中获取。",
    )
    open_talent_id: Optional[str] = Field(
        None,
        alias="opentalentid",
        description="带货达人opentalentid，操作达人带货助手橱窗时必填，和openfinderid二选一。",
    )
