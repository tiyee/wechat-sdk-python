from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.platformkf import (
    GetMchTicketDetailRequest,
    GetMchTicketDetailResponse,
    GetMchTicketListRequest,
    GetMchTicketListResponse,
    GetTicketClassConfigResponse,
    OperateMchTicketRequest,
    StatusResponse,
)


class PlatformkfAPI(StoreAPI):
    @validate_request
    def getticketclassconfig(self) -> AccountResponse[GetTicketClassConfigResponse]:
        """接口英文名：GetTicketClassConfig

        该接口用于查询工单分类配置。

        :returns: GetTicketClassConfigResponse 对象中的 mch_reply_options 表示商家回复选项配置。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetTicketClassConfigResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/platformkf/api_getticketclassconfig.md
        """
        return self._request(
            "POST",
            "/channels/ec/platformkf/getticketclassconfig",
            result_processor=account_response_parser(GetTicketClassConfigResponse),
        )

    @validate_request
    def getmchticketlist(
        self,
        *,
        ticket_state: Optional[int] = None,
        ticket_class_type: Optional[int] = None,
        search_ticket_id: Optional[str] = None,
        search_start_time: Optional[int] = None,
        search_end_time: Optional[int] = None,
        sort_order_type: Optional[int] = None,
        limit: Optional[int] = 10,
        start: Optional[int] = None,
    ) -> AccountResponse[GetMchTicketListResponse]:
        """接口英文名：GetMchTicketList

        该接口用于获取商家工单列表。

        :param ticket_state: 工单状态（1：待商家处理，2：待平台处理，3：已完结），不传则返回所有状态。
        :type ticket_state: Optional[int]
        :param ticket_class_type: 工单类型 (当前仅支持「9:催发货」)。
        :type ticket_class_type: Optional[int]
        :param search_ticket_id: 工单id、订单id，任意其一。
        :type search_ticket_id: Optional[str]
        :param search_start_time: 查询起始时间（Unix 时间戳，秒）-工单的创建时间。
        :type search_start_time: Optional[int]
        :param search_end_time: 查询结束时间（Unix 时间戳，秒）-工单的创建时间。
        :type search_end_time: Optional[int]
        :param sort_order_type: 排序方式（1：按创建时间排序，2：按工单截止时间升序）。
        :type sort_order_type: Optional[int]
        :param limit: 每页数量，默认 10，最大建议不超过 50。
        :type limit: Optional[int]
        :param start: 分页起始偏移量，从 0 开始。
        :type start: Optional[int]
        :returns: GetMchTicketListResponse 对象，包含 ticket_item_list、total。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetMchTicketListResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/platformkf/api_getmchticketlist.md
        """
        return self._request(
            "POST",
            "/channels/ec/platformkf/getmchticketlist",
            json=GetMchTicketListRequest(
                ticket_state=ticket_state,
                ticket_class_type=ticket_class_type,
                search_ticket_id=search_ticket_id,
                search_start_time=search_start_time,
                search_end_time=search_end_time,
                sort_order_type=sort_order_type,
                limit=limit,
                start=start,
            ).to_payload(),
            result_processor=account_response_parser(GetMchTicketListResponse),
        )

    @validate_request
    def getmchticketdetail(
        self, *, ticket_id: str
    ) -> AccountResponse[GetMchTicketDetailResponse]:
        """接口英文名：GetMchTicketDetail

        该接口用于查询工单详情。

        :param ticket_id: 工单id。
        :type ticket_id: str
        :returns: GetMchTicketDetailResponse 对象中的 merchant_ticket 表示工单详细信息，结构同工单列表中的ticket_item_list中的元素。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetMchTicketDetailResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/platformkf/api_getmchticketdetail.md
        """
        return self._request(
            "POST",
            "/channels/ec/platformkf/getmchticketdetail",
            json=GetMchTicketDetailRequest(ticket_id=ticket_id).to_payload(),
            result_processor=account_response_parser(GetMchTicketDetailResponse),
        )

    @validate_request
    def operatemchticket(
        self,
        *,
        ticket_id: str,
        reply_option: int,
        description: Optional[str] = None,
        confer_time: Optional[int] = None,
    ) -> StatusResponse:
        """接口英文名：OperateMchTicket

        该接口用于商户处理商家工单。

        :param ticket_id: 工单 ID。
        :type ticket_id: str
        :param reply_option: 回复选项 ID，对应查询工单分类配置接口返回的 option_id。
        :type reply_option: int
        :param description: 补充说明文字。
        :type description: Optional[str]
        :param confer_time: 商家与用户协商的时间（Unix 时间戳，秒）。
        :type confer_time: Optional[int]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/platformkf/api_operatemchticket.md
        """
        return self._request(
            "POST",
            "/channels/ec/platformkf/operatemchticket",
            json=OperateMchTicketRequest(
                ticket_id=ticket_id,
                reply_option=reply_option,
                description=description,
                confer_time=confer_time,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
