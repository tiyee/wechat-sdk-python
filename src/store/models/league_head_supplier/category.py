from typing import Optional, Union

from pydantic import Field

from wechat_sdk.core.models import BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetAllCategoryFromLeagueCatsCatAndQuaCat(BaseResponse):
    cat_id: Optional[Union[int, str]] = Field(None, description="类目ID")
    name: Optional[str] = Field(None, description="类目名称")
    f_cat_id: Optional[Union[int, str]] = Field(None, description="父类目ID")
    level: Optional[JSONNumber] = Field(None, description="类目等级")


class GetAllCategoryFromLeagueCatsCatAndQuaQua(BaseResponse):
    qua_id: Optional[Union[int, str]] = Field(None, description="资质ID")
    need_to_apply: Optional[bool] = Field(None, description="该类目是否需要申请才能用")
    tips: Optional[str] = Field(None, description="资质信息")
    mandatory: Optional[bool] = Field(
        None, description="该类目申请的时候是否一定要提交资质"
    )


class GetAllCategoryFromLeagueCatsCatAndQuaProductQua(BaseResponse):
    qua_id: Optional[Union[int, str]] = Field(None, description="资质ID")
    need_to_apply: Optional[bool] = Field(None, description="该类目是否需要申请才能用")
    tips: Optional[str] = Field(None, description="资质信息")
    mandatory: Optional[bool] = Field(
        None, description="申请此类目时是否必须提交资质证明"
    )


class GetAllCategoryFromLeagueCatsCatAndQuaBrandQua(BaseResponse):
    qua_id: Optional[Union[int, str]] = Field(None, description="资质ID")
    need_to_apply: Optional[bool] = Field(
        None, description="申请此类目时是否必须提交资质证明"
    )
    tips: Optional[str] = Field(None, description="资质信息")
    mandatory: Optional[bool] = Field(
        None, description="申请此类目时是否必须提交资质证明"
    )


class GetAllCategoryFromLeagueCatsCatAndQuaProductQuaList(BaseResponse):
    qua_id: Optional[Union[int, str]] = Field(None, description="资质ID")
    need_to_apply: Optional[bool] = Field(None, description="该类目是否需要申请才能用")
    tips: Optional[str] = Field(None, description="资质信息")
    mandatory: Optional[bool] = Field(
        None, description="申请此类目时是否必须提交资质证明"
    )
    name: Optional[str] = Field(None, description="名称")


class GetAllCategoryFromLeagueCatsCatAndQua(BaseResponse):
    cat: Optional[GetAllCategoryFromLeagueCatsCatAndQuaCat] = Field(
        None, description="类目信息"
    )
    qua: Optional[GetAllCategoryFromLeagueCatsCatAndQuaQua] = Field(
        None, description="类目资质信息"
    )
    product_qua: Optional[GetAllCategoryFromLeagueCatsCatAndQuaProductQua] = Field(
        None, description="商品资质信息，将废弃，使用product_qua_list代替"
    )
    brand_qua: Optional[GetAllCategoryFromLeagueCatsCatAndQuaBrandQua] = Field(
        None, description="品牌资质信息"
    )
    product_qua_list: Optional[
        list[GetAllCategoryFromLeagueCatsCatAndQuaProductQuaList]
    ] = Field(None, description="商品资质列表，替代product_qua")
    is_confidence_require_bad_must_pay: Optional[bool] = Field(
        None, description="放心买必须打开坏损包赔"
    )


class GetAllCategoryFromLeagueCats(BaseResponse):
    cat_and_qua: Optional[list[GetAllCategoryFromLeagueCatsCatAndQua]] = Field(
        None, description="类目及其资质信息"
    )


class GetAllCategoryFromLeagueCatsV2CatAndQuaCat(BaseResponse):
    cat_id: Optional[Union[int, str]] = Field(None, description="新类目树--类目ID")
    name: Optional[str] = Field(None, description="新类目树--类目名称")
    f_cat_id: Optional[Union[int, str]] = Field(None, description="新类目树--父类目ID")
    level: Optional[JSONNumber] = Field(None, description="新类目树--类目等级")
    leaf: Optional[bool] = Field(None, description="新类目树--是否为叶子类目（品类）")


class GetAllCategoryFromLeagueCatsV2CatAndQuaProductQua(BaseResponse):
    qua_id: Optional[int] = Field(None, description="新类目树--资质ID")
    need_to_apply: Optional[bool] = Field(
        None, description="新类目树--该类目是否需要申请才能用"
    )
    tips: Optional[str] = Field(None, description="新类目树--资质信息")
    mandatory: Optional[bool] = Field(
        None, description="新类目树--申请此类目时是否必须提交资质证明"
    )


class GetAllCategoryFromLeagueCatsV2CatAndQuaProductQuaList(BaseResponse):
    qua_id: Optional[int] = Field(None, description="新类目树--资质ID")
    need_to_apply: Optional[bool] = Field(
        None, description="新类目树--该类目是否需要申请才能用"
    )
    tips: Optional[str] = Field(None, description="新类目树--资质的描述信息")
    mandatory: Optional[bool] = Field(
        None, description="新类目树--申请此类目时是否必须提交资质证明"
    )
    name: Optional[str] = Field(None, description="新类目树--资质名称")


class GetAllCategoryFromLeagueCatsV2CatAndQua(BaseResponse):
    cat: Optional[GetAllCategoryFromLeagueCatsV2CatAndQuaCat] = Field(
        None, description="类目信息"
    )
    qua: Optional[GetAllCategoryFromLeagueCatsCatAndQuaQua] = Field(
        None, description="类目资质信息"
    )
    product_qua: Optional[GetAllCategoryFromLeagueCatsV2CatAndQuaProductQua] = Field(
        None, description="新类目树--商品资质信息，将废弃，使用product_qua_list代替"
    )
    brand_qua: Optional[GetAllCategoryFromLeagueCatsCatAndQuaBrandQua] = Field(
        None, description="新类目树--品牌资质信息"
    )
    product_qua_list: Optional[
        list[GetAllCategoryFromLeagueCatsV2CatAndQuaProductQuaList]
    ] = Field(None, description="新类目树--商品资质列表，替代product_qua")
    is_confidence_require_bad_must_pay: Optional[bool] = Field(
        None, description="放心买必须打开坏损包赔"
    )


class GetAllCategoryFromLeagueCatsV2(BaseResponse):
    cat_and_qua: Optional[list[GetAllCategoryFromLeagueCatsV2CatAndQua]] = Field(
        None, description="类目及其资质信息"
    )


class GetAllCategoryFromLeagueResponse(BaseResponse):
    cats: Optional[list[GetAllCategoryFromLeagueCats]] = Field(
        None, description="类目列表"
    )
    cats_v2: Optional[list[GetAllCategoryFromLeagueCatsV2]] = Field(
        None, description="商品类目信息"
    )
