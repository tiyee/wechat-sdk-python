from typing import List, Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.channels_shop_product.limiteddiscounttask import (
    AddLimitedDiscountTaskRequest,
    AddLimitedDiscountTaskResponse,
    DeletelimiteddiscounttaskRequest,
    GetLimitedDiscountTaskListRequest,
    GetLimitedDiscountTaskListResponse,
    StatusResponse,
    StoplimiteddiscounttaskRequest,
    UpdateLimitedDiscountTaskRequest,
    UpdateLimitedDiscountTaskResponse,
)


class LimiteddiscounttaskAPI(StoreAPI):
    @validate_request
    def addlimiteddiscounttask(
        self,
        *,
        product_id: str,
        start_time: int,
        end_time: int,
        limited_discount_skus: List[JSON],
        title: Optional[str] = None,
        is_limit_purchase: Optional[bool] = None,
        limit_purchase_num: Optional[int] = None,
    ) -> AccountResponse[AddLimitedDiscountTaskResponse]:
        """接口英文名：addlimiteddiscounttask

        该接口用于添加限时抢购任务。

        :param product_id: 参与抢购的商品 ID。
        :type product_id: str
        :param start_time: 限时抢购任务开始时间(秒级时间戳)，只能取大于等于当前时间的值(允许有最多十分钟的误差)，且距离当前时间不得超过一年（ 365 天）。
        :type start_time: int
        :param end_time: 限时抢购任务结束时间(秒级时间戳)，必须大于当前时间以及 start_time ，且距离当前时间不得超过一年（ 365 天）。
        :type end_time: int
        :param limited_discount_skus: 参与限时折扣的 SKU 列表。
            每个元素使用以下字段。

            - sku_id（str，参与抢购的商品 ID 下，不同规格（ SKU ）的商品信息）
            - sale_price（数值，SKU 的抢购价格，必须小于原价（原价为 1 分钱的商品无法创建抢购任务））
            - sale_stock（数值，参与抢购的商品库存，必须小于等于现有库存）

        :type limited_discount_skus: List[JSON]
        :param title: 活动名称(仅商家可见，最长 50 个字符)。
        :type title: Optional[str]
        :param is_limit_purchase: 是否开启限购。
        :type is_limit_purchase: Optional[bool]
        :param limit_purchase_num: 限购数量（ is_limit_purchase 为 true 时有效，需大于 0 ）。
        :type limit_purchase_num: Optional[int]
        :returns: AddLimitedDiscountTaskResponse 对象中的 task_id 表示限时抢购任务 ID ，创建成功后返回。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AddLimitedDiscountTaskResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/limiteddiscounttask/api_addlimiteddiscounttask.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/limiteddiscounttask/add",
            json=AddLimitedDiscountTaskRequest(
                product_id=product_id,
                start_time=start_time,
                end_time=end_time,
                limited_discount_skus=limited_discount_skus,
                title=title,
                is_limit_purchase=is_limit_purchase,
                limit_purchase_num=limit_purchase_num,
            ).to_payload(),
            result_processor=account_response_parser(AddLimitedDiscountTaskResponse),
        )

    @validate_request
    def getlimiteddiscounttasklist(
        self,
        *,
        page_size: int = 10,
        status: Optional[int] = None,
        next_key: Optional[str] = None,
    ) -> AccountResponse[GetLimitedDiscountTaskListResponse]:
        """接口英文名：getlimiteddiscounttasklist

        该接口用于获取限时抢购任务列表。

        :param page_size: 每页数量(默认 10 ，不超过 50)。
        :type page_size: int
        :param status: 指定获取某个 status 状态下的限时抢购任务列表，如果不填，则获取所有状态下的限时抢购任务列表。0=限时抢购任务创建完成，未开始，此时不能直接调用删除接口，1=限时抢购任务进行中，此时不能直接调用删除接口，2=限时抢购任务已结束。
        :type status: Optional[int]
        :param next_key: 由上次请求返回，记录翻页的上下文，传入时会从上次返回的结果往后翻一页，不传默认获取第一页数据。
        :type next_key: Optional[str]
        :returns: GetLimitedDiscountTaskListResponse 对象，包含 limited_discount_tasks、next_key、total_num。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetLimitedDiscountTaskListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/limiteddiscounttask/api_getlimiteddiscounttasklist.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/limiteddiscounttask/list/get",
            json=GetLimitedDiscountTaskListRequest(
                status=status, page_size=page_size, next_key=next_key
            ).to_payload(),
            result_processor=account_response_parser(
                GetLimitedDiscountTaskListResponse
            ),
        )

    @validate_request
    def stoplimiteddiscounttask(self, *, task_id: str) -> StatusResponse:
        """接口英文名：stoplimiteddiscounttask

        该接口用于停止限时抢购任务。

        :param task_id: 限时抢购任务 ID。
        :type task_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/limiteddiscounttask/api_stoplimiteddiscounttask.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/limiteddiscounttask/stop",
            json=StoplimiteddiscounttaskRequest(task_id=task_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def deletelimiteddiscounttask(self, *, task_id: str) -> StatusResponse:
        """接口英文名：deletelimiteddiscounttask

        该接口用于删除限时抢购任务。

        :param task_id: 限时抢购任务 ID。
        :type task_id: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/limiteddiscounttask/api_deletelimiteddiscounttask.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/limiteddiscounttask/delete",
            json=DeletelimiteddiscounttaskRequest(task_id=task_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def updatelimiteddiscounttask(
        self,
        *,
        task_id: str,
        status: int,
        end_time: int,
        title: str,
        limited_discount_skus: List[JSON],
        start_time: Optional[int] = None,
    ) -> AccountResponse[UpdateLimitedDiscountTaskResponse]:
        """接口英文名：updatelimiteddiscounttask

        该接口用于更新限时抢购任务。

        :param task_id: 限时抢购任务ID。
        :type task_id: str
        :param status: 当前活动状态（乐观锁校验，传入时校验与实际状态是否一致。0=待开始, 1=进行中）。
        :type status: int
        :param end_time: 限时抢购任务结束时间(秒级时间戳)。
        :type end_time: int
        :param title: 活动名称(仅商家可见，最长50个字符)。
        :type title: str
        :param limited_discount_skus: 修改 SKU 时，每项传 product_id 和 sku_id（字符串，分别为商品和 SKU 的 ID）、sale_price（数值，抢购价）和 sale_stock（数值，活动库存）。
        :type limited_discount_skus: List[JSON]
        :param start_time: 限时抢购任务开始时间(秒级时间戳)。
        :type start_time: Optional[int]
        :returns: UpdateLimitedDiscountTaskResponse 对象，包含 task_id、title。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[UpdateLimitedDiscountTaskResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/limiteddiscounttask/api_updatelimiteddiscounttask.md
        """
        return self._request(
            "POST",
            "/channels/ec/product/limiteddiscounttask/update",
            json=UpdateLimitedDiscountTaskRequest(
                task_id=task_id,
                status=status,
                start_time=start_time,
                end_time=end_time,
                title=title,
                limited_discount_skus=limited_discount_skus,
            ).to_payload(),
            result_processor=account_response_parser(UpdateLimitedDiscountTaskResponse),
        )
