from typing import List, Optional

from pydantic import Field

from ....core.models import (
    BaseRequest,
    BaseResponse,
    JSONNumber,
    RequestFields,
    RequestObject,
)
from ....core.models import StatusResponse as StatusResponse


class KeysFields(RequestFields, total=False):
    name: Optional[str]
    direction: Optional[str]


class CreateIndexesFields(RequestFields, total=False):
    name: Optional[str]
    unique: Optional[bool]
    keys: Optional[list[KeysFields]]


class DropIndexesFields(RequestFields, total=False):
    name: Optional[str]
    unique: Optional[bool]
    keys: Optional[list[KeysFields]]


class AddDatabaseItemResponse(BaseResponse):
    id_list: Optional[list[str]] = Field(None, description="插入成功的数据集合主键_id")


class AggregateDatabaseResponse(BaseResponse):
    data: Optional[list[str]] = Field(None, description="记录数组")


class DeleteDatabaseItemResponse(BaseResponse):
    deleted: Optional[int] = Field(None, description="删除记录数量")


class ExportDatabaseItemResponse(BaseResponse):
    job_id: Optional[int] = Field(
        None,
        description="导出任务ID，使用getDatabaseMigrateStatus接口查询导出结果，获取文件下载链接",
    )


class GetDatabaseCollectionCollections(BaseResponse):
    name: Optional[str] = Field(None, description="集合名")
    count: Optional[int] = Field(None, description="表中文档数量")
    size: Optional[int] = Field(
        None, description="表的大小（即表中文档总大小），单位：字节"
    )
    index_count: Optional[int] = Field(None, description="索引数量")
    index_size: Optional[int] = Field(None, description="索引占用大小，单位：字节")


class GetDatabaseCollectionPager(BaseResponse):
    offset: Optional[JSONNumber] = Field(None, alias="Offset", description="偏移")
    limit: Optional[JSONNumber] = Field(None, alias="Limit", description="单次查询限制")
    total: Optional[int] = Field(
        None, alias="Total", description="符合查询条件的记录总数"
    )


class GetDatabaseCollectionResponse(BaseResponse):
    collections: Optional[list[GetDatabaseCollectionCollections]] = Field(
        None, description="集合信息"
    )
    pager: Optional[GetDatabaseCollectionPager] = Field(None, description="分页信息")


class GetDatabaseCountResponse(BaseResponse):
    count: Optional[int] = Field(None, description="记录数量")


class GetDatabaseMigrateStatusResponse(BaseResponse):
    status: Optional[str] = Field(None, description="导出状态")
    record_success: Optional[JSONNumber] = Field(None, description="导出成功记录数")
    record_fail: Optional[JSONNumber] = Field(None, description="导出失败记录数")
    error_msg: Optional[str] = Field(None, description="导出错误信息")
    file_url: Optional[str] = Field(None, description="导出文件下载地址")


class GetDatabaseRecordResponse(BaseResponse):
    pager: Optional[GetDatabaseCollectionPager] = Field(None, description="分页信息")
    data: Optional[list[str]] = Field(None, description="记录数组")


class ImportDatabaseItemResponse(BaseResponse):
    job_id: Optional[int] = Field(
        None,
        description="导入任务ID，可使用getDatabaseMigrateStatus接口查询导入进度及结果",
    )


class UpdateDatabaseRecordResponse(BaseResponse):
    matched: Optional[JSONNumber] = Field(None, description="更新条件匹配到的结果数")
    modified: Optional[JSONNumber] = Field(
        None, description="修改的记录数，注意：使用set操作新插入的数据不计入修改数目"
    )
    id: Optional[str] = Field(
        None,
        description="新插入记录的id，注意：只有使用set操作新插入数据时这个字段会有值",
    )


class AddDatabaseCollectionRequest(BaseRequest):
    env: str = Field(description="云环境ID。")
    collection_name: str = Field(description="集合名称。")


class AddDatabaseItemRequest(BaseRequest):
    env: str = Field(description="云环境ID。")
    query: str = Field(description="数据库操作语句。")


class AggregateDatabaseRequest(BaseRequest):
    env: str = Field(description="云环境ID。")
    query: str = Field(description="数据库操作语句。")


class DeleteDatabaseCollectionRequest(BaseRequest):
    env: str = Field(description="云环境ID。")
    collection_name: str = Field(description="集合名称。")


class DeleteDatabaseItemRequest(BaseRequest):
    env: str = Field(description="云环境ID。")
    query: str = Field(description="数据库操作语句。")


class ExportDatabaseItemRequest(BaseRequest):
    env: str = Field(description="云环境ID。")
    file_path: str = Field(
        description="导出文件路径（文件会导出到公共的云存储中，可使用getDownloadTcbFileLink接口获取下载链接）。"
    )
    file_type: int = Field(
        description="导出文件类型，文件格式参考importDatabaseItem接口的文件格式部分。"
    )
    query: str = Field(description="导出条件。")


class GetDatabaseCollectionRequest(BaseRequest):
    env: str = Field(description="云环境ID。")
    limit: Optional[int] = Field(None, description="获取数量限制。")
    offset: Optional[int] = Field(None, description="偏移量。")


class GetDatabaseCountRequest(BaseRequest):
    env: str = Field(description="云环境ID。")
    query: str = Field(description="数据库操作语句。")


class GetDatabaseMigrateStatusRequest(BaseRequest):
    env: str = Field(description="云环境ID。")
    job_id: int = Field(description="迁移任务ID。")


class GetDatabaseRecordRequest(BaseRequest):
    env: str = Field(description="云环境ID。")
    query: str = Field(description="数据库操作语句。")


class ImportDatabaseItemRequest(BaseRequest):
    env: str = Field(description="云环境ID。")
    collection_name: str = Field(description="导入 collection 名。")
    file_path: str = Field(
        description="待导入文件的云存储路径，须先将文件上传至同一环境。"
    )
    file_type: int = Field(description="导入文件类型。1表示JSON。2表示CSV。")
    stop_on_error: bool = Field(description="是否在遇到错误时停止导入。")
    conflict_mode: int = Field(description="冲突处理模式。1表示INSERT。2表示UPSERT。")


class UpdateDatabaseIndexsRequest(BaseRequest):
    env: str = Field(description="云环境ID。")
    collection_name: str = Field(description="集合名称。")
    create_indexes: List[RequestObject[CreateIndexesFields]] = Field(
        description="新增索引。"
    )
    drop_indexes: List[RequestObject[DropIndexesFields]] = Field(
        description="删除索引。"
    )


class UpdateDatabaseRecordRequest(BaseRequest):
    env: str = Field(description="云环境ID。")
    query: str = Field(description="数据库操作语句。")
