from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from wechat_sdk.core.models import JSONObject, JSONValue
from wechat_sdk.core.models import StatusResponse as StatusResponse


class ActiveAccountBody(TypedDict, total=False):
    """激活账号的 JSON 业务字段。"""

    active_code: Required[JSONValue]
    corp_id: Required[Annotated[JSONValue, Field(alias="corpid")]]
    user_id: Required[Annotated[JSONValue, Field(alias="userid")]]


class ActiveAccountByTypeBody(TypedDict, total=False):
    """指定账号类型激活的 JSON 业务字段。"""

    type: Required[JSONValue]
    corp_id: Required[Annotated[JSONValue, Field(alias="corpid")]]
    user_id: Required[Annotated[JSONValue, Field(alias="userid")]]


class BatchActiveAccountBody(TypedDict, total=False):
    """批量激活账号的 JSON 业务字段。"""

    corp_id: Required[Annotated[JSONValue, Field(alias="corpid")]]
    active_list: Required[list[JSONValue]]


class BatchActiveAccountResponse(StatusResponse):
    """批量激活账号的返回字段。"""

    active_result: JSONValue = Field(None, description="激活结果列表")


class BatchGetActiveInfoByCodeBody(TypedDict, total=False):
    """批量获取激活码详情的 JSON 业务字段。"""

    corp_id: Required[Annotated[JSONValue, Field(alias="corpid")]]
    active_code_list: Required[list[JSONValue]]


class BatchGetActiveInfoByCodeResponse(StatusResponse):
    """批量获取激活码详情的返回字段。"""

    active_info_list: JSONValue = Field(None, description="账号码信息列表")
    invalid_active_code_list: JSONValue = Field(None, description="无效的激活码列表")


class BatchShareActiveCodeBody(TypedDict, total=False):
    """分配激活码给下游/下级企业的 JSON 业务字段。"""

    from_corp_id: Required[Annotated[JSONValue, Field(alias="from_corpid")]]
    to_corp_id: Required[Annotated[JSONValue, Field(alias="to_corpid")]]
    share_list: Required[list[JSONValue]]
    corp_link_type: JSONValue


class BatchShareActiveCodeResponse(StatusResponse):
    """分配激活码给下游/下级企业的返回字段。"""

    share_result: JSONValue = Field(None, description="分配结果，仅分配失败的会返回")


class BatchTransferLicenseBody(TypedDict, total=False):
    """账号继承的 JSON 业务字段。"""

    corp_id: Required[Annotated[JSONValue, Field(alias="corpid")]]
    transfer_list: Required[list[JSONValue]]


class BatchTransferLicenseResponse(StatusResponse):
    """账号继承的返回字段。"""

    transfer_result: JSONValue = Field(None, description="transfer_result")


class CancelOrderBody(TypedDict, total=False):
    """取消订单的 JSON 业务字段。"""

    order_id: Required[JSONValue]
    corp_id: Annotated[JSONValue, Field(alias="corpid")]


class CreateNewOrderBody(TypedDict, total=False):
    """下单购买账号的 JSON 业务字段。"""

    corp_id: Required[Annotated[JSONValue, Field(alias="corpid")]]
    buyer_user_id: Required[Annotated[JSONValue, Field(alias="buyer_userid")]]
    account_count: Required[JSONObject]
    account_duration: Required[JSONObject]


class CreateNewOrderJobBody(TypedDict, total=False):
    """创建多企业新购任务的 JSON 业务字段。"""

    buy_list: Required[list[JSONValue]]
    job_id: Annotated[JSONValue, Field(alias="jobid")]


class CreateNewOrderJobResponse(StatusResponse):
    """创建多企业新购任务的返回字段。"""

    job_id: JSONValue = Field(
        None,
        alias="jobid",
        description="多企业新购任务id，当请求包中未指定jobid时，会生成一个新的jobid返回",
    )
    invalid_list: JSONValue = Field(
        None, description="不合法的新购信息列表，详见**InvalidInfo"
    )


class CreateNewOrderResponse(StatusResponse):
    """下单购买账号的返回字段。"""

    order_id: JSONValue = Field(None, description="订单号")


class CreateRenewOrderJobBody(TypedDict, total=False):
    """创建续期任务的 JSON 业务字段。"""

    corp_id: Required[Annotated[JSONValue, Field(alias="corpid")]]
    account_list: Required[list[JSONValue]]
    job_id: Annotated[JSONValue, Field(alias="jobid")]


class CreateRenewOrderJobResponse(StatusResponse):
    """创建续期任务的返回字段。"""

    job_id: JSONValue = Field(
        None,
        alias="jobid",
        description="任务id，请求包中未指定jobid时，会生成一个新的jobid返回",
    )
    invalid_account_list: JSONValue = Field(None, description="不合法的续期账号列表")


class GetActiveInfoByCodeBody(TypedDict, total=False):
    """获取激活码详情的 JSON 业务字段。"""

    corp_id: Required[Annotated[JSONValue, Field(alias="corpid")]]
    active_code: Required[JSONValue]


class GetActiveInfoByCodeResponse(StatusResponse):
    """获取激活码详情的返回字段。"""

    active_info: JSONValue = Field(None, description="账号码信息")


class GetActiveInfoByUserBody(TypedDict, total=False):
    """获取成员的激活详情的 JSON 业务字段。"""

    corp_id: Required[Annotated[JSONValue, Field(alias="corpid")]]
    user_id: Required[Annotated[JSONValue, Field(alias="userid")]]


class GetActiveInfoByUserResponse(StatusResponse):
    """获取成员的激活详情的返回字段。"""

    active_status: JSONValue = Field(None, description="账号激活状态")
    active_info_list: JSONValue = Field(
        None, description="账号列表，同一个userid同类账号最多只能有一个"
    )


class GetAppLicenseInfoBody(TypedDict, total=False):
    """获取应用的接口许可状态的 JSON 业务字段。"""

    corp_id: Required[Annotated[JSONValue, Field(alias="corpid")]]
    suite_id: Required[JSONValue]
    app_id: Annotated[JSONValue, Field(alias="appid")]


class GetAppLicenseInfoResponse(StatusResponse):
    """获取应用的接口许可状态的返回字段。"""

    license_status: JSONValue = Field(None, description="license检查开启状态")
    trail_info: JSONValue = Field(None, description="应用license试用期信息")
    license_check_time: JSONValue = Field(None, description="接口开启拦截校验时间")


class GetAutoActiveStatusBody(TypedDict, total=False):
    """查询企业的许可自动激活状态的 JSON 业务字段。"""

    corp_id: Required[Annotated[JSONValue, Field(alias="corpid")]]


class GetAutoActiveStatusResponse(StatusResponse):
    """查询企业的许可自动激活状态的返回字段。"""

    auto_active_status: JSONValue = Field(None, description="许可自动激活状态")


class GetOrderBody(TypedDict, total=False):
    """获取订单详情的 JSON 业务字段。"""

    order_id: Required[JSONValue]


class GetOrderResponse(StatusResponse):
    """获取订单详情的返回字段。"""

    order: JSONValue = Field(None, description="订单详情")


class GetUnionOrderBody(TypedDict, total=False):
    """获取多企业订单详情的 JSON 业务字段。"""

    order_id: Required[JSONValue]
    limit: JSONValue
    cursor: JSONValue


class GetUnionOrderResponse(StatusResponse):
    """获取多企业订单详情的返回字段。"""

    order: JSONValue = Field(None, description="订单详情，详见**OrderInfo")
    has_more: JSONValue = Field(None, description="是否有更多")
    next_cursor: JSONValue = Field(
        None, description="分页游标，下次请求时填写到 cursor 以获取之后分页的记录"
    )
    buy_list: JSONValue = Field(
        None, description="多企业购买信息**列表**，详见**BuyInfo"
    )


class ListActivedAccountBody(TypedDict, total=False):
    """获取企业的账号列表的 JSON 业务字段。"""

    corp_id: Required[Annotated[JSONValue, Field(alias="corpid")]]
    limit: JSONValue
    cursor: JSONValue


class ListActivedAccountResponse(StatusResponse):
    """获取企业的账号列表的返回字段。"""

    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )
    has_more: JSONValue = Field(None, description="是否结束")
    account_list: JSONValue = Field(
        None, description="已激活成员列表，已激活过期的也会返回"
    )


class ListOrderAccountBody(TypedDict, total=False):
    """获取订单中的账号列表的 JSON 业务字段。"""

    order_id: Required[JSONValue]
    limit: JSONValue
    cursor: JSONValue


class ListOrderAccountResponse(StatusResponse):
    """获取订单中的账号列表的返回字段。"""

    next_cursor: JSONValue = Field(
        None, description="分页游标，再下次请求时填写以获取之后分页的记录"
    )
    has_more: JSONValue = Field(None, description="是否有更多")
    account_list: JSONValue = Field(None, description="账号列表")


class ListOrderBody(TypedDict, total=False):
    """获取订单列表的 JSON 业务字段。"""

    corp_id: Annotated[JSONValue, Field(alias="corpid")]
    start_time: JSONValue
    end_time: JSONValue
    cursor: JSONValue
    limit: JSONValue


class ListOrderResponse(StatusResponse):
    """获取订单列表的返回字段。"""

    next_cursor: JSONValue = Field(
        None, description="分页游标，再下次请求时填写以获取之后分页的记录"
    )
    has_more: JSONValue = Field(None, description="是否有更多")
    order_list: JSONValue = Field(None, description="订单列表")


class NewOrderJobResultBody(TypedDict, total=False):
    """获取多企业新购订单提交结果的 JSON 业务字段。"""

    job_id: Required[Annotated[JSONValue, Field(alias="jobid")]]


class NewOrderJobResultResponse(StatusResponse):
    """获取多企业新购订单提交结果的返回字段。"""

    status: JSONValue = Field(None, description="订单创建结果")
    order_id: JSONValue = Field(None, description="订单号")
    fail_list: JSONValue = Field(None, description="下单失败的企业及原因")


class PayJobResultBody(TypedDict, total=False):
    """获取订单支付结果的 JSON 业务字段。"""

    job_id: Required[Annotated[JSONValue, Field(alias="jobid")]]


class PayJobResultResponse(StatusResponse):
    """获取订单支付结果的返回字段。"""

    status: JSONValue = Field(None, description="支付任务结果")
    pay_job_result: JSONValue = Field(
        None, description="支付结果的信息，仅在支付失败时返回，详见**PayJobResult"
    )


class SetAutoActiveStatusBody(TypedDict, total=False):
    """设置企业的许可自动激活状态的 JSON 业务字段。"""

    corp_id: Required[Annotated[JSONValue, Field(alias="corpid")]]
    auto_active_status: Required[JSONValue]


class SubmitNewOrderJobBody(TypedDict, total=False):
    """提交多企业新购订单的 JSON 业务字段。"""

    job_id: Required[Annotated[JSONValue, Field(alias="jobid")]]
    buyer_user_id: Required[Annotated[JSONValue, Field(alias="buyer_userid")]]


class SubmitOrderJobBody(TypedDict, total=False):
    """提交续期订单的 JSON 业务字段。"""

    job_id: Required[Annotated[JSONValue, Field(alias="jobid")]]
    buyer_user_id: Required[Annotated[JSONValue, Field(alias="buyer_userid")]]
    account_duration: Required[JSONObject]


class SubmitOrderJobResponse(StatusResponse):
    """提交续期订单的返回字段。"""

    order_id: JSONValue = Field(None, description="订单号")


class SubmitPayJobBody(TypedDict, total=False):
    """提交余额支付订单任务的 JSON 业务字段。"""

    payer_user_id: Required[Annotated[JSONValue, Field(alias="payer_userid")]]
    order_id: Required[JSONValue]


class SubmitPayJobResponse(StatusResponse):
    """提交余额支付订单任务的返回字段。"""

    job_id: JSONValue = Field(None, alias="jobid", description="支付任务的jobid")


class SupportPolicyQueryBody(TypedDict, total=False):
    """民生优惠条件查询的 JSON 业务字段。"""

    corp_id: Required[Annotated[JSONValue, Field(alias="corpid")]]


class SupportPolicyQueryResponse(StatusResponse):
    """民生优惠条件查询的返回字段。"""

    query_result: JSONValue = Field(None, description="查询结果")
    unsatisfied_reason: JSONValue = Field(
        None, description="被查询企业不符合减免条件的原因对应的错误码列表"
    )
