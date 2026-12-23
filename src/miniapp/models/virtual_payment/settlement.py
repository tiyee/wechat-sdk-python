"""小程序虚拟支付结算的数据模型."""

from typing import Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse, JSONNumber
from ....core.models import StatusResponse as StatusResponse


class CreateWithdrawOrderResponse(BaseResponse):
    """创建提现单的响应数据.

    Attributes:
        withdraw_no: 提现单号。
        wx_withdraw_no: 提现单的微信侧单号。
    """

    withdraw_no: Optional[str] = Field(None, description="提现单号")
    wx_withdraw_no: Optional[str] = Field(None, description="提现单的微信侧单号")


class QueryBizBalanceBalanceAvailable(BaseResponse):
    """可提现余额的字段.

    Attributes:
        amount: 可提现余额，单位元。
        currency_code: 币种（一般为CNY）。
    """

    amount: Optional[str] = Field(None, description="可提现余额，单位元")
    currency_code: Optional[str] = Field(None, description="币种（一般为CNY）")


class QueryBizBalanceResponse(BaseResponse):
    """查询商家账户可提现余额的响应数据.

    Attributes:
        balance_available: 可提现余额。
    """

    balance_available: Optional[QueryBizBalanceBalanceAvailable] = Field(
        None, description="可提现余额"
    )


class QueryTransferAccountAcctList(BaseResponse):
    """广告金充值账户条目.

    Attributes:
        transfer_account_name: 充值账户名称。
        transfer_account_uid: 充值账户 uid。
        transfer_account_agency_id: 充值账户服务商账号 id。
        transfer_account_agency_name: 充值账户服务商账号名称。
        state: 0-待审核，1-审核通过，2-审核驳回。
        bind_result: 1-绑定成功，2-绑定失败。
        error_msg: 错误信息。
    """

    transfer_account_name: Optional[str] = Field(None, description="充值账户名称")
    transfer_account_uid: Optional[JSONNumber] = Field(None, description="充值账户 uid")
    transfer_account_agency_id: Optional[int] = Field(
        None, description="充值账户服务商账号 id"
    )
    transfer_account_agency_name: Optional[str] = Field(
        None, description="充值账户服务商账号名称"
    )
    state: Optional[JSONNumber] = Field(
        None, description="0-待审核，1-审核通过，2-审核驳回"
    )
    bind_result: Optional[JSONNumber] = Field(
        None, description="1-绑定成功，2-绑定失败"
    )
    error_msg: Optional[str] = Field(None, description="错误信息")


class QueryTransferAccountResponse(BaseResponse):
    """查询广告金充值账户的响应数据.

    Attributes:
        acct_list: 广告金充值账户列表。
    """

    acct_list: Optional[list[QueryTransferAccountAcctList]] = Field(
        None, description="广告金充值账户列表"
    )


class QueryWithdrawOrderResponse(BaseResponse):
    """查询提现单的响应数据.

    Attributes:
        withdraw_no: 提现单号。
        status: 提现状态，1-创建成功，提现中 2-提现成功 3-提现失败。
        withdraw_amount: 提现金额。
        wx_withdraw_no: 提现单的微信侧单号。
        withdraw_success_timestamp: 提现单成功的秒级时间戳。
        create_time: 提现单创建时间。
        fail_reason: 提现失败的原因。
    """

    withdraw_no: Optional[str] = Field(None, description="提现单号")
    status: Optional[int] = Field(
        None, description="提现状态，1-创建成功，提现中 2-提现成功 3-提现失败"
    )
    withdraw_amount: Optional[str] = Field(None, description="提现金额")
    wx_withdraw_no: Optional[str] = Field(None, description="提现单的微信侧单号")
    withdraw_success_timestamp: Optional[str] = Field(
        None, description="提现单成功的秒级时间戳"
    )
    create_time: Optional[str] = Field(None, description="提现单创建时间")
    fail_reason: Optional[str] = Field(None, description="提现失败的原因")


class BindTransferAccountRequest(BaseRequest):
    """绑定广告金充值账户的请求参数.

    Attributes:
        transfer_account_uid: 充值账户 uid。
        transfer_account_org_name: 充值账户主体名称。
        env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
    """

    transfer_account_uid: Optional[int] = Field(None, description="充值账户 uid。")
    transfer_account_org_name: Optional[str] = Field(
        None, description="充值账户主体名称。"
    )
    env: Optional[int] = Field(
        None,
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。",
    )


class CreateWithdrawOrderRequest(BaseRequest):
    """创建提现单的请求参数.

    Attributes:
        withdraw_no: 提现单单号，长度为[8,32]，字符只允许使用字母、数字、'_'、'-'。
        withdraw_amount: 提现的金额，单位元，例如提现1分钱请使用0.01，允许不传，不传的情况下表示全额提现。
        env: 0-正式环境 1-沙箱环境。
    """

    withdraw_no: str = Field(
        min_length=8,
        max_length=32,
        description="提现单单号，长度为[8,32]，字符只允许使用字母、数字、'_'、'-'。",
    )
    withdraw_amount: Optional[str] = Field(
        None,
        description="提现的金额，单位元，例如提现1分钱请使用0.01，允许不传，不传的情况下表示全额提现。",
    )
    env: int = Field(description="0-正式环境 1-沙箱环境。")


class QueryBizBalanceRequest(BaseRequest):
    """查询商家账户可提现余额的请求参数.

    Attributes:
        env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
    """

    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )


class QueryTransferAccountRequest(BaseRequest):
    """查询广告金充值账户的请求参数.

    Attributes:
        env: 0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。
    """

    env: int = Field(
        description="0-正式环境 1-沙箱环境（仅作为签名校验，查询的结果都是正式环境的）。"
    )


class QueryWithdrawOrderRequest(BaseRequest):
    """查询提现单的请求参数.

    Attributes:
        withdraw_no: 提现单单号。
        env: 0-正式环境 1-沙箱环境。
    """

    withdraw_no: str = Field(description="提现单单号。")
    env: int = Field(description="0-正式环境 1-沙箱环境。")
