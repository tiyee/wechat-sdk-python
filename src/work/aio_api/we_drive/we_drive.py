# Generated from src/work/api/we_drive/we_drive.py by tools/generate_aio_api.py.
"""企业微信微盘接口."""

from typing_extensions import Unpack

from ....core.models import JSONValue, StatusResponse, validate_json_object
from ....core.responses import response_parser
from ...models.we_drive.we_drive import (
    FileAclAddBody,
    FileAclDelBody,
    FileCreateBody,
    FileCreateResponse,
    FileDeleteBody,
    FileDownloadBody,
    FileDownloadResponse,
    FileInfoBody,
    FileInfoResponse,
    FileListBody,
    FileListResponse,
    FileMoveBody,
    FileMoveResponse,
    FileRenameBody,
    FileRenameResponse,
    FileSecureSettingBody,
    FileSettingBody,
    FileShareBody,
    FileShareResponse,
    FileUploadBody,
    FileUploadFinishBody,
    FileUploadFinishResponse,
    FileUploadInitBody,
    FileUploadInitResponse,
    FileUploadPartBody,
    FileUploadResponse,
    GetFilePermissionBody,
    GetFilePermissionResponse,
    MngCapacityResponse,
    MngProInfoResponse,
    NewSpaceInfoBody,
    NewSpaceInfoResponse,
    SpaceAclAddBody,
    SpaceAclDelBody,
    SpaceCreateBody,
    SpaceCreateResponse,
    SpaceDismissBody,
    SpaceInfoBody,
    SpaceInfoResponse,
    SpaceRenameBody,
    SpaceSettingBody,
    SpaceShareBody,
    SpaceShareResponse,
)
from .. import WorkAPI


class WeDriveAPI(WorkAPI):
    """企业微信微盘接口."""

    async def file_acl_add(self, **fields: Unpack[FileAclAddBody]) -> StatusResponse:
        """接口英文名：file_acl_add.

        该接口用于新增指定人。

        Args:
            **fields (Unpack[FileAclAddBody]): FileAclAddBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                file_id: 必填。微盘文件 ID，协议字段 fileid。
                auth_info: 必填。添加成员的信息。每项可传 type、userid、departmentid 等。
                user_id: 成员标识，协议字段 userid。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93039
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_acl_add",
            json=self._checked_body(FileAclAddBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def file_acl_del(self, **fields: Unpack[FileAclDelBody]) -> StatusResponse:
        """接口英文名：file_acl_del.

        该接口用于删除指定人。

        Args:
            **fields (Unpack[FileAclDelBody]): FileAclDelBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                file_id: 必填。微盘文件 ID，协议字段 fileid。
                auth_info: 必填。被移除的成员信息。每项可传 type、userid、departmentid 等。
                user_id: 成员标识，协议字段 userid。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93040
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_acl_del",
            json=self._checked_body(FileAclDelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def file_create(self, **fields: Unpack[FileCreateBody]) -> FileCreateResponse:
        """接口英文名：file_create.

        该接口用于新建文件/微文档。

        Args:
            **fields (Unpack[FileCreateBody]): FileCreateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                space_id: 必填。空间spaceid，协议字段 spaceid。
                father_id: 必填。父目录fileid, 在根目录时为空间spaceid，协议字段 fatherid。
                file_type: 必填。文件类型, 1:文件夹 3:微文档(文档) 4:微文档(表格)。
                file_name: 必填。文件名字。
                user_id: 成员标识，协议字段 userid。

        Returns:
            FileCreateResponse: 包含 file_id、url。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93034
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_create",
            json=self._checked_body(FileCreateBody, fields),
            result_processor=response_parser(FileCreateResponse),
        )

    async def file_delete(self, **fields: Unpack[FileDeleteBody]) -> StatusResponse:
        """接口英文名：file_delete.

        该接口用于删除文件。

        Args:
            **fields (Unpack[FileDeleteBody]): FileDeleteBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                file_id: 必填。微盘文件 ID，协议字段 fileid。
                user_id: 成员标识，协议字段 userid。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93037
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_delete",
            json=self._checked_body(FileDeleteBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def file_download(
        self, **fields: Unpack[FileDownloadBody]
    ) -> FileDownloadResponse:
        """接口英文名：file_download.

        该接口用于下载文件。

        file_id 和 selected_ticket 至少提供一项。

        Args:
            **fields (Unpack[FileDownloadBody]): FileDownloadBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                user_id: 成员标识，协议字段 userid。
                file_id: 待下载的普通文件 ID，不支持文件夹。和 selected_ticket 至少提供一项，协议字段 fileid。
                selected_ticket: 客户端选择文件时返回的临时票据，和 file_id 至少提供一项。

        Returns:
            FileDownloadResponse: 包含 download_url、cookie_name、cookie_value。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93033
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_download",
            json=self._checked_body(
                FileDownloadBody, fields, any_of=("file_id", "selected_ticket")
            ),
            result_processor=self._downloads(
                response_parser(FileDownloadResponse), "download_url"
            ),
        )

    async def file_info(self, **fields: Unpack[FileInfoBody]) -> FileInfoResponse:
        """接口英文名：file_info.

        该接口用于获取微盘文件信息。

        Args:
            **fields (Unpack[FileInfoBody]): FileInfoBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                file_id: 必填。微盘文件 ID，协议字段 fileid。
                user_id: 成员标识，协议字段 userid。

        Returns:
            FileInfoResponse: 包含 file_info。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93038
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_info",
            json=self._checked_body(FileInfoBody, fields),
            result_processor=response_parser(FileInfoResponse),
        )

    async def file_list(self, **fields: Unpack[FileListBody]) -> FileListResponse:
        """接口英文名：file_list.

        该接口用于获取文件列表。

        Args:
            **fields (Unpack[FileListBody]): FileListBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                space_id: 必填。空间spaceid，协议字段 spaceid。
                father_id: 必填。当前目录的fileid,根目录时为空间spaceid，协议字段 fatherid。
                sort_type: 必填。列表排序方式 1:名字升序；2:名字降序；3:大小升序；4:大小降序；5:修改时间升序；6:修改时间降序。
                start: 必填。首次填0, 后续填上一次请求返回的next_start。
                limit: 必填。分批拉取最大文件数, 不超过1000。
                user_id: 成员标识，协议字段 userid。

        Returns:
            FileListResponse: 包含 has_more、next_start、file_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93031
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_list",
            json=self._checked_body(FileListBody, fields),
            result_processor=response_parser(FileListResponse),
        )

    async def file_move(self, **fields: Unpack[FileMoveBody]) -> FileMoveResponse:
        """接口英文名：file_move.

        该接口用于移动文件。

        Args:
            **fields (Unpack[FileMoveBody]): FileMoveBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                father_id: 必填。当前目录的fileid,根目录时为空间spaceid，协议字段 fatherid。
                file_id: 必填。微盘文件 ID，协议字段 fileid。
                user_id: 成员标识，协议字段 userid。
                replace: 目标目录存在同名文件时，传 True 覆盖，传 False 自动重命名移入的文件。

        Returns:
            FileMoveResponse: 包含 file_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93036
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_move",
            json=self._checked_body(FileMoveBody, fields),
            result_processor=response_parser(FileMoveResponse),
        )

    async def file_rename(self, **fields: Unpack[FileRenameBody]) -> FileRenameResponse:
        """接口英文名：file_rename.

        该接口用于重命名文件。

        Args:
            **fields (Unpack[FileRenameBody]): FileRenameBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                file_id: 必填。微盘文件 ID，协议字段 fileid。
                new_name: 必填。重命名后的文件名。
                user_id: 成员标识，协议字段 userid。

        Returns:
            FileRenameResponse: 包含 file。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93035
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_rename",
            json=self._checked_body(FileRenameBody, fields),
            result_processor=response_parser(FileRenameResponse),
        )

    async def file_secure_setting(
        self, **fields: Unpack[FileSecureSettingBody]
    ) -> StatusResponse:
        """接口英文名：file_secure_setting.

        该接口用于修改文件安全设置。

        Args:
            **fields (Unpack[FileSecureSettingBody]): FileSecureSettingBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                file_id: 必填。微盘文件 ID，协议字段 fileid。
                watermark: 文件水印设置。可传 margin_type、show_visitor_name、show_text 等。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97892
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_secure_setting",
            json=self._checked_body(FileSecureSettingBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def file_setting(self, **fields: Unpack[FileSettingBody]) -> StatusResponse:
        """接口英文名：file_setting.

        该接口用于设置微盘文件的分享权限。

        Args:
            **fields (Unpack[FileSettingBody]): FileSettingBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                file_id: 必填。微盘文件 ID，协议字段 fileid。
                auth_scope: 必填。权限范围：1:指定人 2:企业内 3:企业外。
                user_id: 成员标识，协议字段 userid。
                auth: 传 1 允许浏览和下载。专业版企业对普通文档可传 4 仅允许预览，省略则保持原权限。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93041
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_setting",
            json=self._checked_body(FileSettingBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def file_share(self, **fields: Unpack[FileShareBody]) -> FileShareResponse:
        """接口英文名：file_share.

        该接口用于获取分享链接。

        Args:
            **fields (Unpack[FileShareBody]): FileShareBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                file_id: 必填。微盘文件 ID，协议字段 fileid。
                user_id: 成员标识，协议字段 userid。

        Returns:
            FileShareResponse: 包含 share_url。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93042
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_share",
            json=self._checked_body(FileShareBody, fields),
            result_processor=response_parser(FileShareResponse),
        )

    async def file_upload(self, **fields: Unpack[FileUploadBody]) -> FileUploadResponse:
        """接口英文名：file_upload.

        该接口用于上传文件。

        未使用 selected_ticket 时，须提供 space_id 和 father_id。

        Args:
            **fields (Unpack[FileUploadBody]): FileUploadBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                file_name: 必填。文件名字。
                file_base64_content: 必填。文件内容base64（注意：只需要填入文件内容的Base64，
                    不需要添加任何如："data:application/x-javascript;base64" 的数据类型描述信息）。
                user_id: 成员标识，协议字段 userid。
                space_id: 未传 selected_ticket 时必填。目标空间 ID，协议字段 spaceid。
                father_id: 未传 selected_ticket 时必填。父目录 ID，根目录使用空间 ID，协议字段 fatherid。
                selected_ticket: 客户端选择操作产生的临时票据。

        Returns:
            FileUploadResponse: 包含 file_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93032
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_upload",
            json=self._checked_body(
                FileUploadBody,
                fields,
                required=("space_id", "father_id")
                if fields.get("selected_ticket") is None
                else (),
            ),
            result_processor=response_parser(FileUploadResponse),
        )

    async def file_upload_finish(
        self, **fields: Unpack[FileUploadFinishBody]
    ) -> FileUploadFinishResponse:
        """接口英文名：file_upload_finish.

        该接口用于分块上传完成。

        Args:
            **fields (Unpack[FileUploadFinishBody]): FileUploadFinishBody 定义的关键字参数。
                upload_key: 必填。文件上传凭证。不命中秒传时返回，作为file_upload_part参数。

        Returns:
            FileUploadFinishResponse: 包含 file_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98004
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_upload_finish",
            json=self._checked_body(FileUploadFinishBody, fields),
            result_processor=response_parser(FileUploadFinishResponse),
        )

    async def file_upload_init(
        self, **fields: Unpack[FileUploadInitBody]
    ) -> FileUploadInitResponse:
        """接口英文名：file_upload_init.

        该接口用于分块上传初始化。

        Args:
            **fields (Unpack[FileUploadInitBody]): FileUploadInitBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                file_name: 必填。文件名字。
                size: 必填。文件大小。最大支持20G。
                block_sha: 必填。文件分块累积sha值，按分块顺序填入数组。
                space_id: 空间spaceid，协议字段 spaceid。
                father_id: 当前目录的fileid，根目录时为空间spaceid，协议字段 fatherid。
                selected_ticket: 返回的selectedTicket。若填此参数，则不需要填`spaceid`/`fatherid`。
                skip_push_card: 文件创建完成时是否推送企业微信卡片。默认false，即默认推送卡片。

        Returns:
            FileUploadInitResponse: 包含 hit_exist、upload_key、file_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98004
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_upload_init",
            json=self._checked_body(FileUploadInitBody, fields),
            result_processor=response_parser(FileUploadInitResponse),
        )

    async def file_upload_part(
        self, **fields: Unpack[FileUploadPartBody]
    ) -> StatusResponse:
        """接口英文名：file_upload_part.

        该接口用于分块上传文件。

        Args:
            **fields (Unpack[FileUploadPartBody]): FileUploadPartBody 定义的关键字参数。
                upload_key: 必填。文件上传凭证。不命中秒传时返回，作为file_upload_part参数。
                index: 必填。文件分块号。文件内容按2M分块，从1开始。
                file_base64_content: 必填。分块的文件内容base64。
                    （注意：只需要填入文件内容的Base64，
                    不需要添加任何如："data:application/x-javascript;base64" 的数据类型描述信息）。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/98004
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/file_upload_part",
            json=self._checked_body(FileUploadPartBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_file_permission(
        self, **fields: Unpack[GetFilePermissionBody]
    ) -> GetFilePermissionResponse:
        """接口英文名：get_file_permission.

        该接口用于获取文件权限信息。

        Args:
            **fields (Unpack[GetFilePermissionBody]): GetFilePermissionBody 定义的关键字参数。
                file_id: 必填。微盘文件 ID，协议字段 fileid。

        Returns:
            GetFilePermissionResponse: 包含 share_range、secure_setting、inherit_father_auth、file_member_list 等业务字段。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97891
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/get_file_permission",
            json=self._checked_body(GetFilePermissionBody, fields),
            result_processor=response_parser(GetFilePermissionResponse),
        )

    async def mng_capacity(self, **fields: JSONValue) -> MngCapacityResponse:
        """接口英文名：mng_capacity.

        该接口用于获取盘容量信息。

        Args:
            **fields (JSONValue): 按微信字段名传入 JSON 请求体，嵌套对象使用字典。

        Returns:
            MngCapacityResponse: 包含 total_capacity_for_all、total_capacity_for_vip。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95856
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/mng_capacity",
            json=validate_json_object(fields),
            result_processor=response_parser(MngCapacityResponse),
        )

    async def mng_pro_info(self, **fields: JSONValue) -> MngProInfoResponse:
        """接口英文名：mng_pro_info.

        该接口用于获取盘专业版信息。

        Args:
            **fields (JSONValue): 按微信字段名传入 JSON 请求体，嵌套对象使用字典。

        Returns:
            MngProInfoResponse: 包含 is_pro、total_vip_acct_num、use_vip_acct_num、pro_expire_time。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/95856
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/mng_pro_info",
            json=validate_json_object(fields),
            result_processor=response_parser(MngProInfoResponse),
        )

    async def new_space_info(
        self, **fields: Unpack[NewSpaceInfoBody]
    ) -> NewSpaceInfoResponse:
        """接口英文名：new_space_info.

        该接口用于获取空间信息。

        Args:
            **fields (Unpack[NewSpaceInfoBody]): NewSpaceInfoBody 定义的关键字参数。
                space_id: 必填。空间spaceid，协议字段 spaceid。

        Returns:
            NewSpaceInfoResponse: 包含 space_info。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/97878
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/new_space_info",
            json=self._checked_body(NewSpaceInfoBody, fields),
            result_processor=response_parser(NewSpaceInfoResponse),
        )

    async def space_acl_add(self, **fields: Unpack[SpaceAclAddBody]) -> StatusResponse:
        """接口英文名：space_acl_add.

        该接口用于添加成员/部门。

        Args:
            **fields (Unpack[SpaceAclAddBody]): SpaceAclAddBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                space_id: 必填。空间spaceid，协议字段 spaceid。
                auth_info: 必填。被添加的空间成员信息。每项可传 type、userid、departmentid 等。
                user_id: 成员标识，协议字段 userid。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93027
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/space_acl_add",
            json=self._checked_body(SpaceAclAddBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def space_acl_del(self, **fields: Unpack[SpaceAclDelBody]) -> StatusResponse:
        """接口英文名：space_acl_del.

        该接口用于移除成员/部门。

        Args:
            **fields (Unpack[SpaceAclDelBody]): SpaceAclDelBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                space_id: 必填。空间spaceid，协议字段 spaceid。
                auth_info: 必填。被移除的空间成员信息。每项可传 type、userid、departmentid 等。
                user_id: 成员标识，协议字段 userid。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93028
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/space_acl_del",
            json=self._checked_body(SpaceAclDelBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def space_create(
        self, **fields: Unpack[SpaceCreateBody]
    ) -> SpaceCreateResponse:
        """接口英文名：space_create.

        该接口用于新建空间。

        Args:
            **fields (Unpack[SpaceCreateBody]): SpaceCreateBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                space_name: 必填。空间标题。
                user_id: 成员标识，协议字段 userid。
                auth_info: 空间其他成员信息。每项可传 type、userid、departmentid 等。
                space_sub_type: 微盘空间的子类型。

        Returns:
            SpaceCreateResponse: 包含 space_id。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93023
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/space_create",
            json=self._checked_body(SpaceCreateBody, fields),
            result_processor=response_parser(SpaceCreateResponse),
        )

    async def space_dismiss(self, **fields: Unpack[SpaceDismissBody]) -> StatusResponse:
        """接口英文名：space_dismiss.

        该接口用于解散空间。

        Args:
            **fields (Unpack[SpaceDismissBody]): SpaceDismissBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                space_id: 必填。空间spaceid，协议字段 spaceid。
                user_id: 成员标识，协议字段 userid。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93025
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/space_dismiss",
            json=self._checked_body(SpaceDismissBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def space_info(self, **fields: Unpack[SpaceInfoBody]) -> SpaceInfoResponse:
        """接口英文名：space_info.

        该接口用于获取空间信息。

        Args:
            **fields (Unpack[SpaceInfoBody]): SpaceInfoBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                space_id: 必填。空间spaceid，协议字段 spaceid。
                user_id: 成员标识，协议字段 userid。

        Returns:
            SpaceInfoResponse: 包含 space_info。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93026
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/space_info",
            json=self._checked_body(SpaceInfoBody, fields),
            result_processor=response_parser(SpaceInfoResponse),
        )

    async def space_rename(self, **fields: Unpack[SpaceRenameBody]) -> StatusResponse:
        """接口英文名：space_rename.

        该接口用于重命名空间。

        Args:
            **fields (Unpack[SpaceRenameBody]): SpaceRenameBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                space_id: 必填。空间spaceid，协议字段 spaceid。
                space_name: 必填。重命名后的空间名。
                user_id: 成员标识，协议字段 userid。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93024
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/space_rename",
            json=self._checked_body(SpaceRenameBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def space_setting(self, **fields: Unpack[SpaceSettingBody]) -> StatusResponse:
        """接口英文名：space_setting.

        该接口用于修改微盘空间权限。

        Args:
            **fields (Unpack[SpaceSettingBody]): SpaceSettingBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                space_id: 必填。空间spaceid，协议字段 spaceid。
                user_id: 成员标识，协议字段 userid。
                enable_watermark: 是否启用水印。仅专业版企业可设置，省略则保持原设置。
                add_member_only_admin: 是否仅允许管理员增减空间成员和修改文件分享设置，省略则保持原设置。
                enable_share_url: 是否启用成员邀请链接，省略则保持原设置。
                share_url_no_approve: 是否允许通过链接免审批加入空间，省略则保持原设置。
                share_url_no_approve_default_auth: 邀请链接默认权限。
                    1:仅浏览（可下载）2:可编辑 4:可预览（仅专业版企业可设置）；如果不填充此字段为保持原有状态。
                ban_share_external: 是否禁止分享到企业外部。
                default_file_scope: 空间中文件的默认访问范围。
                enable_confidential_mode: 是否开启保密模式。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93029
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/space_setting",
            json=self._checked_body(SpaceSettingBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def space_share(self, **fields: Unpack[SpaceShareBody]) -> SpaceShareResponse:
        """接口英文名：space_share.

        该接口用于获取邀请链接。

        Args:
            **fields (Unpack[SpaceShareBody]): SpaceShareBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                space_id: 必填。空间spaceid，协议字段 spaceid。
                user_id: 成员标识，协议字段 userid。

        Returns:
            SpaceShareResponse: 包含 space_share_url。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/93030
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedrive/space_share",
            json=self._checked_body(SpaceShareBody, fields),
            result_processor=response_parser(SpaceShareResponse),
        )


WedriveAPI = WeDriveAPI
