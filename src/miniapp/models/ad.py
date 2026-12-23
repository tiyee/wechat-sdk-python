"""小程序广告的数据模型."""

from typing import List, Optional

from pydantic import Field

from ...core.models import (
    BaseRequest,
    BaseResponse,
    ISODateString,
    JSONObject,
    JSONValue,
    RequestFields,
    RequestObject,
)
from ...core.models import StatusResponse as StatusResponse


class AdvertisingRequestParams(BaseRequest):
    """创建广告行为数据源的查询参数.

    Attributes:
        version: 广告接口版本号。
        timestamp: 请求的 Unix 时间戳（秒）。
        nonce: 请求随机串。
    """

    version: str = Field("v1.0", description="广告接口版本号")
    timestamp: Optional[int] = Field(None, ge=0, description="请求的 Unix 时间戳（秒）")
    nonce: Optional[str] = Field(None, description="请求随机串")


class GetUserActionSetsParams(AdvertisingRequestParams):
    """按数据源 ID、名称或类型分页查询广告行为数据源的查询参数.

    Attributes:
        user_action_set_id: 广告行为数据源 ID。
        account_id: 广告账号 ID。
        wechat_app_id: 关联的微信应用 AppID。
        type: 业务类型。
        name: 广告数据源名称。
        page: 分页页码。
        page_size: 每页记录数。
        fields: 希望返回的业务字段。
    """

    user_action_set_id: Optional[int] = Field(None, description="广告行为数据源 ID")
    account_id: Optional[int] = Field(None, description="广告账号 ID")
    wechat_app_id: Optional[str] = Field(None, description="关联的微信应用 AppID")
    type: Optional[list[str]] = Field(None, description="业务类型")
    name: Optional[str] = Field(None, description="广告数据源名称")
    page: Optional[int] = Field(None, description="分页页码")
    page_size: Optional[int] = Field(None, ge=0, description="每页记录数")
    fields: Optional[list[str]] = Field(None, description="希望返回的业务字段")


class ReportDateRange(RequestFields):
    """报表查询日期范围的字段.

    Attributes:
        start_date: 开始日期。
        end_date: 结束日期。
    """

    start_date: ISODateString
    end_date: ISODateString


class GetUserActionSetReportsParams(AdvertisingRequestParams):
    """查询广告行为数据源报表的查询参数.

    Attributes:
        user_action_set_id: 广告行为数据源 ID。
        account_id: 广告账号 ID。
        date_range: 报表查询日期范围。
        time_granularity: 报表的时间粒度。
        aggregation: 报表聚合维度。
        fields: 希望返回的业务字段。
        page: 分页页码。
        page_size: 每页记录数。
    """

    user_action_set_id: int = Field(description="广告行为数据源 ID")
    account_id: Optional[int] = Field(None, description="广告账号 ID")
    date_range: Optional[RequestObject[ReportDateRange]] = Field(
        None, description="报表查询日期范围"
    )
    time_granularity: Optional[str] = Field(None, description="报表的时间粒度")
    aggregation: Optional[str] = Field(None, description="报表聚合维度")
    fields: Optional[list[str]] = Field(None, description="希望返回的业务字段")
    page: Optional[int] = Field(None, description="分页页码")
    page_size: Optional[int] = Field(None, ge=0, description="每页记录数")


class AdvertisingResponse(BaseResponse):
    """广告服务的返回码及业务数据.

    查询结果中的字段随 fields 选择变化。

    Attributes:
        ret: 平台返回码。
        code: 广告接口的业务返回码。
        message: 业务状态说明。
        data: 接口返回的业务数据。
    """

    ret: Optional[int] = Field(None, description="平台返回码")
    code: Optional[int] = Field(None, description="广告接口的业务返回码")
    message: Optional[str] = Field(None, description="业务状态说明")
    data: Optional[dict[str, JSONValue]] = Field(None, description="接口返回的业务数据")


class AddUserActionSetRequest(BaseRequest):
    """创建广告行为数据源的请求参数.

    Attributes:
        type: 业务类型。
        name: 广告数据源名称。
        description: 广告数据源说明。
        wechat_app_id: 关联的微信应用 AppID。
        account_id: 广告账号 ID。
    """

    type: str = Field(description="业务类型。")
    name: str = Field(description="广告数据源名称。")
    description: Optional[str] = Field(None, description="广告数据源说明。")
    wechat_app_id: Optional[str] = Field(None, description="关联的微信应用 AppID。")
    account_id: Optional[int] = Field(None, description="广告账号 ID。")


class AddUserActionRequest(BaseRequest):
    """回传广告转化行为数据的请求参数.

    Attributes:
        actions: 本次回传的广告行为记录。
        user_action_set_id: 广告行为数据源 ID。
        account_id: 广告账号 ID。
    """

    actions: List[JSONObject] = Field(description="本次回传的广告行为记录。")
    user_action_set_id: int = Field(description="广告行为数据源 ID。")
    account_id: Optional[int] = Field(None, description="广告账号 ID。")
