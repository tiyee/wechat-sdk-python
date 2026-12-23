"""公众号开放能力文字识别的数据模型."""

from typing import Optional, Union

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse
from ....core.models import StatusResponse as StatusResponse
from ....core.models.account import ImageUrlParams as ImageUrlParams
from ._shared import (
    ImgAiCropImgSize,
    ImgQrCodeCodeResultsPos,
)


class IdCardOcrParams(BaseRequest):
    """识别身份证正面或反面的证件信息的查询参数.

    Attributes:
        img_url: 要检测的图片 url，传这个则不用传 img 参数。
        type: 业务类型。
    """

    img_url: Optional[str] = Field(
        None, description="要检测的图片 url，传这个则不用传 img 参数"
    )
    type: Optional[str] = Field(None, description="业务类型")


class BankCardOcrResponse(BaseResponse):
    """从银行卡图片中识别卡号等卡面信息的响应数据.

    Attributes:
        number: 银行卡号。
        id: 识别出的银行卡号。
    """

    number: Optional[str] = Field(None, description="银行卡号")
    id: Optional[str] = Field(None, description="识别出的银行卡号")


class BizLicenseOcrCertPosition(BaseResponse):
    """营业执照位置的字段.

    Attributes:
        pos: 位置信息。
    """

    pos: Optional[ImgQrCodeCodeResultsPos] = Field(None, description="位置信息")


class BizLicenseOcrResponse(BaseResponse):
    """从营业执照图片中识别企业登记信息的响应数据.

    Attributes:
        reg_num: 注册号。
        serial: 编号。
        legal_representative: 法定代表人姓名。
        enterprise_name: 企业名称。
        type_of_organization: 组成形式。
        address: 经营场所/企业住所。
        type_of_enterprise: 公司类型。
        business_scope: 经营范围。
        registered_capital: 注册资本。
        paid_in_capital: 实收资本。
        valid_period: 营业期限。
        registered_date: 注册日期/成立日期。
        cert_position: 营业执照位置。
        img_size: 图片大小。
    """

    reg_num: Optional[str] = Field(None, description="注册号")
    serial: Optional[str] = Field(None, description="编号")
    legal_representative: Optional[str] = Field(None, description="法定代表人姓名")
    enterprise_name: Optional[str] = Field(None, description="企业名称")
    type_of_organization: Optional[str] = Field(None, description="组成形式")
    address: Optional[str] = Field(None, description="经营场所/企业住所")
    type_of_enterprise: Optional[str] = Field(None, description="公司类型")
    business_scope: Optional[str] = Field(None, description="经营范围")
    registered_capital: Optional[str] = Field(None, description="注册资本")
    paid_in_capital: Optional[str] = Field(None, description="实收资本")
    valid_period: Optional[str] = Field(None, description="营业期限")
    registered_date: Optional[str] = Field(None, description="注册日期/成立日期")
    cert_position: Optional[BizLicenseOcrCertPosition] = Field(
        None, description="营业执照位置"
    )
    img_size: Optional[ImgAiCropImgSize] = Field(None, description="图片大小")


class CommOcrItems(BaseResponse):
    """识别结果条目.

    Attributes:
        pos: 位置信息。
    """

    pos: Optional[ImgQrCodeCodeResultsPos] = Field(None, description="位置信息")


class CommOcrResponse(BaseResponse):
    """识别图片中的通用印刷体文字的响应数据.

    Attributes:
        items: 识别结果。
        img_size: 图片大小。
    """

    items: Optional[list[CommOcrItems]] = Field(None, description="识别结果")
    img_size: Optional[ImgAiCropImgSize] = Field(None, description="图片大小")


class DrivingLicenseOcrResponse(BaseResponse):
    """从驾驶证图片中识别驾驶人及证件信息的响应数据.

    Attributes:
        id_num: 证号。
        name: 姓名。
        sex: 性别。
        address: 地址。
        birth_date: 出生日期。
        issue_date: 初次领证日期。
        car_class: 准驾车型。
        valid_from: 有效期限起始日。
        valid_to: 有效期限终止日。
        official_seal: 印章文构。
    """

    id_num: Optional[str] = Field(None, description="证号")
    name: Optional[str] = Field(None, description="姓名")
    sex: Optional[str] = Field(None, description="性别")
    address: Optional[str] = Field(None, description="地址")
    birth_date: Optional[str] = Field(None, description="出生日期")
    issue_date: Optional[str] = Field(None, description="初次领证日期")
    car_class: Optional[str] = Field(None, description="准驾车型")
    valid_from: Optional[str] = Field(None, description="有效期限起始日")
    valid_to: Optional[str] = Field(None, description="有效期限终止日")
    official_seal: Optional[str] = Field(None, description="印章文构")


class DrivingOcrResponse(BaseResponse):
    """从机动车行驶证图片中识别车辆及证件信息的响应数据.

    Attributes:
        plate_num: 车牌号码。
        vehicle_type: 车辆类型。
        owner: 所有人。
        addr: 住址。
        use_character: 使用性质。
        model: 品牌型号。
        vin: 车辆识别代号。
        engine_num: 发动机号码。
        register_date: 注册日期。
        issue_date: 发证日期。
        plate_num_b: 车牌号码。
        record: 号牌。
        passengers_num: 核定载人数。
        total_quality: 总质量。
        prepare_quality: 整备质量。
    """

    plate_num: Optional[str] = Field(None, description="车牌号码")
    vehicle_type: Optional[str] = Field(None, description="车辆类型")
    owner: Optional[str] = Field(None, description="所有人")
    addr: Optional[str] = Field(None, description="住址")
    use_character: Optional[str] = Field(None, description="使用性质")
    model: Optional[str] = Field(None, description="品牌型号")
    vin: Optional[str] = Field(None, description="车辆识别代号")
    engine_num: Optional[str] = Field(None, description="发动机号码")
    register_date: Optional[str] = Field(None, description="注册日期")
    issue_date: Optional[str] = Field(None, description="发证日期")
    plate_num_b: Optional[str] = Field(None, description="车牌号码")
    record: Optional[str] = Field(None, description="号牌")
    passengers_num: Optional[str] = Field(None, description="核定载人数")
    total_quality: Optional[str] = Field(None, description="总质量")
    prepare_quality: Optional[str] = Field(None, description="整备质量")


class IdCardOcrResponse(BaseResponse):
    """识别身份证正面或反面的证件信息的响应数据.

    Attributes:
        type: 正面或背面，Front / Back。
        name: 正面返回，姓名。
        id: 正面返回，身份证号。
        valid_date: 背面返回，有效期。
        addr: 正面返回，地址。
        gender: 正面返回，性别。
        nationality: 正面返回，民族。
    """

    type: Optional[str] = Field(None, description="正面或背面，Front / Back")
    name: Optional[str] = Field(None, description="正面返回，姓名")
    id: Optional[str] = Field(None, description="正面返回，身份证号")
    valid_date: Optional[str] = Field(None, description="背面返回，有效期")
    addr: Optional[str] = Field(None, description="正面返回，地址")
    gender: Optional[str] = Field(None, description="正面返回，性别")
    nationality: Optional[str] = Field(None, description="正面返回，民族")


class MenuOcrContentMenuItems(BaseResponse):
    """菜单内容条目.

    Attributes:
        name: 菜单名。
        price: 价格。
    """

    name: Optional[str] = Field(None, description="菜单名")
    price: Optional[int] = Field(None, description="价格")


class MenuOcrContent(BaseResponse):
    """识别信息.

    Attributes:
        menu_items: 菜单内容列表。
    """

    menu_items: Optional[list[MenuOcrContentMenuItems]] = Field(
        None, description="菜单内容列表"
    )


class MenuOcrResponse(BaseResponse):
    """识别纸质菜单图片中的菜品信息的响应数据.

    Attributes:
        content: 识别的信息。
    """

    content: Optional[Union[MenuOcrContent, str]] = Field(
        None, description="识别的信息"
    )
