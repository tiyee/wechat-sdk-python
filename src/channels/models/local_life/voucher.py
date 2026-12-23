"""视频号本地生活券管理的数据模型."""

from typing import List, Optional, Union

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse, JSONValue
from ....core.models import StatusResponse as StatusResponse


class UploadVoucherCodeFailCodes(BaseResponse):
    """本次导入失败的code信息条目.

    Attributes:
        code: 商家自定义券code，代表唯一一张券。
        err_code: 对应券code上传失败的错误码。协议字段为 errcode。
        err_msg: 上传失败的错误信息描述。协议字段为 errmsg。
    """

    code: Optional[str] = Field(None, description="商家自定义券code，代表唯一一张券")
    err_code: Optional[Union[int, str]] = Field(
        None, alias="errcode", description="对应券code上传失败的错误码"
    )
    err_msg: Optional[str] = Field(
        None, alias="errmsg", description="上传失败的错误信息描述"
    )


class UploadVoucherCodeResponse(BaseResponse):
    """上传商家为指定团购优惠 SKU 预存的券码的响应数据.

    Attributes:
        product_id: 通过本地生活api或页面创建的商品id。
        total_count: 本次上传去重后的code总数。
        success_count: 本次上传操作上传成功个数。
        success_codes: 上传成功的code列表。
        fail_count: 本次上传操作上传失败的code数。
        fail_codes: 本次导入失败的code信息，请参照错误信息，修改后重试。
    """

    product_id: Optional[str] = Field(
        None, description="通过本地生活api或页面创建的商品id"
    )
    total_count: Optional[int] = Field(None, description="本次上传去重后的code总数")
    success_count: Optional[int] = Field(None, description="本次上传操作上传成功个数")
    success_codes: Optional[list[JSONValue]] = Field(
        None, description="上传成功的code列表"
    )
    fail_count: Optional[int] = Field(None, description="本次上传操作上传失败的code数")
    fail_codes: Optional[list[UploadVoucherCodeFailCodes]] = Field(
        None, description="本次导入失败的code信息，请参照错误信息，修改后重试"
    )


class UploadVoucherCodeRequest(BaseRequest):
    """上传商家为指定团购优惠 SKU 预存的券码的请求参数.

    Attributes:
        product_id: 通过本地生活api或页面创建的商品id。
        sku_id: 创建的商品时返回的sku_id。
        codes: 商户上传的券code列表。
    """

    product_id: str = Field(description="通过本地生活api或页面创建的商品id。")
    sku_id: str = Field(description="创建的商品时返回的sku_id。")
    codes: List[str] = Field(description="商户上传的券code列表。")


class UpdateStockRequest(BaseRequest):
    """增加、减少或设置团购优惠 SKU 的库存的请求参数.

    Attributes:
        product_id: 内部商品 ID。
        sku_id: 内部 sku_id。
        diff_type: 修改类型。 1=增加，2=减少，3=设置。 建议使用 1 或 2 ，不建议使用 3 ，因为使用 3 在高并发场景可能会出现预期外表现。
        num: 增加、减少或者设置的库存值。
    """

    product_id: str = Field(description="内部商品 ID。")
    sku_id: str = Field(description="内部 sku_id。")
    diff_type: int = Field(
        description="修改类型。 1=增加，2=减少，3=设置。 建议使用 1 或 2 ，不建议使用 3 ，因为使用 3 在高并发场景可能会出现预期外表现。"
    )
    num: int = Field(description="增加、减少或者设置的库存值。")
