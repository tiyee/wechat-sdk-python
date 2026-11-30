from typing import Optional, Union

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetFinderOverallData(BaseResponse):
    pay_gmv: Optional[int] = Field(None, description="成交金额，单位分")
    live_pay_gmv: Optional[int] = Field(None, description="直播成交金额，单位分")
    feed_pay_gmv: Optional[int] = Field(None, description="短视频成交金额，单位分")
    window_pay_gmv: Optional[int] = Field(None, description="橱窗成交金额，单位分")
    product_pay_gmv: Optional[int] = Field(None, description="商品分享支付金额，单位分")
    other_pay_gmv: Optional[int] = Field(None, description="其他渠道成交金额，单位分")


class GetFinderOverallResponse(BaseResponse):
    data: Optional[GetFinderOverallData] = Field(None, description="接口返回的业务数据")


class GetFinderProductDataProductInfoData(BaseResponse):
    pay_gmv: Optional[JSONNumber] = Field(None, description="成交金额")
    create_gmv: Optional[int] = Field(None, description="下单金额（单位：分）")
    create_cnt: Optional[JSONNumber] = Field(None, description="下单订单数")
    create_uv: Optional[JSONNumber] = Field(None, description="下单人数")
    create_product_cnt: Optional[JSONNumber] = Field(None, description="下单件数")
    pay_cnt: Optional[JSONNumber] = Field(None, description="成交订单数")
    pay_uv: Optional[JSONNumber] = Field(None, description="成交人数")
    pay_product_cnt: Optional[JSONNumber] = Field(None, description="成交件数")
    pure_pay_gmv: Optional[int] = Field(
        None, description="成交金额（剔除退款）（单位：分）"
    )
    pay_gmv_per_uv: Optional[int] = Field(None, description="成交客单价（单位：分)")
    actual_commission: Optional[int] = Field(
        None, description="实际结算金额（单位：分）"
    )
    predict_commission: Optional[int] = Field(
        None, description="预估佣金金额（单位：分）"
    )
    product_click_uv: Optional[JSONNumber] = Field(None, description="商品点击人数")
    product_click_cnt: Optional[int] = Field(None, description="商品点击次数")
    pay_refund_gmv: Optional[JSONNumber] = Field(None, description="成交退款金额")
    pay_refund_uv: Optional[JSONNumber] = Field(None, description="成交退款人数")
    pay_refund_ratio: Optional[JSONNumber] = Field(None, description="成交退款率")
    pay_refund_after_send_ratio: Optional[JSONNumber] = Field(
        None, description="发货后成交退款率"
    )
    pay_refund_cnt: Optional[JSONNumber] = Field(None, description="成交退款订单数")
    pay_refund_product_cnt: Optional[JSONNumber] = Field(
        None, description="成交退款件数"
    )
    pay_refund_before_send_ratio: Optional[JSONNumber] = Field(
        None, description="发货前成交退款率"
    )
    refund_gmv: Optional[int] = Field(None, description="退款金额（单位：分）")
    refund_product_cnt: Optional[JSONNumber] = Field(None, description="退款件数")
    refund_cnt: Optional[JSONNumber] = Field(None, description="退款订单数")
    refund_uv: Optional[JSONNumber] = Field(None, description="退款人数")


class GetFinderProductDataProductInfo(BaseResponse):
    product_id: Optional[int] = Field(None, description="商品id")
    head_img_url: Optional[str] = Field(None, description="商品头图")
    title: Optional[str] = Field(None, description="商品标题")
    price: Optional[int] = Field(None, description="商品价格")
    first_category_id: Optional[int] = Field(None, description="1级类目")
    second_category_id: Optional[int] = Field(None, description="2级类目")
    third_category_id: Optional[int] = Field(None, description="3级类目")
    data: Optional[GetFinderProductDataProductInfoData] = Field(
        None, description="接口返回的业务数据"
    )


class GetFinderProductDataResponse(BaseResponse):
    product_info: Optional[GetFinderProductDataProductInfo] = Field(
        None, description="商品信息"
    )


class GetFinderProductListProductList(BaseResponse):
    product_id: Optional[int] = Field(None, description="商品id")
    head_img_url: Optional[str] = Field(None, description="商品头图")
    title: Optional[str] = Field(None, description="商品标题")
    price: Optional[int] = Field(None, description="商品价格")
    first_category_id: Optional[int] = Field(None, description="1级类目")
    second_category_id: Optional[int] = Field(None, description="2级类目")
    third_category_id: Optional[int] = Field(None, description="3级类目")
    data: Optional[GetFinderProductDataProductInfoData] = Field(
        None, description="接口返回的业务数据"
    )


class GetFinderProductListResponse(BaseResponse):
    product_list: Optional[
        Union[list[GetFinderProductListProductList], GetFinderProductListProductList]
    ] = Field(None, description="商品列表")


class GetFinderSaleProfileDataDataFieldListDataList(BaseResponse):
    dim_key: Optional[str] = Field(None, description="维度指标名")
    dim_value: Optional[Union[JSONNumber, str]] = Field(None, description="维度指标值")


class GetFinderSaleProfileDataDataFieldList(BaseResponse):
    field_name: Optional[str] = Field(None, description="维度类别名")
    data_list: Optional[list[GetFinderSaleProfileDataDataFieldListDataList]] = Field(
        None, description="统计数据列表"
    )


class GetFinderSaleProfileDataData(BaseResponse):
    field_list: Optional[list[GetFinderSaleProfileDataDataFieldList]] = Field(
        None, description="统计指标列表"
    )


class GetFinderSaleProfileDataResponse(BaseResponse):
    data: Optional[GetFinderSaleProfileDataData] = Field(
        None, description="接口返回的业务数据"
    )


class GetFinderOverallRequest(BaseRequest):
    ds: str = Field(description="日期，格式YYYYMMDD。")


class GetFinderProductDataRequest(BaseRequest):
    ds: str = Field(description="日期，格式YYYYMMDD。")


class GetFinderProductListRequest(BaseRequest):
    ds: str = Field(description="日期，格式YYYYMMDD。")


class GetFinderSaleProfileDataRequest(BaseRequest):
    ds: str = Field(description="日期，格式YYYYMMDD。")
    type: int = Field(description="用户类型，详情请参考下文。")
