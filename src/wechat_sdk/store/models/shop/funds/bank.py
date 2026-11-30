from typing import Optional, Union

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse
from wechat_sdk.core.models import StatusResponse as StatusResponse


class EcgetbankbynumData(BaseResponse):
    bank_code: Optional[str] = Field(None, description="银行编码")
    bank_id: Optional[int] = Field(None, description="银行联号")
    bank_name: Optional[str] = Field(None, description="银行名称（不包括支行）")
    need_branch: Optional[bool] = Field(None, description="是否需要填写支行信息")
    account_bank: Optional[str] = Field(None, description="开户银行")


class EcgetbankbynumResponse(BaseResponse):
    data: Optional[list[EcgetbankbynumData]] = Field(None, description="银行信息")
    total_count: Optional[int] = Field(None, description="总数")


class EcGetBankListData(BaseResponse):
    bank_code: Optional[str] = Field(None, description="银行编码")
    bank_id: Optional[Union[int, str]] = Field(None, description="银行联号")
    bank_name: Optional[str] = Field(None, description="银行名称（不包括支行）")
    need_branch: Optional[bool] = Field(None, description="是否需要填写支行信息")
    bank_type: Optional[int] = Field(None, description="银行类型(1.对公，2.对私)")
    account_bank: Optional[str] = Field(None, description="开户银行")


class EcGetBankListResponse(BaseResponse):
    data: Optional[list[EcGetBankListData]] = Field(None, description="银行账号数据")


class EcGetCityData(BaseResponse):
    city_name: Optional[str] = Field(None, description="城市名称")
    city_code: Optional[int] = Field(None, description="城市编号(获取支行参数)")
    bank_address_code: Optional[str] = Field(None, description="开户银行省市编码")


class EcGetCityResponse(BaseResponse):
    data: Optional[list[EcGetCityData]] = Field(None, description="城市信息列表")
    total_count: Optional[int] = Field(None, description="总数")


class EcGetProvinceData(BaseResponse):
    province_name: Optional[str] = Field(None, description="省份简称")
    province_code: Optional[int] = Field(
        None, description="省份编码（可用于获取城市列表）"
    )


class EcGetProvinceResponse(BaseResponse):
    data: Optional[list[EcGetProvinceData]] = Field(None, description="省份信息")
    total_count: Optional[int] = Field(None, description="总数")


class EcGetSubBranchData(BaseResponse):
    bank_id: Optional[int] = Field(None, description="银行联号")
    bank_name: Optional[str] = Field(None, description="银行名称（不包括支行）")
    branch_id: Optional[int] = Field(None, description="分支机构标识")
    branch_name: Optional[str] = Field(None, description="分支机构名称")


class EcGetSubBranchResponse(BaseResponse):
    data: Optional[list[EcGetSubBranchData]] = Field(None, description="其他银行信息")
    total_count: Optional[int] = Field(None, description="总数")
    count: Optional[int] = Field(None, description="当前分页数量")
    account_bank_code: Optional[int] = Field(None, description="银行编码")
    bank_alias: Optional[str] = Field(None, description="银行别名")
    bank_alias_code: Optional[str] = Field(None, description="银行别名编码")
    account_bank: Optional[str] = Field(None, description="银行名称")


class EcgetbankbynumRequest(BaseRequest):
    account_number: str = Field(description="银行卡号。")


class EcGetBankListRequest(BaseRequest):
    offset: Optional[int] = Field(None, description="偏移量。")
    limit: Optional[int] = Field(None, description="每页数据大小。")
    key_words: Optional[str] = Field(None, description="银行关键字。")
    bank_type: Optional[int] = Field(
        2, description="银行类型(1:对私银行,2:对公银行; 默认对公)。"
    )


class EcGetCityRequest(BaseRequest):
    province_code: int = Field(description="省份编码。")


class EcGetSubBranchRequest(BaseRequest):
    bank_code: str = Field(
        description="银行编码,通过查询银行信息或者搜索银行信息获取。"
    )
    city_code: int = Field(description="城市编号,通过查询城市列表获取。")
    offset: Optional[int] = Field(None, description="偏移量。")
    limit: Optional[int] = Field(None, description="限制个数。")
