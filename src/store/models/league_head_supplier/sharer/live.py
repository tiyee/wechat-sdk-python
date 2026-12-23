"""微信小店分享员直播的数据模型."""

from typing import Optional

from pydantic import Field

from .....core.models import BaseRequest, BaseResponse, JSONNumber
from .....core.models import StatusResponse as StatusResponse


class GetLiveProtectionQrCodeResponse(BaseResponse):
    """获取直播大场保护的提报二维码的响应数据.

    Attributes:
        qr_code_url: 二维码的 url。协议字段为 qrcode_url。
    """

    qr_code_url: Optional[str] = Field(
        None, alias="qrcode_url", description="二维码的 url"
    )


class GetLiveCommissionProductListProductList(BaseResponse):
    """商品条目.

    Attributes:
        product_id: 商品 id。
        product_name: 商品名称。
        product_img_url: 商品的图片 url。
        product_price: 商品售价【单位：分】。
        predict_commission_amount: 机构预估可得佣金金额【单位：分】。
    """

    product_id: Optional[int] = Field(None, description="商品 id")
    product_name: Optional[str] = Field(None, description="商品名称")
    product_img_url: Optional[str] = Field(None, description="商品的图片 url")
    product_price: Optional[int] = Field(None, description="商品售价【单位：分】")
    predict_commission_amount: Optional[int] = Field(
        None, description="机构预估可得佣金金额【单位：分】"
    )


class GetLiveCommissionProductListResponse(BaseResponse):
    """获取某个带货者当前直播的带货商品列表的响应数据.

    Attributes:
        next_key: 下一页的 key。
        has_more: 是否还有下一页。
        product_list: 商品列表。
    """

    next_key: Optional[str] = Field(None, description="下一页的 key")
    has_more: Optional[bool] = Field(None, description="是否还有下一页")
    product_list: Optional[list[GetLiveCommissionProductListProductList]] = Field(
        None, description="商品列表"
    )


class GetLiveNoticeRecordListLiveNoticeRecordList(BaseResponse):
    """直播预约数据条目.

    Attributes:
        notice_id: 预约 id。
        description: 预约描述。
        start_time: 预约对应的开播时间。
    """

    notice_id: Optional[str] = Field(None, description="预约 id")
    description: Optional[str] = Field(None, description="预约描述")
    start_time: Optional[int] = Field(None, description="预约对应的开播时间")


class GetLiveNoticeRecordListResponse(BaseResponse):
    """获取带货者的直播预约列表的响应数据.

    Attributes:
        live_notice_record_list: 直播预约数据。
    """

    live_notice_record_list: Optional[
        list[GetLiveNoticeRecordListLiveNoticeRecordList]
    ] = Field(None, description="直播预约数据")


class GetLiveNoticeRecordQrCodeResponse(BaseResponse):
    """为某个推客生成单个直播预约的推广二维码的响应数据.

    Attributes:
        qr_code_url: 二维码的 url。协议字段为 qrcode_url。
    """

    qr_code_url: Optional[str] = Field(
        None, alias="qrcode_url", description="二维码的 url"
    )


class GetLiveNoticeReservationInfoResponse(BaseResponse):
    """获取直播预约的单个推客的推广预约人数的响应数据.

    Attributes:
        count: 预约人数。
    """

    count: Optional[int] = Field(None, description="预约人数")


class GetLiveRecordListLiveRecordList(BaseResponse):
    """前直播的直播数据条目.

    Attributes:
        export_id: 直播 id。
        description: 直播描述。
        promoter_share_link: 内嵌直播卡片时需要的推广参数。
    """

    export_id: Optional[str] = Field(None, description="直播 id")
    description: Optional[str] = Field(None, description="直播描述")
    promoter_share_link: Optional[str] = Field(
        None, description="内嵌直播卡片时需要的推广参数"
    )


class GetLiveRecordListResponse(BaseResponse):
    """获取带货者的直播列表的响应数据.

    Attributes:
        live_record_list: 当前直播的直播数据。
    """

    live_record_list: Optional[list[GetLiveRecordListLiveRecordList]] = Field(
        None, description="当前直播的直播数据"
    )


class GetLiveRecordQrCodeResponse(BaseResponse):
    """为某个推客生成单个直播的推广二维码的响应数据.

    Attributes:
        qr_code_url: 二维码的 url。协议字段为 qrcode_url。
    """

    qr_code_url: Optional[str] = Field(
        None, alias="qrcode_url", description="二维码的 url"
    )


class GetShopLiveCommissionProductListProductList(BaseResponse):
    """商品条目.

    Attributes:
        product_id: 商品 id。
        product_name: 商品名称。
        product_img_url: 商品的图片 url。
        product_price: 商品售价【单位：分】。
        predict_commission_amount: 机构预估可得佣金金额。
        commission_rate: 商品的佣金比例。
    """

    product_id: Optional[int] = Field(None, description="商品 id")
    product_name: Optional[str] = Field(None, description="商品名称")
    product_img_url: Optional[str] = Field(None, description="商品的图片 url")
    product_price: Optional[int] = Field(None, description="商品售价【单位：分】")
    predict_commission_amount: Optional[JSONNumber] = Field(
        None, description="机构预估可得佣金金额"
    )
    commission_rate: Optional[JSONNumber] = Field(None, description="商品的佣金比例")


class GetShopLiveCommissionProductListResponse(BaseResponse):
    """获取小店关联账号的当前直播的自营商品列表的响应数据.

    Attributes:
        next_key: 下一页的 key。
        product_list: 商品列表。
        has_more: 是否还有下一页。
    """

    next_key: Optional[str] = Field(None, description="下一页的 key")
    product_list: Optional[list[GetShopLiveCommissionProductListProductList]] = Field(
        None, description="商品列表"
    )
    has_more: Optional[bool] = Field(None, description="是否还有下一页")


class GetShopLiveNoticeRecordListResponse(BaseResponse):
    """获取小店关联账号的预约直播列表的响应数据.

    Attributes:
        live_notice_record_list: 直播预约数据。
    """

    live_notice_record_list: Optional[
        list[GetLiveNoticeRecordListLiveNoticeRecordList]
    ] = Field(None, description="直播预约数据")


class GetShopLiveNoticeRecordQrCodeResponse(BaseResponse):
    """为推客生成小店关联账号直播预约的推广二维码的响应数据.

    Attributes:
        qr_code_url: 二维码的 url。协议字段为 qrcode_url。
    """

    qr_code_url: Optional[str] = Field(
        None, alias="qrcode_url", description="二维码的 url"
    )


class GetShopLiveRecordListResponse(BaseResponse):
    """获取小店关联账号的直播列表的响应数据.

    Attributes:
        live_record_list: 前直播的直播数据。
    """

    live_record_list: Optional[list[GetLiveRecordListLiveRecordList]] = Field(
        None, description="前直播的直播数据"
    )


class GetShopLiveRecordQrCodeResponse(BaseResponse):
    """为推客生成小店关联账号直播的推广二维码的响应数据.

    Attributes:
        qr_code_url: 二维码的 url。协议字段为 qrcode_url。
    """

    qr_code_url: Optional[str] = Field(
        None, alias="qrcode_url", description="二维码的 url"
    )


class GetShopLiveNoticePromoterShareLinkResponse(BaseResponse):
    """为推客获取小店关联账号直播预约的推广参数的响应数据.

    Attributes:
        promoter_share_link: 推广参数。
    """

    promoter_share_link: Optional[str] = Field(None, description="推广参数")


class GetLiveNoticePromoterShareLinkResponse(BaseResponse):
    """生成某个带货者的用于直播预约的推广参数的响应数据.

    Attributes:
        promoter_share_link: 推广参数。
    """

    promoter_share_link: Optional[str] = Field(None, description="推广参数")


class GetLiveNoticeStatsResponse(BaseResponse):
    """获取直播预告推广统计数据的响应数据.

    Attributes:
        notice_count: 预约人次。
        notice_user_count: 预约人数（同一用户算一次）。
        join_count: 进直播人次。
        join_user_count: 进直播人数（同一用户算一次）。
    """

    notice_count: Optional[int] = Field(None, description="预约人次")
    notice_user_count: Optional[int] = Field(
        None, description="预约人数（同一用户算一次）"
    )
    join_count: Optional[int] = Field(None, description="进直播人次")
    join_user_count: Optional[int] = Field(
        None, description="进直播人数（同一用户算一次）"
    )


class GetPromoterLiveStatsResponse(BaseResponse):
    """获取直播推广统计数据的响应数据.

    Attributes:
        share_count: 转发人次。
        share_user_count: 转发人数（同一用户算一次）。
        join_count: 进直播人次。
        join_user_count: 进直播人数（同一用户算一次）。
    """

    share_count: Optional[int] = Field(None, description="转发人次")
    share_user_count: Optional[int] = Field(
        None, description="转发人数（同一用户算一次）"
    )
    join_count: Optional[int] = Field(None, description="进直播人次")
    join_user_count: Optional[int] = Field(
        None, description="进直播人数（同一用户算一次）"
    )


class GetLiveCommissionProductListRequest(BaseRequest):
    """获取某个带货者当前直播的带货商品列表的请求参数.

    Attributes:
        talent_app_id: 带货者的 appid。协议字段为 talent_appid。
        next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        page_size: 一页获取多少个商品，最大 10。
    """

    talent_app_id: str = Field(alias="talent_appid", description="带货者的 appid。")
    next_key: Optional[str] = Field(
        None, description="分页参数，第一页为空，后面返回前面一页返回的数据。"
    )
    page_size: int = Field(le=10, description="一页获取多少个商品，最大 10。")


class GetLiveNoticeRecordListRequest(BaseRequest):
    """获取带货者的直播预约列表的请求参数.

    Attributes:
        talent_app_id: 带货者的 appid。协议字段为 talent_appid。
    """

    talent_app_id: str = Field(alias="talent_appid", description="带货者的 appid。")


class GetLiveNoticeRecordQrCodeRequest(BaseRequest):
    """为某个推客生成单个直播预约的推广二维码的请求参数.

    Attributes:
        talent_app_id: 带货者的 appid。协议字段为 talent_appid。
        notice_id: 直播预约 id。
        sharer_app_id: 推客的 appid。协议字段为 sharer_appid。
    """

    talent_app_id: str = Field(alias="talent_appid", description="带货者的 appid。")
    notice_id: str = Field(description="直播预约 id。")
    sharer_app_id: str = Field(alias="sharer_appid", description="推客的 appid。")


class GetLiveNoticeReservationInfoRequest(BaseRequest):
    """获取直播预约的单个推客的推广预约人数的请求参数.

    Attributes:
        live_notice_id: 直播预约id。
        sharer_app_id: 推客 appid。协议字段为 sharer_appid。
    """

    live_notice_id: str = Field(description="直播预约id。")
    sharer_app_id: str = Field(alias="sharer_appid", description="推客 appid。")


class GetLiveRecordListRequest(BaseRequest):
    """获取带货者的直播列表的请求参数.

    Attributes:
        talent_app_id: 带货者的 appid。协议字段为 talent_appid。
        mini_program_app_id: 需要挂载的小程序appid【要和机构绑定】。协议字段为 mini_program_appid。
        sharer_app_id: 推客appid【为了生成某个推客推广的 link】。协议字段为 sharer_appid。
    """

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
    """为某个推客生成单个直播的推广二维码的请求参数.

    Attributes:
        talent_app_id: 带货者的 appid。协议字段为 talent_appid。
        export_id: 直播 id。
        sharer_app_id: 推客的 appid。协议字段为 sharer_appid。
    """

    talent_app_id: str = Field(alias="talent_appid", description="带货者的 appid。")
    export_id: str = Field(description="直播 id。")
    sharer_app_id: str = Field(alias="sharer_appid", description="推客的 appid。")


class GetShopLiveCommissionProductListRequest(BaseRequest):
    """获取小店关联账号的当前直播的自营商品列表的请求参数.

    Attributes:
        next_key: 分页参数，第一页为空，后面返回前面一页返回的数据。
        page_size: 一页获取多少个商品，最大 10。
        shop_app_id: 小店的 appid。协议字段为 shop_appid。
        promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        promoter_type: 关联账号类型【需要是视频号】。
    """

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
    """获取小店关联账号的预约直播列表的请求参数.

    Attributes:
        shop_app_id: 小店的 appid。协议字段为 shop_appid。
        promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        promoter_type: 关联账号类型【需要是视频号】。
    """

    shop_app_id: str = Field(alias="shop_appid", description="小店的 appid。")
    promoter_id: str = Field(
        description="关联账号的id，可从获取合作小店的关联账号列表中获取。"
    )
    promoter_type: int = Field(description="关联账号类型【需要是视频号】。")


class GetShopLiveNoticeRecordQrCodeRequest(BaseRequest):
    """为推客生成小店关联账号直播预约的推广二维码的请求参数.

    Attributes:
        shop_app_id: 小店的 appid。协议字段为 shop_appid。
        promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        notice_id: 直播预约 id。
        sharer_app_id: 推客的 appid。协议字段为 sharer_appid。
        promoter_type: 关联账号类型【需要是视频号】。
    """

    shop_app_id: str = Field(alias="shop_appid", description="小店的 appid。")
    promoter_id: str = Field(
        description="关联账号的id，可从获取合作小店的关联账号列表中获取。"
    )
    notice_id: str = Field(description="直播预约 id。")
    sharer_app_id: str = Field(alias="sharer_appid", description="推客的 appid。")
    promoter_type: int = Field(description="关联账号类型【需要是视频号】。")


class GetShopLiveRecordListRequest(BaseRequest):
    """获取小店关联账号的直播列表的请求参数.

    Attributes:
        shop_app_id: 小店的 appid。协议字段为 shop_appid。
        promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        mini_program_app_id: 需要挂载的小程序appid【要和机构绑定】。协议字段为 mini_program_appid。
        sharer_app_id: 推客appid【为了生成某个推客推广的 link】。协议字段为 sharer_appid。
        promoter_type: 关联账号类型【需要是视频号】。
    """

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
    """为推客生成小店关联账号直播的推广二维码的请求参数.

    Attributes:
        shop_app_id: 小店的 appid。协议字段为 shop_appid。
        promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        export_id: 直播 id。
        sharer_app_id: 推客的 appid。协议字段为 sharer_appid。
        promoter_type: 关联账号类型【需要是视频号】。
    """

    shop_app_id: str = Field(alias="shop_appid", description="小店的 appid。")
    promoter_id: str = Field(
        description="关联账号的id，可从获取合作小店的关联账号列表中获取。"
    )
    export_id: str = Field(description="直播 id。")
    sharer_app_id: str = Field(alias="sharer_appid", description="推客的 appid。")
    promoter_type: int = Field(description="关联账号类型【需要是视频号】。")


class GetShopLiveNoticePromoterShareLinkRequest(BaseRequest):
    """为推客获取小店关联账号直播预约的推广参数的请求参数.

    Attributes:
        shop_app_id: 小店的 appid。协议字段为 shop_appid。
        promoter_id: 关联账号的id，可从获取合作小店的关联账号列表中获取。
        promoter_type: 关联账号类型【需要是视频号】。
        notice_id: 直播预约 id。
        sharer_app_id: 推客的 appid。协议字段为 sharer_appid。
    """

    shop_app_id: str = Field(alias="shop_appid", description="小店的 appid。")
    promoter_id: str = Field(
        description="关联账号的id，可从获取合作小店的关联账号列表中获取。"
    )
    promoter_type: int = Field(description="关联账号类型【需要是视频号】。")
    notice_id: str = Field(description="直播预约 id。")
    sharer_app_id: str = Field(alias="sharer_appid", description="推客的 appid。")


class GetLiveNoticePromoterShareLinkRequest(BaseRequest):
    """生成某个带货者的用于直播预约的推广参数的请求参数.

    Attributes:
        mini_program_app_id: 需要挂在的小程序 appid【需要和机构绑定】。协议字段为 mini_program_appid。
        notice_id: 直播预约id。
        talent_app_id: 带货者的 appid。协议字段为 talent_appid。
        sharer_app_id: 推客appid。协议字段为 sharer_appid。
    """

    mini_program_app_id: str = Field(
        alias="mini_program_appid",
        description="需要挂在的小程序 appid【需要和机构绑定】。",
    )
    notice_id: str = Field(description="直播预约id。")
    talent_app_id: str = Field(alias="talent_appid", description="带货者的 appid。")
    sharer_app_id: str = Field(alias="sharer_appid", description="推客appid。")


class GetLiveNoticeStatsRequest(BaseRequest):
    """获取直播预告推广统计数据的请求参数.

    Attributes:
        sharer_app_id: 推客appid。协议字段为 sharer_appid。
        live_notice_id: 直播预告ID。
        start_time: 开始时间戳(秒)。
        end_time: 结束时间戳(秒)。
    """

    sharer_app_id: str = Field(alias="sharer_appid", description="推客appid。")
    live_notice_id: str = Field(description="直播预告ID。")
    start_time: int = Field(description="开始时间戳(秒)。")
    end_time: int = Field(description="结束时间戳(秒)。")


class GetPromoterLiveStatsRequest(BaseRequest):
    """获取直播推广统计数据的请求参数.

    Attributes:
        sharer_app_id: 推客appid。协议字段为 sharer_appid。
        live_id: 直播ID。
        start_time: 查询范围的开始时间戳(秒)。
        end_time: 查询范围的结束时间戳(秒)。
    """

    sharer_app_id: str = Field(alias="sharer_appid", description="推客appid。")
    live_id: str = Field(description="直播ID。")
    start_time: int = Field(description="查询范围的开始时间戳(秒)。")
    end_time: int = Field(description="查询范围的结束时间戳(秒)。")
