from typing import Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetLiveProtectionQrCodeResponse(BaseResponse):
    qr_code_url: Optional[str] = Field(
        None, alias="qrcode_url", description="二维码的 url"
    )


class GetLiveCommissionProductListProductList(BaseResponse):
    product_id: Optional[int] = Field(None, description="商品 id")
    product_name: Optional[str] = Field(None, description="商品名称")
    product_img_url: Optional[str] = Field(None, description="商品的图片 url")
    product_price: Optional[int] = Field(None, description="商品售价【单位：分】")
    predict_commission_amount: Optional[int] = Field(
        None, description="机构预估可得佣金金额【单位：分】"
    )


class GetLiveCommissionProductListResponse(BaseResponse):
    next_key: Optional[str] = Field(None, description="下一页的 key")
    has_more: Optional[bool] = Field(None, description="是否还有下一页")
    product_list: Optional[list[GetLiveCommissionProductListProductList]] = Field(
        None, description="商品列表"
    )


class GetLiveNoticeRecordListLiveNoticeRecordList(BaseResponse):
    notice_id: Optional[str] = Field(None, description="预约 id")
    description: Optional[str] = Field(None, description="预约描述")
    start_time: Optional[int] = Field(None, description="预约对应的开播时间")


class GetLiveNoticeRecordListResponse(BaseResponse):
    live_notice_record_list: Optional[
        list[GetLiveNoticeRecordListLiveNoticeRecordList]
    ] = Field(None, description="直播预约数据")


class GetLiveNoticeRecordQrCodeResponse(BaseResponse):
    qr_code_url: Optional[str] = Field(
        None, alias="qrcode_url", description="二维码的 url"
    )


class GetLiveNoticeReservationInfoResponse(BaseResponse):
    count: Optional[int] = Field(None, description="预约人数")


class GetLiveRecordListLiveRecordList(BaseResponse):
    export_id: Optional[str] = Field(None, description="直播 id")
    description: Optional[str] = Field(None, description="直播描述")
    promoter_share_link: Optional[str] = Field(
        None, description="内嵌直播卡片时需要的推广参数"
    )


class GetLiveRecordListResponse(BaseResponse):
    live_record_list: Optional[list[GetLiveRecordListLiveRecordList]] = Field(
        None, description="当前直播的直播数据"
    )


class GetLiveRecordQrCodeResponse(BaseResponse):
    qr_code_url: Optional[str] = Field(
        None, alias="qrcode_url", description="二维码的 url"
    )


class GetShopLiveCommissionProductListProductList(BaseResponse):
    product_id: Optional[int] = Field(None, description="商品 id")
    product_name: Optional[str] = Field(None, description="商品名称")
    product_img_url: Optional[str] = Field(None, description="商品的图片 url")
    product_price: Optional[int] = Field(None, description="商品售价【单位：分】")
    predict_commission_amount: Optional[JSONNumber] = Field(
        None, description="机构预估可得佣金金额"
    )
    commission_rate: Optional[JSONNumber] = Field(None, description="商品的佣金比例")


class GetShopLiveCommissionProductListResponse(BaseResponse):
    next_key: Optional[str] = Field(None, description="下一页的 key")
    product_list: Optional[list[GetShopLiveCommissionProductListProductList]] = Field(
        None, description="商品列表"
    )
    has_more: Optional[bool] = Field(None, description="是否还有下一页")


class GetShopLiveNoticeRecordListResponse(BaseResponse):
    live_notice_record_list: Optional[
        list[GetLiveNoticeRecordListLiveNoticeRecordList]
    ] = Field(None, description="直播预约数据")


class GetShopLiveNoticeRecordQrCodeResponse(BaseResponse):
    qr_code_url: Optional[str] = Field(
        None, alias="qrcode_url", description="二维码的 url"
    )


class GetShopLiveRecordListResponse(BaseResponse):
    live_record_list: Optional[list[GetLiveRecordListLiveRecordList]] = Field(
        None, description="前直播的直播数据"
    )


class GetShopLiveRecordQrCodeResponse(BaseResponse):
    qr_code_url: Optional[str] = Field(
        None, alias="qrcode_url", description="二维码的 url"
    )


class GetShopLiveNoticePromoterShareLinkResponse(BaseResponse):
    promoter_share_link: Optional[str] = Field(None, description="推广参数")


class GetLiveNoticePromoterShareLinkResponse(BaseResponse):
    promoter_share_link: Optional[str] = Field(None, description="推广参数")


class GetLiveNoticeStatsResponse(BaseResponse):
    notice_count: Optional[int] = Field(None, description="预约人次")
    notice_user_count: Optional[int] = Field(
        None, description="预约人数（同一用户算一次）"
    )
    join_count: Optional[int] = Field(None, description="进直播人次")
    join_user_count: Optional[int] = Field(
        None, description="进直播人数（同一用户算一次）"
    )


class GetPromoterLiveStatsResponse(BaseResponse):
    share_count: Optional[int] = Field(None, description="转发人次")
    share_user_count: Optional[int] = Field(
        None, description="转发人数（同一用户算一次）"
    )
    join_count: Optional[int] = Field(None, description="进直播人次")
    join_user_count: Optional[int] = Field(
        None, description="进直播人数（同一用户算一次）"
    )


class GetLiveCommissionProductListRequest(BaseRequest):
    talent_app_id: str = Field(alias="talent_appid", description="带货者的 appid。")
    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面返回前面一页返回的数据。"
    )
    page_size: int = Field(le=10, description="一页获取多少个商品，最大 10。")


class GetLiveNoticeRecordListRequest(BaseRequest):
    talent_app_id: str = Field(alias="talent_appid", description="带货者的 appid。")


class GetLiveNoticeRecordQrCodeRequest(BaseRequest):
    talent_app_id: str = Field(alias="talent_appid", description="带货者的 appid。")
    notice_id: str = Field(description="直播预约 id。")
    sharer_app_id: str = Field(alias="sharer_appid", description="推客的 appid。")


class GetLiveNoticeReservationInfoRequest(BaseRequest):
    live_notice_id: str = Field(description="直播预约id。")
    sharer_app_id: str = Field(alias="sharer_appid", description="推客 appid。")


class GetLiveRecordListRequest(BaseRequest):
    talent_app_id: str = Field(alias="talent_appid", description="带货者的 appid。")
    mini_program_app_id: str = Field(
        alias="mini_program_appid",
        description="需要挂载的小程序appid【要和机构绑定】。",
    )
    sharer_app_id: Optional[str] = Field(
        None,
        alias="sharer_appid",
        description="推客appid【为了生成某个推客推广的 link】。",
    )


class GetLiveRecordQrCodeRequest(BaseRequest):
    talent_app_id: str = Field(alias="talent_appid", description="带货者的 appid。")
    export_id: str = Field(description="直播 id。")
    sharer_app_id: str = Field(alias="sharer_appid", description="推客的 appid。")


class GetShopLiveCommissionProductListRequest(BaseRequest):
    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面返回前面一页返回的数据。"
    )
    page_size: int = Field(le=10, description="一页获取多少个商品，最大 10。")
    shop_app_id: str = Field(alias="shop_appid", description="小店的 appid。")
    promoter_id: str = Field(
        description="关联账号的id，可从获取合作小店的关联账号列表中获取。"
    )
    promoter_type: int = Field(description="关联账号类型【需要是视频号】。")


class GetShopLiveNoticeRecordListRequest(BaseRequest):
    shop_app_id: str = Field(alias="shop_appid", description="小店的 appid。")
    promoter_id: str = Field(
        description="关联账号的id，可从获取合作小店的关联账号列表中获取。"
    )
    promoter_type: int = Field(description="关联账号类型【需要是视频号】。")


class GetShopLiveNoticeRecordQrCodeRequest(BaseRequest):
    shop_app_id: str = Field(alias="shop_appid", description="小店的 appid。")
    promoter_id: str = Field(
        description="关联账号的id，可从获取合作小店的关联账号列表中获取。"
    )
    notice_id: str = Field(description="直播预约 id。")
    sharer_app_id: str = Field(alias="sharer_appid", description="推客的 appid。")
    promoter_type: int = Field(description="关联账号类型【需要是视频号】。")


class GetShopLiveRecordListRequest(BaseRequest):
    shop_app_id: str = Field(alias="shop_appid", description="小店的 appid。")
    promoter_id: str = Field(
        description="关联账号的id，可从获取合作小店的关联账号列表中获取。"
    )
    mini_program_app_id: str = Field(
        alias="mini_program_appid",
        description="需要挂载的小程序appid【要和机构绑定】。",
    )
    sharer_app_id: Optional[str] = Field(
        None,
        alias="sharer_appid",
        description="推客appid【为了生成某个推客推广的 link】。",
    )
    promoter_type: int = Field(description="关联账号类型【需要是视频号】。")


class GetShopLiveRecordQrCodeRequest(BaseRequest):
    shop_app_id: str = Field(alias="shop_appid", description="小店的 appid。")
    promoter_id: str = Field(
        description="关联账号的id，可从获取合作小店的关联账号列表中获取。"
    )
    export_id: str = Field(description="直播 id。")
    sharer_app_id: str = Field(alias="sharer_appid", description="推客的 appid。")
    promoter_type: int = Field(description="关联账号类型【需要是视频号】。")


class GetShopLiveNoticePromoterShareLinkRequest(BaseRequest):
    shop_app_id: str = Field(alias="shop_appid", description="小店的 appid。")
    promoter_id: str = Field(
        description="关联账号的id，可从获取合作小店的关联账号列表中获取。"
    )
    promoter_type: int = Field(description="关联账号类型【需要是视频号】。")
    notice_id: str = Field(description="直播预约 id。")
    sharer_app_id: str = Field(alias="sharer_appid", description="推客的 appid。")


class GetLiveNoticePromoterShareLinkRequest(BaseRequest):
    mini_program_app_id: str = Field(
        alias="mini_program_appid",
        description="需要挂在的小程序 appid【需要和机构绑定】。",
    )
    notice_id: str = Field(description="直播预约id。")
    talent_app_id: str = Field(alias="talent_appid", description="带货者的 appid。")
    sharer_app_id: str = Field(alias="sharer_appid", description="推客appid。")


class GetLiveNoticeStatsRequest(BaseRequest):
    sharer_app_id: str = Field(alias="sharer_appid", description="推客appid。")
    live_notice_id: str = Field(description="直播预告ID。")
    start_time: int = Field(description="开始时间戳(秒)。")
    end_time: int = Field(description="结束时间戳(秒)。")


class GetPromoterLiveStatsRequest(BaseRequest):
    sharer_app_id: str = Field(alias="sharer_appid", description="推客appid。")
    live_id: str = Field(description="直播ID。")
    start_time: int = Field(description="查询范围的开始时间戳(秒)。")
    end_time: int = Field(description="查询范围的结束时间戳(秒)。")
