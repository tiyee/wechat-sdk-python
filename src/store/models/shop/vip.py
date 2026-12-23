"""微信小店会员的数据模型."""

from typing import List, Optional

from pydantic import Field

from ....core.models import BaseRequest, BaseResponse, JSONNumber
from ....core.models import StatusResponse as StatusResponse


class GetVipUserScoreInfo(BaseResponse):
    """用户积分信息.

    Attributes:
        score: 用户当前积分余额。
    """

    score: Optional[str] = Field(None, description="用户当前积分余额")


class GetVipUserScoreResponse(BaseResponse):
    """获取用户积分的响应数据.

    Attributes:
        info: 用户积分信息。
    """

    info: Optional[GetVipUserScoreInfo] = Field(None, description="用户积分信息")


class GetUserInfoInfoUserGradeInfo(BaseResponse):
    """用户等级信息.

    Attributes:
        grade: 会员等级。
        experience_value: 当前等级经验值。
    """

    grade: Optional[JSONNumber] = Field(None, description="会员等级")
    experience_value: Optional[JSONNumber] = Field(None, description="当前等级经验值")


class GetUserInfoInfo(BaseResponse):
    """用户信息.

    Attributes:
        open_id: 用户 openid。
        union_id: 用户 unionid。
        user_grade_info: 用户等级信息。
    """

    open_id: Optional[str] = Field(None, alias="openid", description="用户 openid")
    union_id: Optional[str] = Field(None, alias="unionid", description="用户 unionid")
    user_grade_info: Optional[GetUserInfoInfoUserGradeInfo] = Field(
        None, description="用户等级信息"
    )


class GetUserInfoResponse(BaseResponse):
    """获取用户信息的响应数据.

    Attributes:
        info: 用户信息。
    """

    info: Optional[GetUserInfoInfo] = Field(None, description="用户信息")


class GetUserListList(BaseResponse):
    """用户信息条目.

    Attributes:
        open_id: 用户 openid。
        union_id: 用户 unionid。
        user_grade_info: 用户等级信息。
    """

    open_id: Optional[str] = Field(None, alias="openid", description="用户 openid")
    union_id: Optional[str] = Field(None, alias="unionid", description="用户 unionid")
    user_grade_info: Optional[GetUserInfoInfoUserGradeInfo] = Field(
        None, description="用户等级信息"
    )


class GetUserListResponse(BaseResponse):
    """获取用户列表的响应数据.

    Attributes:
        list: 用户信息列表。
        total_num: 会员用户总数。
    """

    list: Optional[List[GetUserListList]] = Field(None, description="用户信息列表")
    total_num: Optional[int] = Field(None, description="会员用户总数")


class GetUserScoreFlowRecordList(BaseResponse):
    """积分流水条目.

    Attributes:
        score: 积分变动值（正数为增加，负数为扣减）。
        source: 流水来源（2：下单-增加积分）。
        remark: 流水备注说明。
    """

    score: Optional[JSONNumber] = Field(
        None, description="积分变动值（正数为增加，负数为扣减）"
    )
    source: Optional[JSONNumber] = Field(None, description="流水来源（2：下单-增加积分")
    remark: Optional[str] = Field(None, description="流水备注说明")


class GetUserScoreFlowRecordResponse(BaseResponse):
    """获取用户积分流水的响应数据.

    Attributes:
        list: 积分流水列表。
        total_num: 流水记录总数。
    """

    list: Optional[List[GetUserScoreFlowRecordList]] = Field(
        None, description="积分流水列表"
    )
    total_num: Optional[int] = Field(None, description="流水记录总数")


class GetVipUserScoreRequest(BaseRequest):
    """获取用户积分的请求参数.

    Attributes:
        open_id: 用户 openid。
    """

    open_id: str = Field(alias="openid", description="用户 openid。")


class GetUserInfoRequest(BaseRequest):
    """获取用户信息的请求参数.

    Attributes:
        open_id: 用户 openid。
    """

    open_id: str = Field(alias="openid", description="用户 openid。")


class GetUserListRequest(BaseRequest):
    """获取用户列表的请求参数.

    Attributes:
        page_size: 每页数量，最大 200。
        page_num: 当前页，从 1 开始。
    """

    page_num: int = Field(ge=1, description="当前页，从 1 开始。")
    page_size: int = Field(le=200, description="每页数量，最大 200。")


class GetUserScoreFlowRecordRequest(BaseRequest):
    """获取用户积分流水的请求参数.

    Attributes:
        open_id: 用户 openid。
        page_num: 当前页，从 1 开始。
        page_size: 每页数量。
    """

    open_id: str = Field(alias="openid", description="用户 openid。")
    page_num: int = Field(ge=1, description="当前页，从 1 开始。")
    page_size: int = Field(description="每页数量。")
