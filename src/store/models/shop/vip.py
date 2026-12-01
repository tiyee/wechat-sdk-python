from typing import List, Optional

from pydantic import Field

from wechat_sdk.core.models import BaseRequest, BaseResponse, JSONNumber
from wechat_sdk.core.models import StatusResponse as StatusResponse


class GetVipUserScoreInfo(BaseResponse):
    score: Optional[str] = Field(None, description="用户当前积分余额")


class GetVipUserScoreResponse(BaseResponse):
    info: Optional[GetVipUserScoreInfo] = Field(None, description="用户积分信息")


class GetUserInfoInfoUserGradeInfo(BaseResponse):
    grade: Optional[JSONNumber] = Field(None, description="会员等级")
    experience_value: Optional[JSONNumber] = Field(None, description="当前等级经验值")


class GetUserInfoInfo(BaseResponse):
    open_id: Optional[str] = Field(None, alias="openid", description="用户 openid")
    union_id: Optional[str] = Field(None, alias="unionid", description="用户 unionid")
    user_grade_info: Optional[GetUserInfoInfoUserGradeInfo] = Field(
        None, description="用户等级信息"
    )


class GetUserInfoResponse(BaseResponse):
    info: Optional[GetUserInfoInfo] = Field(None, description="用户信息")


class GetUserListList(BaseResponse):
    open_id: Optional[str] = Field(None, alias="openid", description="用户 openid")
    union_id: Optional[str] = Field(None, alias="unionid", description="用户 unionid")
    user_grade_info: Optional[GetUserInfoInfoUserGradeInfo] = Field(
        None, description="用户等级信息"
    )


class GetUserListResponse(BaseResponse):
    list: Optional[List[GetUserListList]] = Field(None, description="用户信息列表")
    total_num: Optional[int] = Field(None, description="会员用户总数")


class GetUserScoreFlowRecordList(BaseResponse):
    score: Optional[JSONNumber] = Field(
        None, description="积分变动值（正数为增加，负数为扣减）"
    )
    source: Optional[JSONNumber] = Field(None, description="流水来源（2：下单-增加积分")
    remark: Optional[str] = Field(None, description="流水备注说明")


class GetUserScoreFlowRecordResponse(BaseResponse):
    list: Optional[List[GetUserScoreFlowRecordList]] = Field(
        None, description="积分流水列表"
    )
    total_num: Optional[int] = Field(None, description="流水记录总数")


class GetVipUserScoreRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="用户 openid。")


class GetUserInfoRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="用户 openid。")


class GetUserListRequest(BaseRequest):
    page_num: int = Field(ge=1, description="当前页，从 1 开始。")
    page_size: int = Field(le=200, description="每页数量，最大 200。")


class GetUserScoreFlowRecordRequest(BaseRequest):
    open_id: str = Field(alias="openid", description="用户 openid。")
    page_num: int = Field(ge=1, description="当前页，从 1 开始。")
    page_size: int = Field(description="每页数量。")
