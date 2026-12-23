"""微信小店团长与供货商类目的数据模型."""

from typing import Optional, Union

from pydantic import Field

from ....core.models import BaseResponse, JSONNumber
from ....core.models import StatusResponse as StatusResponse


class GetAllCategoryFromLeagueCatsCatAndQuaCat(BaseResponse):
    """类目信息.

    Attributes:
        cat_id: 类目ID。
        name: 类目名称。
        f_cat_id: 父类目ID。
        level: 类目等级。
    """

    cat_id: Optional[Union[int, str]] = Field(None, description="类目ID")
    name: Optional[str] = Field(None, description="类目名称")
    f_cat_id: Optional[Union[int, str]] = Field(None, description="父类目ID")
    level: Optional[JSONNumber] = Field(None, description="类目等级")


class GetAllCategoryFromLeagueCatsCatAndQuaQua(BaseResponse):
    """类目资质信息.

    Attributes:
        qua_id: 资质ID。
        need_to_apply: 该类目是否需要申请才能用。
        tips: 资质信息。
        mandatory: 该类目申请的时候是否一定要提交资质。
    """

    qua_id: Optional[Union[int, str]] = Field(None, description="资质ID")
    need_to_apply: Optional[bool] = Field(None, description="该类目是否需要申请才能用")
    tips: Optional[str] = Field(None, description="资质信息")
    mandatory: Optional[bool] = Field(
        None, description="该类目申请的时候是否一定要提交资质"
    )


class GetAllCategoryFromLeagueCatsCatAndQuaProductQua(BaseResponse):
    """商品资质信息.

    Attributes:
        qua_id: 资质ID。
        need_to_apply: 该类目是否需要申请才能用。
        tips: 资质信息。
        mandatory: 申请此类目时是否必须提交资质证明。
    """

    qua_id: Optional[Union[int, str]] = Field(None, description="资质ID")
    need_to_apply: Optional[bool] = Field(None, description="该类目是否需要申请才能用")
    tips: Optional[str] = Field(None, description="资质信息")
    mandatory: Optional[bool] = Field(
        None, description="申请此类目时是否必须提交资质证明"
    )


class GetAllCategoryFromLeagueCatsCatAndQuaBrandQua(BaseResponse):
    """品牌资质信息.

    Attributes:
        qua_id: 资质ID。
        need_to_apply: 申请此类目时是否必须提交资质证明。
        tips: 资质信息。
        mandatory: 申请此类目时是否必须提交资质证明。
    """

    qua_id: Optional[Union[int, str]] = Field(None, description="资质ID")
    need_to_apply: Optional[bool] = Field(
        None, description="申请此类目时是否必须提交资质证明"
    )
    tips: Optional[str] = Field(None, description="资质信息")
    mandatory: Optional[bool] = Field(
        None, description="申请此类目时是否必须提交资质证明"
    )


class GetAllCategoryFromLeagueCatsCatAndQuaProductQuaList(BaseResponse):
    """商品资质条目.

    Attributes:
        qua_id: 资质ID。
        need_to_apply: 该类目是否需要申请才能用。
        tips: 资质信息。
        mandatory: 申请此类目时是否必须提交资质证明。
        name: 名称。
    """

    qua_id: Optional[Union[int, str]] = Field(None, description="资质ID")
    need_to_apply: Optional[bool] = Field(None, description="该类目是否需要申请才能用")
    tips: Optional[str] = Field(None, description="资质信息")
    mandatory: Optional[bool] = Field(
        None, description="申请此类目时是否必须提交资质证明"
    )
    name: Optional[str] = Field(None, description="名称")


class GetAllCategoryFromLeagueCatsCatAndQua(BaseResponse):
    """类目及其资质信息条目.

    Attributes:
        cat: 类目信息。
        qua: 类目资质信息。
        product_qua: 商品资质信息，将废弃，使用product_qua_list代替。
        brand_qua: 品牌资质信息。
        product_qua_list: 商品资质列表，替代product_qua。
        is_confidence_require_bad_must_pay: 放心买必须打开坏损包赔。
    """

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
    """类目条目.

    Attributes:
        cat_and_qua: 类目及其资质信息。
    """

    cat_and_qua: Optional[list[GetAllCategoryFromLeagueCatsCatAndQua]] = Field(
        None, description="类目及其资质信息"
    )


class GetAllCategoryFromLeagueCatsV2CatAndQuaCat(BaseResponse):
    """类目信息.

    Attributes:
        cat_id: 新类目树--类目ID。
        name: 新类目树--类目名称。
        f_cat_id: 新类目树--父类目ID。
        level: 新类目树--类目等级。
        leaf: 新类目树--是否为叶子类目（品类）。
    """

    cat_id: Optional[Union[int, str]] = Field(None, description="新类目树--类目ID")
    name: Optional[str] = Field(None, description="新类目树--类目名称")
    f_cat_id: Optional[Union[int, str]] = Field(None, description="新类目树--父类目ID")
    level: Optional[JSONNumber] = Field(None, description="新类目树--类目等级")
    leaf: Optional[bool] = Field(None, description="新类目树--是否为叶子类目（品类）")


class GetAllCategoryFromLeagueCatsV2CatAndQuaProductQua(BaseResponse):
    """优选联盟类目要求的商品资质.

    Attributes:
        qua_id: 新类目树--资质ID。
        need_to_apply: 新类目树--该类目是否需要申请才能用。
        tips: 新类目树--资质信息。
        mandatory: 新类目树--申请此类目时是否必须提交资质证明。
    """

    qua_id: Optional[int] = Field(None, description="新类目树--资质ID")
    need_to_apply: Optional[bool] = Field(
        None, description="新类目树--该类目是否需要申请才能用"
    )
    tips: Optional[str] = Field(None, description="新类目树--资质信息")
    mandatory: Optional[bool] = Field(
        None, description="新类目树--申请此类目时是否必须提交资质证明"
    )


class GetAllCategoryFromLeagueCatsV2CatAndQuaProductQuaList(BaseResponse):
    """新类目树--商品资质条目.

    Attributes:
        qua_id: 新类目树--资质ID。
        need_to_apply: 新类目树--该类目是否需要申请才能用。
        tips: 新类目树--资质的描述信息。
        mandatory: 新类目树--申请此类目时是否必须提交资质证明。
        name: 新类目树--资质名称。
    """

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
    """类目及其资质信息条目.

    Attributes:
        cat: 类目信息。
        qua: 类目资质信息。
        product_qua: 新类目树--商品资质信息，将废弃，使用product_qua_list代替。
        brand_qua: 新类目树--品牌资质信息。
        product_qua_list: 新类目树--商品资质列表，替代product_qua。
        is_confidence_require_bad_must_pay: 放心买必须打开坏损包赔。
    """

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
    """商品类目信息条目.

    Attributes:
        cat_and_qua: 类目及其资质信息。
    """

    cat_and_qua: Optional[list[GetAllCategoryFromLeagueCatsV2CatAndQua]] = Field(
        None, description="类目及其资质信息"
    )


class GetAllCategoryFromLeagueResponse(BaseResponse):
    """获取所有类目的响应数据.

    Attributes:
        cats: 类目列表。
        cats_v2: 商品类目信息。
    """

    cats: Optional[list[GetAllCategoryFromLeagueCats]] = Field(
        None, description="类目列表"
    )
    cats_v2: Optional[list[GetAllCategoryFromLeagueCatsV2]] = Field(
        None, description="商品类目信息"
    )
