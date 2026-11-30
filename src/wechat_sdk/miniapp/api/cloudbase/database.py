from typing import List, Optional

from wechat_sdk.core.request import JSON, validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.miniapp.base_api import MiniAppAPI
from wechat_sdk.miniapp.models.cloudbase.database import (
    AddDatabaseCollectionRequest,
    AddDatabaseItemRequest,
    AddDataBaseItemResponse,
    AggregateDatabaseRequest,
    AggregateDataBaseResponse,
    DeleteDatabaseCollectionRequest,
    DeleteDatabaseItemRequest,
    DeleteDataBaseItemResponse,
    ExportDatabaseItemRequest,
    ExportDataBaseItemResponse,
    GetDatabaseCollectionRequest,
    GetDataBaseCollectionResponse,
    GetDatabaseCountRequest,
    GetDataBaseCountResponse,
    GetDatabaseMigrateStatusRequest,
    GetDataBaseMigrateStatusResponse,
    GetDatabaseRecordRequest,
    GetDataBaseRecordResponse,
    ImportDatabaseItemRequest,
    ImportDataBaseItemResponse,
    StatusResponse,
    UpdatedatabaseindexsRequest,
    UpdateDatabaseRecordRequest,
    UpdateDataBaseRecordResponse,
)


class DatabaseAPI(MiniAppAPI):
    DOWNLOAD_HOSTS = ("tcb-mongodb-data-1254135806.cos.ap-shanghai.myqcloud.com",)

    @validate_request
    def adddatabasecollection(self, env: str, collection_name: str) -> StatusResponse:
        """接口英文名：addDatabaseCollection

        该接口用于新增集合。

        :param env: 云环境ID。
        :type env: str
        :param collection_name: 集合名称。
        :type collection_name: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：获得授权的第三方平台。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_adddatabasecollection.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_adddatabasecollection.md
        """
        return self._request(
            "POST",
            "/tcb/databasecollectionadd",
            json=AddDatabaseCollectionRequest(
                env=env, collection_name=collection_name
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def adddatabaseitem(
        self, env: str, query: str
    ) -> AccountResponse[AddDataBaseItemResponse]:
        """接口英文名：addDatabaseItem

        该接口用于数据库插入记录。

        :param env: 云环境ID。
        :type env: str
        :param query: 数据库操作语句。
        :type query: str
        :returns: AddDataBaseItemResponse 对象中的 id_list 表示插入成功的数据集合主键_id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AddDataBaseItemResponse]

        适用账号：获得授权的第三方平台。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_adddatabaseitem.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_adddatabaseitem.md
        """
        return self._request(
            "POST",
            "/tcb/databaseadd",
            json=AddDatabaseItemRequest(env=env, query=query).to_payload(),
            result_processor=account_response_parser(AddDataBaseItemResponse),
        )

    @validate_request
    def aggregatedatabase(
        self, env: str, query: str
    ) -> AccountResponse[AggregateDataBaseResponse]:
        """接口英文名：aggregateDatabase

        该接口用于执行云数据库的聚合查询。

        :param env: 云环境ID。
        :type env: str
        :param query: 数据库操作语句。
        :type query: str
        :returns: AggregateDataBaseResponse 对象中的 data 表示记录数组。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[AggregateDataBaseResponse]

        适用账号：获得授权的第三方平台。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_aggregatedatabase.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_aggregatedatabase.md
        """
        return self._request(
            "POST",
            "/tcb/databaseaggregate",
            json=AggregateDatabaseRequest(env=env, query=query).to_payload(),
            result_processor=account_response_parser(AggregateDataBaseResponse),
        )

    @validate_request
    def deletedatabasecollection(
        self, env: str, collection_name: str
    ) -> StatusResponse:
        """接口英文名：deleteDatabaseCollection

        该接口用于删除集合。

        :param env: 云环境ID。
        :type env: str
        :param collection_name: 集合名称。
        :type collection_name: str
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：获得授权的第三方平台。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_deletedatabasecollection.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_deletedatabasecollection.md
        """
        return self._request(
            "POST",
            "/tcb/databasecollectiondelete",
            json=DeleteDatabaseCollectionRequest(
                env=env, collection_name=collection_name
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def deletedatabaseitem(
        self, env: str, query: str
    ) -> AccountResponse[DeleteDataBaseItemResponse]:
        """接口英文名：deleteDatabaseItem

        该接口用于数据库删除记录。

        :param env: 云环境ID。
        :type env: str
        :param query: 数据库操作语句。
        :type query: str
        :returns: DeleteDataBaseItemResponse 对象中的 deleted 表示删除记录数量。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[DeleteDataBaseItemResponse]

        适用账号：获得授权的第三方平台。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_deletedatabaseitem.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_deletedatabaseitem.md
        """
        return self._request(
            "POST",
            "/tcb/databasedelete",
            json=DeleteDatabaseItemRequest(env=env, query=query).to_payload(),
            result_processor=account_response_parser(DeleteDataBaseItemResponse),
        )

    @validate_request
    def exportdatabaseitem(
        self, env: str, file_path: str, file_type: int, query: str
    ) -> AccountResponse[ExportDataBaseItemResponse]:
        """接口英文名：exportDatabaseItem

        该接口用于将云数据库记录导出到文件。

        :param env: 云环境ID。
        :type env: str
        :param file_path: 导出文件路径（文件会导出到公共的云存储中，可使用getDownloadTcbFileLink接口获取下载链接）。
        :type file_path: str
        :param file_type: 导出文件类型，文件格式参考importDatabaseItem接口的文件格式部分。
        :type file_type: int
        :param query: 导出条件。
        :type query: str
        :returns: 包含 job_id 的 ExportDataBaseItemResponse 对象。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ExportDataBaseItemResponse]

        适用账号：获得授权的第三方平台。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_exportdatabaseitem.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_exportdatabaseitem.md
        """
        return self._request(
            "POST",
            "/tcb/databasemigrateexport",
            json=ExportDatabaseItemRequest(
                env=env, file_path=file_path, file_type=file_type, query=query
            ).to_payload(),
            result_processor=account_response_parser(ExportDataBaseItemResponse),
        )

    @validate_request
    def getdatabasecollection(
        self,
        env: str,
        *,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> AccountResponse[GetDataBaseCollectionResponse]:
        """接口英文名：getDatabaseCollection

        该接口用于获取集合信息。

        :param env: 云环境ID。
        :type env: str
        :param limit: 获取数量限制。
        :type limit: Optional[int]
        :param offset: 偏移量。
        :type offset: Optional[int]
        :returns: GetDataBaseCollectionResponse 对象，包含 collections、pager。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetDataBaseCollectionResponse]

        适用账号：获得授权的第三方平台。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_getdatabasecollection.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_getdatabasecollection.md
        """
        return self._request(
            "POST",
            "/tcb/databasecollectionget",
            json=GetDatabaseCollectionRequest(
                env=env, limit=limit, offset=offset
            ).to_payload(),
            result_processor=account_response_parser(GetDataBaseCollectionResponse),
        )

    @validate_request
    def getdatabasecount(
        self, env: str, query: str
    ) -> AccountResponse[GetDataBaseCountResponse]:
        """接口英文名：getDatabaseCount

        该接口用于统计集合记录数。

        :param env: 云环境ID。
        :type env: str
        :param query: 数据库操作语句。
        :type query: str
        :returns: GetDataBaseCountResponse 对象中的 count 表示记录数量。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetDataBaseCountResponse]

        适用账号：获得授权的第三方平台。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_getdatabasecount.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_getdatabasecount.md
        """
        return self._request(
            "POST",
            "/tcb/databasecount",
            json=GetDatabaseCountRequest(env=env, query=query).to_payload(),
            result_processor=account_response_parser(GetDataBaseCountResponse),
        )

    @validate_request
    def getdatabasemigratestatus(
        self, env: str, job_id: int
    ) -> AccountResponse[GetDataBaseMigrateStatusResponse]:
        """接口英文名：getDatabaseMigrateStatus

        该接口用于数据库迁移状态查询。

        :param env: 云环境ID。
        :type env: str
        :param job_id: 迁移任务ID。
        :type job_id: int
        :returns: GetDataBaseMigrateStatusResponse 对象，包含 status、record_success、record_fail、error_msg 等字段。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetDataBaseMigrateStatusResponse]

        适用账号：获得授权的第三方平台。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_getdatabasemigratestatus.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_getdatabasemigratestatus.md
        """
        return self._request(
            "POST",
            "/tcb/databasemigratequeryinfo",
            json=GetDatabaseMigrateStatusRequest(env=env, job_id=job_id).to_payload(),
            result_processor=self._with_download_urls(
                account_response_parser(GetDataBaseMigrateStatusResponse), "file_url"
            ),
        )

    @validate_request
    def getdatabaserecord(
        self, env: str, query: str
    ) -> AccountResponse[GetDataBaseRecordResponse]:
        """接口英文名：getDatabaseRecord

        该接口用于数据库查询记录。

        :param env: 云环境ID。
        :type env: str
        :param query: 数据库操作语句。
        :type query: str
        :returns: GetDataBaseRecordResponse 对象，包含 pager、data。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetDataBaseRecordResponse]

        适用账号：获得授权的第三方平台。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_getdatabaserecord.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_getdatabaserecord.md
        """
        return self._request(
            "POST",
            "/tcb/databasequery",
            json=GetDatabaseRecordRequest(env=env, query=query).to_payload(),
            result_processor=account_response_parser(GetDataBaseRecordResponse),
        )

    @validate_request
    def importdatabaseitem(
        self,
        env: str,
        collection_name: str,
        file_path: str,
        file_type: int,
        stop_on_error: bool,
        conflict_mode: int,
    ) -> AccountResponse[ImportDataBaseItemResponse]:
        """接口英文名：importDatabaseItem

        该接口用于将数据文件导入云数据库。

        :param env: 云环境ID。
        :type env: str
        :param collection_name: 导入 collection 名。
        :type collection_name: str
        :param file_path: 待导入文件的云存储路径，须先将文件上传至同一环境。
        :type file_path: str
        :param file_type: 导入文件类型。1表示JSON。2表示CSV。
        :type file_type: int
        :param stop_on_error: 是否在遇到错误时停止导入。
        :type stop_on_error: bool
        :param conflict_mode: 冲突处理模式。1表示INSERT。2表示UPSERT。
        :type conflict_mode: int
        :returns: 包含 job_id 的 ImportDataBaseItemResponse 对象。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[ImportDataBaseItemResponse]

        适用账号：获得授权的第三方平台。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_importdatabaseitem.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_importdatabaseitem.md
        """
        return self._request(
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
            result_processor=account_response_parser(ImportDataBaseItemResponse),
        )

    @validate_request
    def updatedatabaseindexs(
        self,
        env: str,
        collection_name: str,
        create_indexes: List[JSON],
        drop_indexes: List[JSON],
    ) -> StatusResponse:
        """接口英文名：updateDatabaseIndex

        该接口用于更新数据库索引。

        :param env: 云环境ID。
        :type env: str
        :param collection_name: 集合名称。
        :type collection_name: str
        :param create_indexes: 新增索引。
            每个元素使用以下字段。

            - name（str，索引名）
            - unique（bool，是否唯一）
            - keys（对象列表，索引字段）

        :type create_indexes: List[JSON]
        :param drop_indexes: 删除索引。
            每个元素使用以下字段。

            - name（str，索引名）
            - unique（bool，是否唯一）
            - keys（对象列表，索引字段）

        :type drop_indexes: List[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：获得授权的第三方平台。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_updatedatabaseindexs.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_updatedatabaseindexs.md
        """
        return self._request(
            "POST",
            "/tcb/updateindex",
            json=UpdatedatabaseindexsRequest(
                env=env,
                collection_name=collection_name,
                create_indexes=create_indexes,
                drop_indexes=drop_indexes,
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def updatedatabaserecord(
        self, env: str, query: str
    ) -> AccountResponse[UpdateDataBaseRecordResponse]:
        """接口英文名：updateDatabaseRecord

        该接口用于数据库更新记录。

        :param env: 云环境ID。
        :type env: str
        :param query: 数据库操作语句。
        :type query: str
        :returns: UpdateDataBaseRecordResponse 对象，包含 matched、modified、id。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[UpdateDataBaseRecordResponse]

        适用账号：获得授权的第三方平台。
        调用凭据：authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_updatedatabaserecord.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/cloudbase/database/api_updatedatabaserecord.md
        """
        return self._request(
            "POST",
            "/tcb/databaseupdate",
            json=UpdateDatabaseRecordRequest(env=env, query=query).to_payload(),
            result_processor=account_response_parser(UpdateDataBaseRecordResponse),
        )
