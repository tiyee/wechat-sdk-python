# Generated from src/miniapp/api/cloud_base/database.py by tools/generate_aio_api.py.
"""小程序云开发云数据库接口."""

from typing import List, Optional

from ....core.request import JSON, validate_request
from ....core.responses import response_parser
from ...models.cloud_base.database import (
    AddDatabaseCollectionRequest,
    AddDatabaseItemRequest,
    AddDatabaseItemResponse,
    AggregateDatabaseRequest,
    AggregateDatabaseResponse,
    DeleteDatabaseCollectionRequest,
    DeleteDatabaseItemRequest,
    DeleteDatabaseItemResponse,
    ExportDatabaseItemRequest,
    ExportDatabaseItemResponse,
    GetDatabaseCollectionRequest,
    GetDatabaseCollectionResponse,
    GetDatabaseCountRequest,
    GetDatabaseCountResponse,
    GetDatabaseMigrateStatusRequest,
    GetDatabaseMigrateStatusResponse,
    GetDatabaseRecordRequest,
    GetDatabaseRecordResponse,
    ImportDatabaseItemRequest,
    ImportDatabaseItemResponse,
    StatusResponse,
    UpdateDatabaseIndexsRequest,
    UpdateDatabaseRecordRequest,
    UpdateDatabaseRecordResponse,
)
from .._base import MiniAppAPI


class DatabaseAPI(MiniAppAPI):
    """小程序云开发云数据库接口.

    Attributes:
        DOWNLOAD_HOSTS: 允许下载的主机名。
    """

    DOWNLOAD_HOSTS = ("tcb-mongodb-data-1254135806.cos.ap-shanghai.myqcloud.com",)

    @validate_request
    async def add_database_collection(
        self, env: str, collection_name: str
    ) -> StatusResponse:
        """接口英文名：addDatabaseCollection.

        该接口用于新增集合。

        Args:
            env (str): 云环境ID。
            collection_name (str): 集合名称。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：获得授权的第三方平台。
            调用凭据：authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_adddatabasecollection.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_adddatabasecollection.md
        """
        return await self._arequest(
            "POST",
            "/tcb/databasecollectionadd",
            json=AddDatabaseCollectionRequest(
                env=env, collection_name=collection_name
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def add_database_item(self, env: str, query: str) -> AddDatabaseItemResponse:
        """接口英文名：addDatabaseItem.

        该接口用于数据库插入记录。

        Args:
            env (str): 云环境ID。
            query (str): 数据库操作语句。

        Returns:
            AddDatabaseItemResponse: id_list 表示插入成功的数据集合主键_id。

        Notes:
            适用账号：获得授权的第三方平台。
            调用凭据：authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_adddatabaseitem.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_adddatabaseitem.md
        """
        return await self._arequest(
            "POST",
            "/tcb/databaseadd",
            json=AddDatabaseItemRequest(env=env, query=query).to_payload(),
            result_processor=response_parser(AddDatabaseItemResponse),
        )

    @validate_request
    async def aggregate_database(
        self, env: str, query: str
    ) -> AggregateDatabaseResponse:
        """接口英文名：aggregateDatabase.

        该接口用于执行云数据库的聚合查询。

        Args:
            env (str): 云环境ID。
            query (str): 数据库操作语句。

        Returns:
            AggregateDatabaseResponse: data 表示记录数组。

        Notes:
            适用账号：获得授权的第三方平台。
            调用凭据：authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_aggregatedatabase.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_aggregatedatabase.md
        """
        return await self._arequest(
            "POST",
            "/tcb/databaseaggregate",
            json=AggregateDatabaseRequest(env=env, query=query).to_payload(),
            result_processor=response_parser(AggregateDatabaseResponse),
        )

    @validate_request
    async def delete_database_collection(
        self, env: str, collection_name: str
    ) -> StatusResponse:
        """接口英文名：deleteDatabaseCollection.

        该接口用于删除集合。

        Args:
            env (str): 云环境ID。
            collection_name (str): 集合名称。

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：获得授权的第三方平台。
            调用凭据：authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_deletedatabasecollection.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_deletedatabasecollection.md
        """
        return await self._arequest(
            "POST",
            "/tcb/databasecollectiondelete",
            json=DeleteDatabaseCollectionRequest(
                env=env, collection_name=collection_name
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def delete_database_item(
        self, env: str, query: str
    ) -> DeleteDatabaseItemResponse:
        """接口英文名：deleteDatabaseItem.

        该接口用于数据库删除记录。

        Args:
            env (str): 云环境ID。
            query (str): 数据库操作语句。

        Returns:
            DeleteDatabaseItemResponse: deleted 表示删除记录数量。

        Notes:
            适用账号：获得授权的第三方平台。
            调用凭据：authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_deletedatabaseitem.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_deletedatabaseitem.md
        """
        return await self._arequest(
            "POST",
            "/tcb/databasedelete",
            json=DeleteDatabaseItemRequest(env=env, query=query).to_payload(),
            result_processor=response_parser(DeleteDatabaseItemResponse),
        )

    @validate_request
    async def export_database_item(
        self, env: str, file_path: str, file_type: int, query: str
    ) -> ExportDatabaseItemResponse:
        """接口英文名：exportDatabaseItem.

        该接口用于将云数据库记录导出到文件。

        Args:
            env (str): 云环境ID。
            file_path (str): 导出文件路径（文件会导出到公共的云存储中，可使用getDownloadTcbFileLink接口获取下载链接）。
            file_type (int): 导出文件类型，文件格式参考importDatabaseItem接口的文件格式部分。
            query (str): 导出条件。

        Returns:
            ExportDatabaseItemResponse: 包含 job_id 的 ExportDatabaseItemResponse 对象。

        Notes:
            适用账号：获得授权的第三方平台。
            调用凭据：authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_exportdatabaseitem.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_exportdatabaseitem.md
        """
        return await self._arequest(
            "POST",
            "/tcb/databasemigrateexport",
            json=ExportDatabaseItemRequest(
                env=env, file_path=file_path, file_type=file_type, query=query
            ).to_payload(),
            result_processor=response_parser(ExportDatabaseItemResponse),
        )

    @validate_request
    async def get_database_collection(
        self,
        env: str,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> GetDatabaseCollectionResponse:
        """接口英文名：getDatabaseCollection.

        该接口用于获取集合信息。

        Args:
            env (str): 云环境ID。
            limit (Optional[int]): 获取数量限制。
            offset (Optional[int]): 偏移量。

        Returns:
            GetDatabaseCollectionResponse: 包含 collections、pager。

        Notes:
            适用账号：获得授权的第三方平台。
            调用凭据：authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_getdatabasecollection.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_getdatabasecollection.md
        """
        return await self._arequest(
            "POST",
            "/tcb/databasecollectionget",
            json=GetDatabaseCollectionRequest(
                env=env, limit=limit, offset=offset
            ).to_payload(),
            result_processor=response_parser(GetDatabaseCollectionResponse),
        )

    @validate_request
    async def get_database_count(
        self, env: str, query: str
    ) -> GetDatabaseCountResponse:
        """接口英文名：getDatabaseCount.

        该接口用于统计集合记录数。

        Args:
            env (str): 云环境ID。
            query (str): 数据库操作语句。

        Returns:
            GetDatabaseCountResponse: count 表示记录数量。

        Notes:
            适用账号：获得授权的第三方平台。
            调用凭据：authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_getdatabasecount.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_getdatabasecount.md
        """
        return await self._arequest(
            "POST",
            "/tcb/databasecount",
            json=GetDatabaseCountRequest(env=env, query=query).to_payload(),
            result_processor=response_parser(GetDatabaseCountResponse),
        )

    @validate_request
    async def get_database_migrate_status(
        self, env: str, job_id: int
    ) -> GetDatabaseMigrateStatusResponse:
        """接口英文名：getDatabaseMigrateStatus.

        该接口用于数据库迁移状态查询。

        Args:
            env (str): 云环境ID。
            job_id (int): 迁移任务ID。

        Returns:
            GetDatabaseMigrateStatusResponse: 包含 status、record_success、record_fail、error_msg 等字段。

        Notes:
            适用账号：获得授权的第三方平台。
            调用凭据：authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_getdatabasemigratestatus.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_getdatabasemigratestatus.md
        """
        return await self._arequest(
            "POST",
            "/tcb/databasemigratequeryinfo",
            json=GetDatabaseMigrateStatusRequest(env=env, job_id=job_id).to_payload(),
            result_processor=self._with_download_urls(
                response_parser(GetDatabaseMigrateStatusResponse), "file_url"
            ),
        )

    @validate_request
    async def get_database_record(
        self, env: str, query: str
    ) -> GetDatabaseRecordResponse:
        """接口英文名：getDatabaseRecord.

        该接口用于数据库查询记录。

        Args:
            env (str): 云环境ID。
            query (str): 数据库操作语句。

        Returns:
            GetDatabaseRecordResponse: 包含 pager、data。

        Notes:
            适用账号：获得授权的第三方平台。
            调用凭据：authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_getdatabaserecord.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_getdatabaserecord.md
        """
        return await self._arequest(
            "POST",
            "/tcb/databasequery",
            json=GetDatabaseRecordRequest(env=env, query=query).to_payload(),
            result_processor=response_parser(GetDatabaseRecordResponse),
        )

    @validate_request
    async def import_database_item(
        self,
        env: str,
        collection_name: str,
        file_path: str,
        file_type: int,
        stop_on_error: bool,
        conflict_mode: int,
    ) -> ImportDatabaseItemResponse:
        """接口英文名：importDatabaseItem.

        该接口用于将数据文件导入云数据库。

        Args:
            env (str): 云环境ID。
            collection_name (str): 导入 collection 名。
            file_path (str): 待导入文件的云存储路径，须先将文件上传至同一环境。
            file_type (int): 导入文件类型。1表示JSON。2表示CSV。
            stop_on_error (bool): 是否在遇到错误时停止导入。
            conflict_mode (int): 冲突处理模式。1表示INSERT。2表示UPSERT。

        Returns:
            ImportDatabaseItemResponse: 包含 job_id 的 ImportDatabaseItemResponse 对象。

        Notes:
            适用账号：获得授权的第三方平台。
            调用凭据：authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_importdatabaseitem.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_importdatabaseitem.md
        """
        return await self._arequest(
            "POST",
            "/tcb/databasemigrateimport",
            json=ImportDatabaseItemRequest(
                env=env,
                collection_name=collection_name,
                file_path=file_path,
                file_type=file_type,
                stop_on_error=stop_on_error,
                conflict_mode=conflict_mode,
            ).to_payload(),
            result_processor=response_parser(ImportDatabaseItemResponse),
        )

    @validate_request
    async def update_database_indexs(
        self,
        env: str,
        collection_name: str,
        create_indexes: List[JSON],
        drop_indexes: List[JSON],
    ) -> StatusResponse:
        """接口英文名：updateDatabaseIndex.

        该接口用于更新数据库索引。

        Args:
            env (str): 云环境ID。
            collection_name (str): 集合名称。
            create_indexes (List[JSON]): 新增索引。
                每个元素使用以下字段。

                - name（str，索引名）
                - unique（bool，是否唯一）
                - keys（对象列表，索引字段）
            drop_indexes (List[JSON]): 删除索引。
                每个元素使用以下字段。

                - name（str，索引名）
                - unique（bool，是否唯一）
                - keys（对象列表，索引字段）

        Returns:
            StatusResponse: 记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。

        Notes:
            适用账号：获得授权的第三方平台。
            调用凭据：authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_updatedatabaseindexs.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_updatedatabaseindexs.md
        """
        return await self._arequest(
            "POST",
            "/tcb/updateindex",
            json=UpdateDatabaseIndexsRequest(
                env=env,
                collection_name=collection_name,
                create_indexes=create_indexes,
                drop_indexes=drop_indexes,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def update_database_record(
        self, env: str, query: str
    ) -> UpdateDatabaseRecordResponse:
        """接口英文名：updateDatabaseRecord.

        该接口用于数据库更新记录。

        Args:
            env (str): 云环境ID。
            query (str): 数据库操作语句。

        Returns:
            UpdateDatabaseRecordResponse: 包含 matched、modified、id。

        Notes:
            适用账号：获得授权的第三方平台。
            调用凭据：authorizer_access_token。
            官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_updatedatabaserecord.html
            Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_updatedatabaserecord.md
        """
        return await self._arequest(
            "POST",
            "/tcb/databaseupdate",
            json=UpdateDatabaseRecordRequest(env=env, query=query).to_payload(),
            result_processor=response_parser(UpdateDatabaseRecordResponse),
        )
