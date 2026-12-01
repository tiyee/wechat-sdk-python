from typing import Optional, Union

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetShopFinderAuthorizationListResponse(BaseResponse):
    authorized_finder_id_list: Optional[list[str]] = Field(
        None, description="授权视频号id列表"
    )


class GetShopFinderListFinderListData(BaseResponse):
    pay_gmv: Optional[Union[int, str]] = Field(None, description="成交金额，单位分")
    pay_product_id_cnt: Optional[Union[int, str]] = Field(
        None, description="动销商品数"
    )
    pay_uv: Optional[Union[JSONNumber, str]] = Field(None, description="成交人数")
    refund_gmv: Optional[Union[int, str]] = Field(None, description="退款金额，单位分")
    pay_refund_gmv: Optional[Union[int, str]] = Field(
        None, description="成交退款金额，单位分"
    )


class GetShopFinderListFinderList(BaseResponse):
    finder_id: Optional[str] = Field(None, description="视频号id")
    finder_nickname: Optional[str] = Field(None, description="视频号昵称")
    data: Optional[GetShopFinderListFinderListData] = Field(
        None, description="成交数据"
    )
    talent_id: Optional[str] = Field(None, description="带货者id")
    talent_nickname: Optional[str] = Field(None, description="带货者昵称")
    mp_id: Optional[str] = Field(None, description="公众号id")
    mp_nickname: Optional[str] = Field(None, description="公众号昵称")


class GetShopFinderListResponse(BaseResponse):
    finder_list: Optional[list[GetShopFinderListFinderList]] = Field(
        None, description="视频号列表"
    )


class GetShopFinderOverallData(BaseResponse):
    pay_gmv: Optional[Union[int, str]] = Field(None, description="成交金额，单位分")
    pay_sales_finder_cnt: Optional[Union[JSONNumber, str]] = Field(
        None, description="动销达人数"
    )
    pay_product_id_cnt: Optional[Union[int, str]] = Field(
        None, description="动销商品数"
    )
    click_to_pay_uv_ratio: Optional[JSONNumber] = Field(
        None, description="点击-成交转化率"
    )


class GetShopFinderOverallResponse(BaseResponse):
    data: Optional[GetShopFinderOverallData] = Field(None, description="带货数据")


class GetShopFinderProductListProductListData(BaseResponse):
    commission_ratio: Optional[JSONNumber] = Field(None, description="佣金率")
    pay_gmv: Optional[Union[JSONNumber, str]] = Field(None, description="成交金额")


class GetShopFinderProductListProductList(BaseResponse):
    product_id: Optional[Union[int, str]] = Field(None, description="商品id")
    head_img_url: Optional[str] = Field(None, description="商品头图")
    title: Optional[str] = Field(None, description="商品标题")
    price: Optional[Union[int, str]] = Field(None, description="商品价格")
    first_category_id: Optional[Union[int, str]] = Field(
        None, description="商品1级类目"
    )
    second_category_id: Optional[Union[int, str]] = Field(
        None, description="商品2级类目"
    )
    third_category_id: Optional[Union[int, str]] = Field(
        None, description="商品3级类目"
    )
    data: Optional[GetShopFinderProductListProductListData] = Field(
        None, description="佣金数据"
    )


class GetShopFinderProductListResponse(BaseResponse):
    product_list: Optional[list[GetShopFinderProductListProductList]] = Field(
        None, description="商品信息"
    )


class GetShopFinderProductOverallData(BaseResponse):
    pay_gmv: Optional[str] = Field(None, description="成交金额，单位分")
    pay_product_id_cnt: Optional[str] = Field(None, description="动销商品数")
    pay_uv: Optional[str] = Field(None, description="成交人数")
    refund_gmv: Optional[str] = Field(None, description="退款金额，单位分")
    pay_refund_gmv: Optional[str] = Field(None, description="成交退款金额，单位分")


class GetShopFinderProductOverallResponse(BaseResponse):
    data: Optional[GetShopFinderProductOverallData] = Field(
        None, description="接口返回的业务数据"
    )


class GetShopLiveListLiveList(BaseResponse):
    live_id: Optional[str] = Field(None, description="直播id")
    live_title: Optional[str] = Field(None, description="直播标题")
    live_time: Optional[str] = Field(None, description="开播时间，unix时间戳")
    live_duration: Optional[str] = Field(None, description="直播时长")
    live_cover_img_url: Optional[str] = Field(None, description="直播封面")


class GetShopLiveListResponse(BaseResponse):
    live_list: Optional[list[GetShopLiveListLiveList]] = Field(
        None, description="开播列表"
    )


class GetShopOverallData(BaseResponse):
    pay_gmv: Optional[str] = Field(None, description="成交金额，单位分")
    pay_uv: Optional[str] = Field(None, description="成交人数")
    pay_order_cnt: Optional[str] = Field(None, description="成交订单数")
    pay_refund_gmv: Optional[str] = Field(None, description="成交退款金额，单位分")
    live_pay_gmv: Optional[str] = Field(None, description="直播成交金额，单位分")
    feed_pay_gmv: Optional[str] = Field(None, description="短视频成交金额，单位分")
    product_click_uv: Optional[str] = Field(None, description="商品点击人数")


class GetShopOverallResponse(BaseResponse):
    data: Optional[GetShopOverallData] = Field(None, description="电商数据")


class GetShopProductDataProductInfoData(BaseResponse):
    pay_gmv: Optional[str] = Field(None, description="成交金额，单位分")
    create_gmv: Optional[str] = Field(None, description="下单金额，单位分")
    create_cnt: Optional[str] = Field(None, description="下单订单数")
    create_uv: Optional[str] = Field(None, description="下单人数")
    create_product_cnt: Optional[str] = Field(None, description="下单件数")
    pay_cnt: Optional[str] = Field(None, description="成交订单数")
    pay_uv: Optional[str] = Field(None, description="成交人数")
    pay_product_cnt: Optional[str] = Field(None, description="成交件数")
    pure_pay_gmv: Optional[str] = Field(None, description="成交金额（剔除退款）")
    pay_gmv_per_uv: Optional[str] = Field(None, description="成交客单价（剔除退款）")
    seller_actual_settle_amount: Optional[str] = Field(
        None, description="实际结算金额，单位分"
    )
    platform_actual_commission: Optional[str] = Field(
        None, description="实际服务费金额，单位分"
    )
    finder_uin_actual_commission: Optional[str] = Field(
        None,
        alias="finderuin_actual_commission",
        description="实际达人佣金支出，单位分",
    )
    captain_actual_commission: Optional[str] = Field(
        None, description="实际团长佣金支出，单位分"
    )
    seller_predict_settle_amount: Optional[str] = Field(
        None, description="预估结算金额，单位分"
    )
    platform_predict_commission: Optional[str] = Field(
        None, description="预估服务费金额，单位分"
    )
    finder_uin_predict_commission: Optional[str] = Field(
        None,
        alias="finderuin_predict_commission",
        description="预估达人佣金支出，单位分",
    )
    captain_predict_commission: Optional[str] = Field(
        None, description="预估团长佣金支出，单位分"
    )
    product_click_uv: Optional[str] = Field(None, description="商品点击人数")
    product_click_cnt: Optional[str] = Field(None, description="商品点击次数")
    pay_refund_gmv: Optional[str] = Field(None, description="成交退款金额，单位分")
    pay_refund_uv: Optional[str] = Field(None, description="成交退款人数")
    pay_refund_ratio: Optional[Union[None, float]] = Field(
        None, description="成交退款率"
    )
    pay_refund_after_send_ratio: Optional[Union[None, float]] = Field(
        None, description="发货后成交退款率"
    )
    pay_refund_cnt: Optional[str] = Field(None, description="成交退款订单数")
    pay_refund_product_cnt: Optional[str] = Field(None, description="成交退款件数")
    pay_refund_before_send_ratio: Optional[Union[None, float]] = Field(
        None, description="发货前成交退款率"
    )
    refund_gmv: Optional[Union[None, str]] = Field(None, description="退款金额，单位分")
    refund_product_cnt: Optional[str] = Field(None, description="退款件数")
    refund_cnt: Optional[str] = Field(None, description="退款订单数")
    refund_uv: Optional[str] = Field(None, description="退款人数")


class GetShopProductDataProductInfo(BaseResponse):
    product_id: Optional[str] = Field(None, description="商品id")
    head_img_url: Optional[str] = Field(None, description="商品图")
    title: Optional[str] = Field(None, description="商品标题")
    price: Optional[str] = Field(None, description="商品价格，单位分")
    first_category_id: Optional[str] = Field(None, description="商品一级类目")
    second_category_id: Optional[str] = Field(None, description="商品二级类目")
    third_category_id: Optional[str] = Field(None, description="商品三级类目")
    data: Optional[GetShopProductDataProductInfoData] = Field(
        None, description="详细数据"
    )


class GetShopProductDataResponse(BaseResponse):
    product_info: Optional[GetShopProductDataProductInfo] = Field(
        None, description="商品详细信息"
    )


class GetShopProductListProductListData(BaseResponse):
    pay_gmv: Optional[str] = Field(None, description="成交金额，单位分")
    create_gmv: Optional[str] = Field(None, description="下单金额，单位分")
    create_cnt: Optional[str] = Field(None, description="下单订单数")
    create_uv: Optional[str] = Field(None, description="下单人数")
    create_product_cnt: Optional[str] = Field(None, description="下单件数")
    pay_cnt: Optional[str] = Field(None, description="成交订单数")
    pay_uv: Optional[str] = Field(None, description="成交人数")
    pay_product_cnt: Optional[str] = Field(None, description="成交件数")
    pure_pay_gmv: Optional[str] = Field(None, description="成交金额（剔除退款）")
    pay_gmv_per_uv: Optional[str] = Field(None, description="成交客单价（剔除退款）")
    platform_actual_commission: Optional[str] = Field(
        None, description="实际服务费金额，单位分"
    )
    finder_uin_actual_commission: Optional[str] = Field(
        None,
        alias="finderuin_actual_commission",
        description="实际达人佣金支出，单位分",
    )
    captain_actual_commission: Optional[str] = Field(
        None, description="实际团长佣金支出，单位分"
    )
    platform_predict_commission: Optional[str] = Field(
        None, description="预估服务费金额，单位分"
    )
    finder_uin_predict_commission: Optional[str] = Field(
        None,
        alias="finderuin_predict_commission",
        description="预估达人佣金支出，单位分",
    )
    captain_predict_commission: Optional[str] = Field(
        None, description="预估团长佣金支出，单位分"
    )
    product_click_uv: Optional[str] = Field(None, description="商品点击人数")
    product_click_cnt: Optional[str] = Field(None, description="商品点击次数")
    pay_refund_gmv: Optional[str] = Field(None, description="成交退款金额，单位分")
    pay_refund_uv: Optional[str] = Field(None, description="成交退款人数，单位分")
    pay_refund_ratio: Optional[Union[None, float]] = Field(
        None, description="成交退款率"
    )
    refund_gmv: Optional[str] = Field(None, description="退款件数")
    refund_product_cnt: Optional[str] = Field(None, description="退款件数")
    refund_cnt: Optional[str] = Field(None, description="退款订单数")
    refund_uv: Optional[str] = Field(None, description="退款人数")
    pay_refund_cnt: Optional[str] = Field(None, description="成交退款订单数")
    seller_actual_settle_amount: Optional[str] = Field(
        None, description="商家实际结算金额"
    )
    seller_predict_settle_amount: Optional[str] = Field(
        None, description="商家预估结算金额"
    )
    pay_refund_after_send_ratio: Optional[float] = Field(
        None, description="发货后退款比例"
    )
    pay_refund_product_cnt: Optional[str] = Field(
        None, description="支付后退款商品数量"
    )
    pay_refund_before_send_ratio: Optional[float] = Field(
        None, description="发货前退款比例"
    )


class GetShopProductListProductList(BaseResponse):
    product_id: Optional[str] = Field(None, description="商品id")
    data: Optional[GetShopProductListProductListData] = Field(
        None, description="详细数据"
    )
    head_img_url: Optional[str] = Field(None, description="头像链接")
    title: Optional[str] = Field(None, description="标题")
    price: Optional[str] = Field(None, description="价格")
    first_category_id: Optional[str] = Field(None, description="一级类目标识")
    second_category_id: Optional[str] = Field(None, description="二级类目标识")
    third_category_id: Optional[str] = Field(None, description="三级类目标识")


class GetShopProductListResponse(BaseResponse):
    product_list: Optional[list[GetShopProductListProductList]] = Field(
        None, description="商品列表"
    )
    total_count: Optional[int] = Field(None, description="一共有多少条商品信息")


class GetShopSaleProfileDataDataFieldListDataList(BaseResponse):
    dim_key: Optional[str] = Field(None, description="维度指标名")
    dim_value: Optional[str] = Field(None, description="维度指标值")


class GetShopSaleProfileDataDataFieldList(BaseResponse):
    field_name: Optional[str] = Field(None, description="维度类别名")
    data_list: Optional[list[GetShopSaleProfileDataDataFieldListDataList]] = Field(
        None, description="指标"
    )


class GetShopSaleProfileDataData(BaseResponse):
    field_list: Optional[list[GetShopSaleProfileDataDataFieldList]] = Field(
        None, description="维度列表"
    )


class GetShopSaleProfileDataResponse(BaseResponse):
    data: Optional[GetShopSaleProfileDataData] = Field(None, description="店铺人群数据")


class GetShopFinderListRequest(BaseRequest):
    ds: str = Field(description="日期，格式YYYYMMDD。")
    version: Optional[str] = Field(None, description="填'v2'会返回带货者身份的id。")


class GetShopFinderOverallRequest(BaseRequest):
    ds: str = Field(description="日期，格式YYYYMMDD。")


class GetShopFinderProductListRequest(BaseRequest):
    ds: str = Field(description="日期，格式YYYYMMDD。")
    finder_id: Optional[str] = Field(
        None, description="视频号ID（finder_id、talent_id、mp_id三者必填其一）。"
    )
    talent_id: Optional[str] = Field(
        None, description="达人号ID（finder_id、talent_id、mp_id三者必填其一）。"
    )
    mp_id: Optional[str] = Field(
        None, description="公众号ID（finder_id、talent_id、mp_id三者必填其一）。"
    )


class GetShopFinderProductOverallRequest(BaseRequest):
    ds: str = Field(description="日期，格式YYYYMMDD。")
    finder_id: Optional[str] = Field(
        None, description="视频号id（finder_id、talent_id、mp_id三者必填其一）。"
    )
    talent_id: Optional[str] = Field(
        None, description="达人号ID（finder_id、talent_id、mp_id三者必填其一）。"
    )
    mp_id: Optional[str] = Field(
        None, description="公众号ID（finder_id、talent_id、mp_id三者必填其一）。"
    )


class GetShopLiveListRequest(BaseRequest):
    ds: str = Field(description="日期，格式YYYYMMDD。")
    finder_id: str = Field(description="视频号ID。")


class GetShopOverallRequest(BaseRequest):
    ds: str = Field(description="日期，格式 YYYYMMDD。")


class GetShopProductDataRequest(BaseRequest):
    ds: str = Field(description="日期，格式YYYYMMDD。")
    product_id: int = Field(description="商品id。")


class GetShopProductListRequest(BaseRequest):
    ds: str = Field(description="日期，格式YYYYMMDD。")
    limit: Optional[int] = Field(
        10, description="分页参数，如果不填，默认只会返回10条商品数据。"
    )
    offset: Optional[int] = Field(
        None, description="分页参数，如果不填，默认只会返回10条商品数据。"
    )


class GetShopSaleProfileDataRequest(BaseRequest):
    ds: str = Field(description="日期，格式YYYYMMDD。")
    type: int = Field(description="用户类型。")
