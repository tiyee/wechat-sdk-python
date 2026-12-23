"""微信小店商品限时折扣的数据模型."""

from typing import List, Optional, Union

from pydantic import Field, model_validator

from .....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from .....core.models import StatusResponse as StatusResponse


class LimitedDiscountSkusFields(RequestFields, total=False):
    """参与限时折扣的 SKU 条目.

    Attributes:
        sku_id: SKU 标识。
        sale_price: 销售价格。
        sale_stock: 参与抢购的商品库存，必须小于等于现有库存。
    """

    sku_id: Optional[str]
    sale_price: Optional[JSONNumber]
    sale_stock: Optional[JSONNumber]


class UpdateLimitedDiscountTaskLimitedDiscountSkusFields(RequestFields, total=False):
    """限时折扣中的商品规格.

    Attributes:
        product_id: 商品 ID。
        sku_id: SKU 标识。
        sale_price: 销售价格。
        sale_stock: 参与抢购的商品库存，必须小于等于现有库存。
    """

    product_id: Optional[str]
    sku_id: Optional[str]
    sale_price: Optional[JSONNumber]
    sale_stock: Optional[JSONNumber]


class AddLimitedDiscountTaskResponse(BaseResponse):
    """添加限时抢购任务的响应数据.

    Attributes:
        task_id: 限时抢购任务 ID ，创建成功后返回。
    """

    task_id: Optional[str] = Field(None, description="限时抢购任务 ID ，创建成功后返回")


class GetLimitedDiscountTaskListLimitedDiscountTasksLimitedDiscountSkus(BaseResponse):
    """参与限时优惠的商品规格条目.

    Attributes:
        sku_id: 限时抢购任务下不同的 sku_id。
        sale_price: 该 sku_id 的抢购价格。
        sale_stock: 该 sku_id 设置的抢购数量。
        product_id: SKU 所属商品 ID。
        remaining_stock: SKU 剩余抢购库存。
    """

    sku_id: Optional[str] = Field(None, description="限时抢购任务下不同的 sku_id")
    sale_price: Optional[int] = Field(None, description="该 sku_id 的抢购价格")
    sale_stock: Optional[int] = Field(None, description="该 sku_id 设置的抢购数量")
    product_id: Optional[str] = Field(None, description="SKU 所属商品 ID")
    remaining_stock: Optional[JSONNumber] = Field(None, description="SKU 剩余抢购库存")


class GetLimitedDiscountTaskListLimitedDiscountTasks(BaseResponse):
    """限时抢购信息条目.

    Attributes:
        task_id: 限时抢购任务 ID。
        product_id: 抢购商品 ID。
        status: 限时抢购任务状态。
        create_time: 限时抢购任务创建时间(秒级时间戳)。
        start_time: 限时抢购任务开始时间(秒级时间戳)。
        end_time: 限时抢购任务结束时间(秒级时间戳)。
        limited_discount_skus: 参与限时优惠的商品规格列表。
        title: 活动名称。
        limit_purchase_num: 限购数量（ 0 表示不限购）。
        discount_pay_gmv: 活动支付 GMV。
        discount_pay_uv: 活动支付 UV。
        discount_pay_order_cnt: 活动支付订单数。
    """

    task_id: Optional[str] = Field(None, description="限时抢购任务 ID")
    product_id: Optional[str] = Field(None, description="抢购商品 ID")
    status: Optional[int] = Field(None, description="限时抢购任务状态")
    create_time: Optional[int] = Field(
        None, description="限时抢购任务创建时间(秒级时间戳)"
    )
    start_time: Optional[int] = Field(
        None, description="限时抢购任务开始时间(秒级时间戳)"
    )
    end_time: Optional[int] = Field(
        None, description="限时抢购任务结束时间(秒级时间戳)"
    )
    limited_discount_skus: Optional[
        list[GetLimitedDiscountTaskListLimitedDiscountTasksLimitedDiscountSkus]
    ] = Field(None, description="参与限时优惠的商品规格列表")
    title: Optional[str] = Field(None, description="活动名称")
    limit_purchase_num: Optional[int] = Field(
        None, description="限购数量（ 0 表示不限购）"
    )
    discount_pay_gmv: Optional[JSONNumber] = Field(None, description="活动支付 GMV")
    discount_pay_uv: Optional[JSONNumber] = Field(None, description="活动支付 UV")
    discount_pay_order_cnt: Optional[JSONNumber] = Field(
        None, description="活动支付订单数"
    )


class GetLimitedDiscountTaskListResponse(BaseResponse):
    """获取限时抢购任务列表的响应数据.

    Attributes:
        limited_discount_tasks: 限时抢购信息。
        next_key: 本次翻页的上下文，用于请求下一页。
        total_num: 商品总数。
    """

    limited_discount_tasks: Optional[
        list[GetLimitedDiscountTaskListLimitedDiscountTasks]
    ] = Field(None, description="限时抢购信息")
    next_key: Optional[str] = Field(
        None, description="本次翻页的上下文，用于请求下一页"
    )
    total_num: Optional[int] = Field(None, description="商品总数")


class UpdateLimitedDiscountTaskResponse(BaseResponse):
    """更新限时抢购任务的响应数据.

    Attributes:
        task_id: 限时抢购任务ID。
        title: 活动名称。
    """

    task_id: Optional[Union[int, str]] = Field(None, description="限时抢购任务ID")
    title: Optional[str] = Field(None, description="活动名称")


class AddLimitedDiscountTaskRequest(BaseRequest):
    """添加限时抢购任务的请求参数.

    Attributes:
        product_id: 参与抢购的商品 ID。
        start_time: 限时抢购任务开始时间(秒级时间戳)，只能取大于等于当前时间的值(允许有最多十分钟的误差)，且距离当前时间不得超过一年（ 365 天）。
        end_time: 限时抢购任务结束时间(秒级时间戳)，必须大于当前时间以及 start_time ，且距离当前时间不得超过一年（ 365 天）。
        limited_discount_skus: 参与限时折扣的 SKU 列表。
        title: 活动名称(仅商家可见，最长 50 个字符)。
        is_limit_purchase: 是否开启限购。
        limit_purchase_num: 限购数量（ is_limit_purchase 为 true 时有效，需大于 0 ）。
    """

    product_id: str = Field(description="参与抢购的商品 ID。")
    start_time: int = Field(
        description="限时抢购任务开始时间(秒级时间戳)，只能取大于等于当前时间的值(允许有最多十分钟的误差)，且距离当前时间不得超过一年（ 365 天）。"
    )
    end_time: int = Field(
        description="限时抢购任务结束时间(秒级时间戳)，必须大于当前时间以及 start_time ，且距离当前时间不得超过一年（ 365 天）。"
    )
    limited_discount_skus: List[RequestObject[LimitedDiscountSkusFields]] = Field(
        description="参与限时折扣的 SKU 列表。"
    )
    title: Optional[str] = Field(
        None, max_length=50, description="活动名称(仅商家可见，最长 50 个字符)。"
    )
    is_limit_purchase: Optional[bool] = Field(None, description="是否开启限购。")
    limit_purchase_num: Optional[int] = Field(
        None, description="限购数量（ is_limit_purchase 为 true 时有效，需大于 0 ）。"
    )

    @model_validator(mode="after")
    def check_purchase_limit(self):
        """校验限时折扣的限购条件.

        Returns:
            通过校验的 AddLimitedDiscountTaskRequest 实例。
        """
        if (
            self.is_limit_purchase
            and self.limit_purchase_num is not None
            and self.limit_purchase_num <= 0
        ):
            raise ValueError("开启限购时，限购数量须大于 0")
        return self


class GetLimitedDiscountTaskListRequest(BaseRequest):
    """获取限时抢购任务列表的请求参数.

    Attributes:
        status: 指定获取某个 status 状态下的限时抢购任务列表，如果不填，则获取所有状态下的限时抢购任务列表。0=限时抢购任务创建完成，未开始，此时不能直接调用删除接口，1=限时抢购任务进行中，此时不能直接调用删除接口，2=限时抢购任务已结束。
        page_size: 每页数量(默认 10 ，不超过 50)。
        next_key: 由上次请求返回，记录翻页的上下文，传入时会从上次返回的结果往后翻一页，不传默认获取第一页数据。
    """

    status: Optional[int] = Field(
        None,
        description="指定获取某个 status 状态下的限时抢购任务列表，如果不填，则获取所有状态下的限时抢购任务列表。0=限时抢购任务创建完成，未开始，此时不能直接调用删除接口，1=限时抢购任务进行中，此时不能直接调用删除接口，2=限时抢购任务已结束。",
    )
    page_size: int = Field(10, le=50, description="每页数量(默认 10 ，不超过 50)。")
    next_key: Optional[str] = Field(
        None,
        description="由上次请求返回，记录翻页的上下文，传入时会从上次返回的结果往后翻一页，不传默认获取第一页数据。",
    )


class StopLimitedDiscountTaskRequest(BaseRequest):
    """停止限时抢购任务的请求参数.

    Attributes:
        task_id: 限时抢购任务 ID。
    """

    task_id: str = Field(description="限时抢购任务 ID。")


class DeleteLimitedDiscountTaskRequest(BaseRequest):
    """删除限时抢购任务的请求参数.

    Attributes:
        task_id: 限时抢购任务 ID。
    """

    task_id: str = Field(description="限时抢购任务 ID。")


class UpdateLimitedDiscountTaskRequest(BaseRequest):
    """更新限时抢购任务的请求参数.

    Attributes:
        task_id: 限时抢购任务ID。
        status: 当前活动状态（乐观锁校验，传入时校验与实际状态是否一致。0=待开始, 1=进行中）。
        start_time: 限时抢购任务开始时间(秒级时间戳)。
        end_time: 限时抢购任务结束时间(秒级时间戳)。
        title: 活动名称(仅商家可见，最长50个字符)。
        limited_discount_skus: 修改 SKU 时，每项传 product_id 和 sku_id（字符串，分别为商品和 SKU 的 ID）、sale_price（数值，抢购价）和 sale_stock（数值，活动库存）。
    """

    task_id: str = Field(description="限时抢购任务ID。")
    status: int = Field(
        description="当前活动状态（乐观锁校验，传入时校验与实际状态是否一致。0=待开始, 1=进行中）。"
    )
    start_time: Optional[int] = Field(
        None, description="限时抢购任务开始时间(秒级时间戳)。"
    )
    end_time: int = Field(description="限时抢购任务结束时间(秒级时间戳)。")
    title: str = Field(
        max_length=50, description="活动名称(仅商家可见，最长50个字符)。"
    )
    limited_discount_skus: List[
        RequestObject[UpdateLimitedDiscountTaskLimitedDiscountSkusFields]
    ] = Field(
        description="修改 SKU 时，每项传 product_id 和 sku_id（字符串，分别为商品和 SKU 的 ID）、sale_price（数值，抢购价）和 sale_stock（数值，活动库存）。"
    )
