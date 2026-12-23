"""公众号一物一码的数据模型."""

from typing import Optional

from pydantic import Field

from ...core.models import BaseRequest, BaseResponse, JSONValue
from ...core.models import StatusResponse as StatusResponse


class IntpMarketCodeApplyCodeResponse(BaseResponse):
    """批量申请指定数量的一物一码营销二维码的响应数据.

    Attributes:
        application_id: 申请单号。
    """

    application_id: Optional[int] = Field(None, description="申请单号")


class IntpMarketCodeApplyCodeDownloadResponse(BaseResponse):
    """按申请单和码号区间下载已生成的营销二维码包的响应数据.

    Attributes:
        buffer: 文件buffer，需要先base64 decode，再做解密操作（解密参见3.1）。
    """

    buffer: Optional[JSONValue] = Field(
        None, description="文件buffer，需要先base64 decode，再做解密操作（解密参见3.1）"
    )


class IntpMarketCodeApplyCodeQueryCodeGenerateList(BaseResponse):
    """二维码信息条目.

    Attributes:
        code_start: 开始位置。
        code_end: 结束位置。
    """

    code_start: Optional[int] = Field(None, description="开始位置")
    code_end: Optional[int] = Field(None, description="结束位置")


class IntpMarketCodeApplyCodeQueryResponse(BaseResponse):
    """查询营销二维码申请单的状态和详情的响应数据.

    Attributes:
        status: 申请单状态。
        application_id: 申请单号。
        isv_application_id: 外部单号，相同isv_application_id视为同一申请单。
        code_generate_list: 二维码信息。
        create_time: 创建时间。
        update_time: 更新时间。
    """

    status: Optional[str] = Field(None, description="申请单状态")
    application_id: Optional[int] = Field(None, description="申请单号")
    isv_application_id: Optional[str] = Field(
        None, description="外部单号，相同isv_application_id视为同一申请单"
    )
    code_generate_list: Optional[list[IntpMarketCodeApplyCodeQueryCodeGenerateList]] = (
        Field(None, description="二维码信息")
    )
    create_time: Optional[int] = Field(None, description="创建时间")
    update_time: Optional[int] = Field(None, description="更新时间")


class IntpMarketCodeCodeActiveQueryResponse(BaseResponse):
    """查询营销二维码的激活状态和关联信息的响应数据.

    Attributes:
        code: 原始码,返回原始码数据，并返回对应的激活信息。
        application_id: 申请单号。
        isv_application_id: 外部单号。
        activity_name: 活动名称。
        product_brand: 商品品牌。
        product_title: 商品标题。
        wxa_app_id: 小程序的appid。协议字段为 wxa_appid。
        wxa_path: 小程序的path。
        wxa_type: 小程序版本。
        code_start: 激活码段的起始位,如0（包含该值）。
        code_end: 激活码段的结束位,如9999（包含该值）。
    """

    code: Optional[str] = Field(
        None, description="原始码,返回原始码数据，并返回对应的激活信息"
    )
    application_id: Optional[int] = Field(None, description="申请单号")
    isv_application_id: Optional[str] = Field(None, description="外部单号")
    activity_name: Optional[str] = Field(None, description="活动名称")
    product_brand: Optional[str] = Field(None, description="商品品牌")
    product_title: Optional[str] = Field(None, description="商品标题")
    wxa_app_id: Optional[str] = Field(
        None, alias="wxa_appid", description="小程序的appid"
    )
    wxa_path: Optional[str] = Field(None, description="小程序的path")
    wxa_type: Optional[int] = Field(None, description="小程序版本")
    code_start: Optional[int] = Field(
        None, description="激活码段的起始位,如0（包含该值）"
    )
    code_end: Optional[int] = Field(
        None, description="激活码段的结束位,如9999（包含该值）"
    )


class IntpMarketCodeTicketToCodeResponse(BaseResponse):
    """将用户扫码得到的临时票据兑换为营销码的响应数据.

    Attributes:
        code: 原始码,返回原始码数据，并返回对应的激活信息。
        application_id: 申请单号。
        isv_application_id: 外部单号。
        activity_name: 活动名称。
        product_brand: 商品品牌。
        product_title: 商品标题。
        wxa_app_id: 小程序的appid。协议字段为 wxa_appid。
        wxa_path: 小程序的path。
        code_start: 激活码段的起始位,如0（包含该值）。
        code_end: 激活码段的结束位,如9999（包含该值）。
    """

    code: Optional[str] = Field(
        None, description="原始码,返回原始码数据，并返回对应的激活信息"
    )
    application_id: Optional[int] = Field(None, description="申请单号")
    isv_application_id: Optional[str] = Field(None, description="外部单号")
    activity_name: Optional[str] = Field(None, description="活动名称")
    product_brand: Optional[str] = Field(None, description="商品品牌")
    product_title: Optional[str] = Field(None, description="商品标题")
    wxa_app_id: Optional[str] = Field(
        None, alias="wxa_appid", description="小程序的appid"
    )
    wxa_path: Optional[str] = Field(None, description="小程序的path")
    code_start: Optional[int] = Field(
        None, description="激活码段的起始位,如0（包含该值）"
    )
    code_end: Optional[int] = Field(
        None, description="激活码段的结束位,如9999（包含该值）"
    )


class IntpMarketCodeApplyCodeRequest(BaseRequest):
    """批量申请指定数量的一物一码营销二维码的请求参数.

    Attributes:
        code_count: 申请码的数量，≥10000，≤20000000，10000的整数倍。
        isv_application_id: 外部单号，相同isv_application_id视为同一申请单。
    """

    code_count: int = Field(
        ge=10000,
        le=20000000,
        multiple_of=10000,
        description="申请码的数量，≥10000，≤20000000，10000的整数倍。",
    )
    isv_application_id: str = Field(
        description="外部单号，相同isv_application_id视为同一申请单。"
    )


class IntpMarketCodeApplyCodeDownloadRequest(BaseRequest):
    """按申请单和码号区间下载已生成的营销二维码包的请求参数.

    Attributes:
        application_id: 申请单号。
        code_start: 开始位置，来自查询二维码申请接口。
        code_end: 结束位置，来自查询二维码申请接口。
    """

    application_id: int = Field(description="申请单号。")
    code_start: int = Field(description="开始位置，来自查询二维码申请接口。")
    code_end: int = Field(description="结束位置，来自查询二维码申请接口。")


class IntpMarketCodeApplyCodeQueryRequest(BaseRequest):
    """查询营销二维码申请单的状态和详情的请求参数.

    Attributes:
        application_id: 申请单号。
        isv_application_id: 外部单号，相同isv_application_id视为同一申请单。
    """

    application_id: Optional[int] = Field(None, description="申请单号。")
    isv_application_id: Optional[str] = Field(
        None, description="外部单号，相同isv_application_id视为同一申请单。"
    )


class IntpMarketCodeCodeActiveRequest(BaseRequest):
    """为指定码号区间的营销二维码绑定活动信息并激活的请求参数.

    Attributes:
        application_id: 申请单号。
        activity_name: 活动名称,数据分析活动区分依据，请规范命名。
        product_brand: 商品品牌,数据分析品牌区分依据，请规范命名。
        product_title: 商品标题,数据分析商品区分依据，请规范命名。
        product_code: 商品条码,EAN商品条码，请规范填写。
        wxa_app_id: 小程序的appid,扫码跳转小程序的appid。协议字段为 wxa_appid。
        wxa_path: 小程序的path,扫码跳转小程序的path。
        wxa_type: 小程序版本,默认为0正式版，开发版为1，体验版为2。
        code_start: 激活码段的起始位,如0（包含该值）。
        code_end: 激活码段的结束位,如9999（包含该值）。
    """

    application_id: int = Field(description="申请单号。")
    activity_name: str = Field(
        description="活动名称,数据分析活动区分依据，请规范命名。"
    )
    product_brand: str = Field(
        description="商品品牌,数据分析品牌区分依据，请规范命名。"
    )
    product_title: str = Field(
        description="商品标题,数据分析商品区分依据，请规范命名。"
    )
    product_code: str = Field(description="商品条码,EAN商品条码，请规范填写。")
    wxa_app_id: str = Field(
        alias="wxa_appid", description="小程序的appid,扫码跳转小程序的appid。"
    )
    wxa_path: str = Field(description="小程序的path,扫码跳转小程序的path。")
    wxa_type: Optional[int] = Field(
        0, description="小程序版本,默认为0正式版，开发版为1，体验版为2。"
    )
    code_start: int = Field(description="激活码段的起始位,如0（包含该值）。")
    code_end: int = Field(description="激活码段的结束位,如9999（包含该值）。")


class IntpMarketCodeCodeActiveQueryRequest(BaseRequest):
    """查询营销二维码的激活状态和关联信息的请求参数.

    Attributes:
        application_id: 申请单号。
        code_index: 该码在批次中的偏移量,传入application_id时必填。
        code_url: 28位普通码字符,code与code_url二选一。
        code: 九位的字符串原始码,code与code_url二选一。
    """

    application_id: Optional[int] = Field(None, description="申请单号。")
    code_index: Optional[int] = Field(
        None, description="该码在批次中的偏移量,传入application_id时必填。"
    )
    code_url: Optional[str] = Field(
        None,
        min_length=28,
        max_length=28,
        description="28位普通码字符,code与code_url二选一。",
    )
    code: Optional[str] = Field(
        None,
        min_length=9,
        max_length=9,
        description="九位的字符串原始码,code与code_url二选一。",
    )


class IntpMarketCodeTicketToCodeRequest(BaseRequest):
    """将用户扫码得到的临时票据兑换为营销码的请求参数.

    Attributes:
        open_id: 用户的openid。
        code_ticket: 跳转时带上的code_ticket参数。
    """

    open_id: str = Field(alias="openid", description="用户的openid。")
    code_ticket: str = Field(description="跳转时带上的code_ticket参数。")
