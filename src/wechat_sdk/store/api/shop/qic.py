from typing import Any, List, Optional

from wechat_sdk.core.request import JSON, parse_query, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.store.api._api import StoreAPI
from wechat_sdk.store.models.shop.qic import (
    GetInspectconfigResponse,
    GetInspectSubmitConfigParams,
    GetInspectsubmitconfigResponse,
    PrintInspectCodeRequest,
    PrintInspectCodeResponse,
    RegisterlogisticsRequest,
    StatusResponse,
    SubmitinspectinfoRequest,
)


class QicAPI(StoreAPI):
    @validate_request
    def getinspectconfig(self) -> AccountResponse[GetInspectconfigResponse]:
        """接口英文名：getinspectconfig

        该接口用于查询质检仓配置。

        :returns: GetInspectconfigResponse 对象中的 inspect_config 表示质检仓配置信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetInspectconfigResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/qic/api_getinspectconfig.md
        """
        return self._request(
            "GET",
            "/channels/ec/qic/inspect/config/get",
            result_processor=account_response_parser(GetInspectconfigResponse),
        )

    @validate_request
    def getinspectsubmitconfig(
        self, *, order_id: Optional[str] = None
    ) -> AccountResponse[GetInspectsubmitconfigResponse]:
        """接口英文名：getinspectsubmitconfig

        该接口用于查询送检配置模板信息。

        :param order_id: 订单id。
        :type order_id: Optional[str]
        :returns: GetInspectsubmitconfigResponse 对象中的 submit_config 表示送检配置模板信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetInspectsubmitconfigResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/qic/api_getinspectsubmitconfig.md
        """
        return self._request(
            "GET",
            "/channels/ec/qic/inspect/submitconfig/get",
            params=parse_query(GetInspectSubmitConfigParams, {"order_id": order_id}),
            result_processor=account_response_parser(GetInspectsubmitconfigResponse),
        )

    @validate_request
    def printinspectcode(
        self, *, order_id: str
    ) -> AccountResponse[PrintInspectCodeResponse]:
        """接口英文名：printinspectcode

        该接口用于打印质检码。

        :param order_id: 订单id。
        :type order_id: str
        :returns: PrintInspectCodeResponse 对象，业务结果位于 data，其中的字段有 backupDeliveryId、backupDeliveryName、boxDTOList。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[PrintInspectCodeResponse]

        https://developers.weixin.qq.com/doc/store/shop/API/qic/api_printinspectcode.md
        """
        return self._request(
            "POST",
            "/channels/ec/qic/inspect/code/print",
            json=PrintInspectCodeRequest(order_id=order_id).to_payload(),
            result_processor=account_response_parser(PrintInspectCodeResponse),
        )

    @validate_request
    def submitinspectinfo(self, *, order_id: str, inspect_info: JSON) -> StatusResponse:
        """接口英文名：submitinspectinfo

        该接口用于绑定送检信息。

        :param order_id: 订单id。
        :type order_id: str
        :param inspect_info: 送检信息。

            - delivery_id（str）
            - backup_delivery_id（str，备用发货快递公司编码）
            - express_insure（bool）
            - express_insure_amount（数值，保价金额（分），当需要保价时必填，且不能高于保价产品金额上限）
            - express_merge（bool）
            - inspect_org_id（str）
            - refund_intercept（数值，售后拦截策略，0-发生售后即拦截；1-部分退款不拦截）
            - inspect_org_name（str，珠宝质检机构名称）
            - warehouse_name（str，质检仓名称(珠宝、沉香订单必填；二奢、潮品订单无需填写)）
            - warehouse_addr（str，质检仓地址(珠宝、沉香订单必填；二奢、潮品订单无需填写)）
            - delivery_product_id（数值）
            - delivery_insure_id（str，保价类型id，当需要保价时必填）
            - backup_delivery_product_id（数值，备用发货快递公司产品id）
            - backup_delivery_insure_id（str，备用发货保价类型id，当需要保价时必填）
            - backup_express_insure（bool）
            - backup_express_insure_amount（数值，备用发货保价金额（分），当需要保价时必填，且不能高于保价产品金额上限）
            - remark（str，备注（限制32个utf8字符））
            - agarwood_inspect_org_id（str）
            - agarwood_inspect_org_name（str）

        :type inspect_info: JSON
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/qic/api_submitinspectinfo.md
        """
        return self._request(
            "POST",
            "/channels/ec/qic/inspect/submit",
            json=SubmitinspectinfoRequest(
                order_id=order_id, inspect_info=inspect_info
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def registerlogistics(
        self, *, order_id_list: List[Any], logistics_info: JSON
    ) -> StatusResponse:
        """接口英文名：registerlogistics

        该接口用于自寄快递送检。

        :param order_id_list: 订单号列表。
        :type order_id_list: List[Any]
        :param logistics_info: 快递物流信息。

            - waybill_id（str，快递单号）
            - delivery_id（str）
            - delivery_name（str）
            - delivery_type（数值，发货方式，1: 自寄快递发货）

        :type logistics_info: JSON
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        https://developers.weixin.qq.com/doc/store/shop/API/qic/api_registerlogistics.md
        """
        return self._request(
            "POST",
            "/channels/ec/qic/inspect/register_logistics",
            json=RegisterlogisticsRequest(
                order_id_list=order_id_list, logistics_info=logistics_info
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
