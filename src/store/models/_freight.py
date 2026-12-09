from typing import Optional, Union

from pydantic import Field

from ...core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    JSONValue,
    RequestFields,
    RequestObject,
)
from ...core.models import StatusResponse as StatusResponse
from ._shared import GetAddressAddressDetailAddressInfo


class AddressInfoFields(RequestFields, total=False):
    user_name: Optional[str]
    postal_code: Optional[str]
    province_name: Optional[str]
    city_name: Optional[str]
    county_name: Optional[str]
    detail_info: Optional[str]
    national_code: Optional[str]
    tel_number: Optional[str]
    lat: Optional[JSONNumber]
    lng: Optional[JSONNumber]
    house_number: Optional[str]


class AddressInfosFields(RequestFields, total=False):
    user_name: Optional[str]
    postal_code: Optional[str]
    province_name: Optional[str]
    city_name: Optional[str]
    county_name: Optional[str]
    detail_info: Optional[str]
    national_code: Optional[str]
    tel_number: Optional[str]
    lat: Optional[JSONNumber]
    lng: Optional[JSONNumber]
    house_number: Optional[str]


class ConditionFreeDetailListFields(RequestFields, total=False):
    address_infos: Optional[list[AddressInfosFields]]
    min_piece: Optional[JSONNumber]
    min_weight: Optional[JSONNumber]
    min_amount: Optional[JSONNumber]
    valuation_flag: Optional[JSONNumber]
    amount_flag: Optional[JSONNumber]


class AllConditionFreeDetailFields(RequestFields, total=False):
    condition_free_detail_list: Optional[list[ConditionFreeDetailListFields]]


class FreightCalcMethodListFields(RequestFields, total=False):
    address_infos: Optional[list[AddressInfosFields]]
    is_default: Optional[bool]
    first_val_amount: Optional[JSONNumber]
    first_price: Optional[JSONNumber]
    second_val_amount: Optional[JSONNumber]
    second_price: Optional[JSONNumber]


class AllFreightCalcMethodFields(RequestFields, total=False):
    freight_calc_method_list: Optional[list[FreightCalcMethodListFields]]


class NotSendAreaFields(RequestFields, total=False):
    address_infos: Optional[list[AddressInfosFields]]


class FreightTemplateFields(RequestFields, total=False):
    template_id: Optional[JSONNumber]
    name: Optional[str]
    valuation_type: Optional[JSONNumber]
    send_time: Optional[str]
    address_info: Optional[AddressInfoFields]
    delivery_type: Optional[JSONNumber]
    shipping_method: Optional[JSONNumber]
    all_condition_free_detail: Optional[AllConditionFreeDetailFields]
    all_freight_calc_method: Optional[AllFreightCalcMethodFields]
    create_time: Optional[JSONNumber]
    update_time: Optional[JSONNumber]
    is_default: Optional[bool]
    not_send_area: Optional[NotSendAreaFields]


class UpdateFreightTemplateFreightTemplateFields(RequestFields, total=False):
    template_id: Optional[str]
    name: Optional[str]
    valuation_type: Optional[str]
    send_time: Optional[str]
    address_info: Optional[AddressInfoFields]
    delivery_type: Optional[str]
    shipping_method: Optional[str]
    all_condition_free_detail: Optional[AllConditionFreeDetailFields]
    all_freight_calc_method: Optional[AllFreightCalcMethodFields]
    create_time: Optional[JSONNumber]
    update_time: Optional[JSONNumber]
    is_default: Optional[bool]
    not_send_area: Optional[NotSendAreaFields]


class AddFreightTemplateResponse(BaseResponse):
    template_id: Optional[str] = Field(None, description="运费模板id")


class GetFreightTemplateDetailFreightTemplateAllConditionFreeDetailConditionFreeDetailListAddressInfos(
    BaseResponse
):
    user_name: Optional[str] = Field(None, description="收货人姓名")
    postal_code: Optional[str] = Field(None, description="邮编")
    province_name: Optional[str] = Field(
        None, description="国标收货地址第一级地址，可调用获取地址编码获取"
    )
    city_name: Optional[str] = Field(
        None,
        description='国标收货地址第二级地址，如果是直辖市，请填区，比如"浦东新区"，可调用获取地址编码获取',
    )
    county_name: Optional[str] = Field(
        None, description="国标收货地址第三级地址，可调用获取地址编码获取"
    )
    detail_info: Optional[str] = Field(None, description="详细收货地址信息")
    national_code: Optional[str] = Field(None, description="收货地址国家码")
    tel_number: Optional[str] = Field(None, description="收货人手机号码")
    lat: Optional[JSONNumber] = Field(None, description="纬度")
    lng: Optional[JSONNumber] = Field(None, description="经度")
    house_number: Optional[str] = Field(None, description="门牌号")


class GetFreightTemplateDetailFreightTemplateAllConditionFreeDetailConditionFreeDetailList(
    BaseResponse
):
    address_infos: Optional[
        list[
            GetFreightTemplateDetailFreightTemplateAllConditionFreeDetailConditionFreeDetailListAddressInfos
        ]
    ] = Field(None, description="支持的地址列表")
    min_piece: Optional[JSONNumber] = Field(None, description="最低件数")
    min_weight: Optional[JSONNumber] = Field(
        None, description="最低重量，单位千克，订单商品总质量小于一千克，算作一千克"
    )
    min_amount: Optional[JSONNumber] = Field(None, description="最低金额，单位（分）")
    valuation_flag: Optional[JSONNumber] = Field(
        None, description="计费方式对应的选项是否已设置"
    )
    amount_flag: Optional[JSONNumber] = Field(None, description="金额是否设置")


class GetFreightTemplateDetailFreightTemplateAllConditionFreeDetail(BaseResponse):
    condition_free_detail_list: Optional[
        list[
            GetFreightTemplateDetailFreightTemplateAllConditionFreeDetailConditionFreeDetailList
        ]
    ] = Field(None, description="计费规则列表")


class GetFreightTemplateDetailFreightTemplateAllFreightCalcMethodFreightCalcMethodList(
    BaseResponse
):
    address_infos: Optional[
        list[
            GetFreightTemplateDetailFreightTemplateAllConditionFreeDetailConditionFreeDetailListAddressInfos
        ]
    ] = Field(None, description="支持的地址列表")
    is_default: Optional[bool] = Field(None, description="是否默认运费")
    delivery_id: Optional[str] = Field(None, description="快递公司")
    first_val_amount: Optional[int] = Field(None, description="首段运费需要满足的数量")
    first_price: Optional[int] = Field(None, description="首段运费的金额")
    second_val_amount: Optional[int] = Field(None, description="续费的数量")
    second_price: Optional[int] = Field(None, description="续费的金额")


class GetFreightTemplateDetailFreightTemplateAllFreightCalcMethod(BaseResponse):
    freight_calc_method_list: Optional[
        list[
            GetFreightTemplateDetailFreightTemplateAllFreightCalcMethodFreightCalcMethodList
        ]
    ] = Field(None, description="运费计算方式列表")


class GetFreightTemplateDetailFreightTemplateNotSendArea(BaseResponse):
    address_infos: Optional[
        list[
            GetFreightTemplateDetailFreightTemplateAllConditionFreeDetailConditionFreeDetailListAddressInfos
        ]
    ] = Field(None, description="不支持的地址列表")
    address_info: Optional[list[JSONValue]] = Field(None, description="地址信息")


class GetFreightTemplateDetailFreightTemplate(BaseResponse):
    template_id: Optional[Union[int, str]] = Field(None, description="模板id")
    name: Optional[str] = Field(None, description="模板名称")
    valuation_type: Optional[Union[int, str]] = Field(None, description="计费类型")
    send_time: Optional[str] = Field(None, description="发货时间期限详情")
    address_info: Optional[GetAddressAddressDetailAddressInfo] = Field(
        None, description="发货地址"
    )
    delivery_type: Optional[Union[int, str]] = Field(None, description="运输方式")
    shipping_method: Optional[Union[JSONNumber, str]] = Field(
        None, description="计费方式"
    )
    all_condition_free_detail: Optional[
        GetFreightTemplateDetailFreightTemplateAllConditionFreeDetail
    ] = Field(None, description="条件包邮详情")
    all_freight_calc_method: Optional[
        GetFreightTemplateDetailFreightTemplateAllFreightCalcMethod
    ] = Field(None, description="具体计费方法，默认运费，指定地区运费等")
    create_time: Optional[int] = Field(None, description="创建时间戳")
    update_time: Optional[int] = Field(None, description="更新时间戳")
    is_default: Optional[Union[bool, int]] = Field(None, description="是否默认模板")
    not_send_area: Optional[GetFreightTemplateDetailFreightTemplateNotSendArea] = Field(
        None, description="不发货区域"
    )
    delivery_id: Optional[list[JSONValue]] = Field(None, description="配送标识")


class GetFreightTemplateDetailResponse(BaseResponse):
    freight_template: Optional[GetFreightTemplateDetailFreightTemplate] = Field(
        None, description="运费模板详细信息"
    )


class GetFreightTemplateListResponse(BaseResponse):
    template_id_list: Optional[list[str]] = Field(None, description="运费模板id列表")


class UpdateFreightTemplateResponse(BaseResponse):
    template_id: Optional[str] = Field(None, description="运费模板id")


class AddFreightTemplateRequest(BaseRequest):
    freight_template: RequestObject[FreightTemplateFields] = Field(
        description="运费模板详细信息。"
    )


class GetFreightTemplateDetailRequest(BaseRequest):
    template_id: str = Field(description="运费模板id。")


class GetFreightTemplateListRequest(BaseRequest):
    offset: int = Field(description="起始位置。")
    limit: int = Field(description="获取个数。")


class UpdateFreightTemplateRequest(BaseRequest):
    freight_template: RequestObject[UpdateFreightTemplateFreightTemplateFields] = Field(
        description="运费模板详细信息。"
    )
