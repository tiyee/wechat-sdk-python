from typing import Annotated

from pydantic import Field
from typing_extensions import Required, TypedDict

from ....core.models import JSONObject, JSONValue, StatusResponse


class BatchSearchBody(TypedDict, total=False):
    """通讯录批量搜索的 JSON 业务字段。"""

    auth_corp_id: Required[Annotated[str, Field(alias="auth_corpid")]]
    agent_id: Annotated[int, Field(alias="agentid")]
    query_request_list: Required[list[JSONObject]]


class BatchSearchResponse(StatusResponse):
    """通讯录批量搜索的返回字段。"""

    query_result_list: JSONValue = Field(None, description="搜索结果列表")


class IdTranslateBody(TypedDict, total=False):
    """异步通讯录id转译的 JSON 业务字段。"""

    auth_corp_id: Required[Annotated[str, Field(alias="auth_corpid")]]
    media_id_list: Required[list[str]]
    output_file_name: str
    output_file_format: str


class IdTranslateResponse(StatusResponse):
    """异步通讯录id转译的返回字段。"""

    job_id: JSONValue = Field(
        None, alias="jobid", description="异步任务id，最大长度为64字节"
    )


class SearchBody(TypedDict, total=False):
    """通讯录单个搜索的 JSON 业务字段。"""

    auth_corp_id: Required[Annotated[str, Field(alias="auth_corpid")]]
    query_word: Required[str]
    query_type: int
    query_range: int
    agent_id: Annotated[int, Field(alias="agentid")]
    limit: int
    full_match_field: int
    cursor: str


class SearchResponse(StatusResponse):
    """通讯录单个搜索的返回字段。"""

    query_result: JSONValue = Field(None, description="查询结果")
    is_last: JSONValue = Field(
        None,
        description="根据该字段判断是否是最后一页，若为false，开发者需要使用limit+cursor继续调用",
    )
    next_cursor: JSONValue = Field(
        None,
        description="分页游标，再下次请求时填写以获取之后分页的记录，如果已经没有更多的数据则返回空",
    )


class SortBody(TypedDict, total=False):
    """通讯录userid排序的 JSON 业务字段。"""

    auth_corp_id: Required[Annotated[str, Field(alias="auth_corpid")]]
    user_id_list: Required[Annotated[list[str], Field(alias="useridlist")]]
    sort_options: list[JSONObject]


class SortResponse(StatusResponse):
    """通讯录userid排序的返回字段。"""

    user_id_list: JSONValue = Field(
        None, alias="useridlist", description="排序后的userid列表"
    )


BatchsearchBody = BatchSearchBody
BatchsearchResponse = BatchSearchResponse
