# Generated from src/work/api/we_doc/smart_sheet/smart_sheet.py by tools/generate_aio_api.py.
"""企业微信微文档智能表格接口."""

from typing_extensions import Unpack

from .....core.models import StatusResponse
from .....core.responses import response_parser
from ....models.query import WebhookKeyParams
from ....models.we_doc.smart_sheet.smart_sheet import (
    AddFieldGroupBody,
    AddFieldGroupResponse,
    AddFieldsBody,
    AddFieldsResponse,
    AddRecordsBody,
    AddRecordsResponse,
    AddSheetBody,
    AddSheetResponse,
    AddViewBody,
    AddViewResponse,
    DeleteFieldGroupsBody,
    DeleteFieldsBody,
    DeleteRecordsBody,
    DeleteSheetBody,
    DeleteViewsBody,
    GetFieldGroupsBody,
    GetFieldGroupsResponse,
    GetFieldsBody,
    GetFieldsResponse,
    GetRecordsBody,
    GetRecordsResponse,
    GetSheetBody,
    GetSheetResponse,
    GetViewsBody,
    GetViewsResponse,
    UpdateFieldGroupBody,
    UpdateFieldGroupResponse,
    UpdateFieldsBody,
    UpdateFieldsResponse,
    UpdateRecordsBody,
    UpdateRecordsResponse,
    UpdateSheetBody,
    UpdateViewBody,
    UpdateViewResponse,
    WebhookBody,
    WebhookResponse,
)
from ... import WorkAPI


class SmartSheetAPI(WorkAPI):
    """企业微信微文档智能表格接口."""

    async def add_field_group(
        self, **fields: Unpack[AddFieldGroupBody]
    ) -> AddFieldGroupResponse:
        """接口英文名：add_field_group.

        该接口用于添加编组。

        Args:
            **fields (Unpack[AddFieldGroupBody]): AddFieldGroupBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。表格ID。
                name: 必填。编组名称，不能和已有名称重复。
                children: 编组内容。每项可传 field_id。

        Returns:
            AddFieldGroupResponse: 包含 field_group。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101100
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/add_field_group",
            json=self._checked_body(AddFieldGroupBody, fields),
            result_processor=response_parser(AddFieldGroupResponse),
        )

    async def add_fields(self, **fields: Unpack[AddFieldsBody]) -> AddFieldsResponse:
        """接口英文名：add_fields.

        该接口用于添加字段。

        Args:
            **fields (Unpack[AddFieldsBody]): AddFieldsBody 定义的关键字参数。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。表格ID。
                fields: 必填。字段详情。每项可传 field_id、field_title、field_type。

        Returns:
            AddFieldsResponse: 包含 fields。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99904
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/add_fields",
            json=self._checked_body(AddFieldsBody, fields),
            result_processor=response_parser(AddFieldsResponse),
        )

    async def add_records(self, **fields: Unpack[AddRecordsBody]) -> AddRecordsResponse:
        """接口英文名：add_records.

        该接口用于添加记录。

        Args:
            **fields (Unpack[AddRecordsBody]): AddRecordsBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。Smartsheet 子表ID。
                records: 必填。待添加的行，例如 [{"values": {"数量": 1}}]。
                key_type: 单元格键的类型，使用字段标题传 CELL_VALUE_KEY_TYPE_FIELD_TITLE，
                    使用字段 ID 传 CELL_VALUE_KEY_TYPE_FIELD_ID。

        Returns:
            AddRecordsResponse: 包含 records。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99907
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/add_records",
            json=self._checked_body(AddRecordsBody, fields),
            result_processor=response_parser(AddRecordsResponse),
        )

    async def add_sheet(self, **fields: Unpack[AddSheetBody]) -> AddSheetResponse:
        """接口英文名：add_sheet.

        该接口用于添加子表。

        Args:
            **fields (Unpack[AddSheetBody]): AddSheetBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                properties: 智能表属性。可传 sheet_id、title、index。

        Returns:
            AddSheetResponse: 包含 properties。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99896
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/add_sheet",
            json=self._checked_body(AddSheetBody, fields),
            result_processor=response_parser(AddSheetResponse),
        )

    async def add_view(self, **fields: Unpack[AddViewBody]) -> AddViewResponse:
        """接口英文名：add_view.

        该接口用于添加视图。

        Args:
            **fields (Unpack[AddViewBody]): AddViewBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。Smartsheet 子表ID。
                view_title: 必填。视图标题。
                view_type: 必填。视图类型，可选表格、看板、画册、甘特图或日历。甘特图和日历需提供对应属性。
                property_gantt: 甘特视图属性,添加甘特图时必填。
                    须含 start_date_field_id、end_date_field_id。
                property_calendar: 日历视图属性，添加日历视图时必填。
                    须含 start_date_field_id、end_date_field_id。

        Returns:
            AddViewResponse: 包含 view。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99900
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/add_view",
            json=self._checked_body(AddViewBody, fields),
            result_processor=response_parser(AddViewResponse),
        )

    async def delete_field_groups(
        self, **fields: Unpack[DeleteFieldGroupsBody]
    ) -> StatusResponse:
        """接口英文名：delete_field_groups.

        该接口用于删除编组。

        Args:
            **fields (Unpack[DeleteFieldGroupsBody]): DeleteFieldGroupsBody 定义的关键字参数。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。子表ID。
                field_group_ids: 必填。要删除的编组 ID。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101102
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/delete_field_groups",
            json=self._checked_body(DeleteFieldGroupsBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_fields(self, **fields: Unpack[DeleteFieldsBody]) -> StatusResponse:
        """接口英文名：delete_fields.

        该接口用于删除字段。

        Args:
            **fields (Unpack[DeleteFieldsBody]): DeleteFieldsBody 定义的关键字参数。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。表格ID。
                field_ids: 必填。需要删除的字段id列表。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99905
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/delete_fields",
            json=self._checked_body(DeleteFieldsBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_records(
        self, **fields: Unpack[DeleteRecordsBody]
    ) -> StatusResponse:
        """接口英文名：delete_records.

        该接口用于删除记录。

        Args:
            **fields (Unpack[DeleteRecordsBody]): DeleteRecordsBody 定义的关键字参数。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。Smartsheet 子表ID。
                record_ids: 必填。要删除的记录 ID。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99908
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/delete_records",
            json=self._checked_body(DeleteRecordsBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_sheet(self, **fields: Unpack[DeleteSheetBody]) -> StatusResponse:
        """接口英文名：delete_sheet.

        该接口用于删除子表。

        Args:
            **fields (Unpack[DeleteSheetBody]): DeleteSheetBody 定义的关键字参数。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。删除的Smartsheet 子表 ID。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99899
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/delete_sheet",
            json=self._checked_body(DeleteSheetBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def delete_views(self, **fields: Unpack[DeleteViewsBody]) -> StatusResponse:
        """接口英文名：delete_views.

        该接口用于删除视图。

        Args:
            **fields (Unpack[DeleteViewsBody]): DeleteViewsBody 定义的关键字参数。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。Smartsheet 子表ID。
                view_ids: 必填。要删除的视图ID列表。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99901
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/delete_views",
            json=self._checked_body(DeleteViewsBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def get_field_groups(
        self, **fields: Unpack[GetFieldGroupsBody]
    ) -> GetFieldGroupsResponse:
        """接口英文名：get_field_groups.

        该接口用于获取编组。

        Args:
            **fields (Unpack[GetFieldGroupsBody]): GetFieldGroupsBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。表格ID。
                offset: 偏移量，初始值为 0。
                limit: 分页大小 , 每页返回多少条数据。

        Returns:
            GetFieldGroupsResponse: 包含 total、has_more、next、field_groups。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101103
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/get_field_groups",
            json=self._checked_body(GetFieldGroupsBody, fields),
            result_processor=response_parser(GetFieldGroupsResponse),
        )

    async def get_fields(self, **fields: Unpack[GetFieldsBody]) -> GetFieldsResponse:
        """接口英文名：get_fields.

        该接口用于查询字段。

        Args:
            **fields (Unpack[GetFieldsBody]): GetFieldsBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。表格ID。
                offset: 偏移量，初始值为 0。
                limit: 分页大小 , 每页返回多少条数据；当不填写该参数或将该参数设置为 0 时，如果总数大于 1000，一次性返回 1000 个字段，
                    当总数小于 1000 时，返回全部字段；limit 最大值为 1000。
                view_id: 视图 ID。
                field_ids: 由字段 ID 组成的 JSON 数组。
                field_titles: 由字段标题组成的 JSON 数组。

        Returns:
            GetFieldsResponse: 包含 total、fields。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101157
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/get_fields",
            json=self._checked_body(GetFieldsBody, fields),
            result_processor=response_parser(GetFieldsResponse),
        )

    async def get_records(self, **fields: Unpack[GetRecordsBody]) -> GetRecordsResponse:
        """接口英文名：get_records.

        该接口用于查询记录。

        Args:
            **fields (Unpack[GetRecordsBody]): GetRecordsBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。Smartsheet 子表ID。
                view_id: 视图 ID。
                record_ids: 由记录 ID 组成的 JSON 数组。
                key_type: 单元格键的类型，使用字段标题传 CELL_VALUE_KEY_TYPE_FIELD_TITLE，
                    使用字段 ID 传 CELL_VALUE_KEY_TYPE_FIELD_ID。
                field_titles: 返回指定列，由字段标题组成的 JSON 数组 ，
                    key_type 为 `CELL_VALUE_KEY_TYPE_FIELD_TITLE` 时有效。
                field_ids: 返回指定列，由字段 ID 组成的 JSON 数组 ，
                    key_type 为 `CELL_VALUE_KEY_TYPE_FIELD_ID` 时有效。
                sort: 对返回记录进行排序。每项须含 field_title。
                offset: 偏移量，初始值为 0。
                limit: 分页大小 , 每页返回多少条数据；当不填写该参数或将该参数设置为 0 时，如果总数大于 1000，一次性返回 1000 行记录，
                    当总数小于 1000 时，返回全部记录；limit 最大值为 1000。
                ver: 版本号。
                filter_spec: 过滤设置，不支持和sort一起使用。可传 conjunction、conditions。
                need_formula_result: 是否返回公式、引用的结果。

        Returns:
            GetRecordsResponse: 包含 ver。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101158
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/get_records",
            json=self._checked_body(GetRecordsBody, fields),
            result_processor=response_parser(GetRecordsResponse),
        )

    async def get_sheet(self, **fields: Unpack[GetSheetBody]) -> GetSheetResponse:
        """接口英文名：get_sheet.

        该接口用于查询子表。

        Args:
            **fields (Unpack[GetSheetBody]): GetSheetBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 指定子表ID查询。
                need_all_type_sheet: 获取所有类型子表。为true时可获取包含仪表盘和说明页在内的所有类型的子表。

        Returns:
            GetSheetResponse: 包含 sheet_list。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101154
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/get_sheet",
            json=self._checked_body(GetSheetBody, fields),
            result_processor=response_parser(GetSheetResponse),
        )

    async def get_views(self, **fields: Unpack[GetViewsBody]) -> GetViewsResponse:
        """接口英文名：get_views.

        该接口用于查询视图。

        Args:
            **fields (Unpack[GetViewsBody]): GetViewsBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。Smartsheet 子表ID。
                view_ids: 需要查询的视图 ID 数组。
                offset: 偏移量，初始值为 0。
                limit: 分页大小 , 每页返回多少条数据；当不填写该参数或将该参数设置为 0 时，如果总数大于 1000，一次性返回 1000 个视图，
                    当总数小于 1000 时，返回全部视图；limit 最大值为 1000。

        Returns:
            GetViewsResponse: 包含 total、has_more、next、views。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101155
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/get_views",
            json=self._checked_body(GetViewsBody, fields),
            result_processor=response_parser(GetViewsResponse),
        )

    async def update_field_group(
        self, **fields: Unpack[UpdateFieldGroupBody]
    ) -> UpdateFieldGroupResponse:
        """接口英文名：update_field_group.

        该接口用于更新编组。

        Args:
            **fields (Unpack[UpdateFieldGroupBody]): UpdateFieldGroupBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。表格ID。
                field_group_id: 必填。编组id。
                name: 编组名称，不能和已有名称重复。
                children: 编组内容。每项可传 field_id。

        Returns:
            UpdateFieldGroupResponse: 包含 field_group。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101101
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/update_field_group",
            json=self._checked_body(UpdateFieldGroupBody, fields),
            result_processor=response_parser(UpdateFieldGroupResponse),
        )

    async def update_fields(
        self, **fields: Unpack[UpdateFieldsBody]
    ) -> UpdateFieldsResponse:
        """接口英文名：update_fields.

        该接口用于更新字段。

        Args:
            **fields (Unpack[UpdateFieldsBody]): UpdateFieldsBody 定义的关键字参数。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。表格ID。
                fields: 必填。字段详情。每项可传 field_id、field_title、field_type。

        Returns:
            UpdateFieldsResponse: 包含 fields。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99906
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/update_fields",
            json=self._checked_body(UpdateFieldsBody, fields),
            result_processor=response_parser(UpdateFieldsResponse),
        )

    async def update_records(
        self, **fields: Unpack[UpdateRecordsBody]
    ) -> UpdateRecordsResponse:
        """接口英文名：update_records.

        该接口用于更新记录。

        Args:
            **fields (Unpack[UpdateRecordsBody]): UpdateRecordsBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。Smartsheet 子表ID。
                records: 必填。要修改的行，例如 [{"record_id": "row", "values": {"数量": 2}}]。
                key_type: 单元格键的类型，使用字段标题传 CELL_VALUE_KEY_TYPE_FIELD_TITLE，
                    使用字段 ID 传 CELL_VALUE_KEY_TYPE_FIELD_ID。

        Returns:
            UpdateRecordsResponse: 包含 records。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99909
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/update_records",
            json=self._checked_body(UpdateRecordsBody, fields),
            result_processor=response_parser(UpdateRecordsResponse),
        )

    async def update_sheet(self, **fields: Unpack[UpdateSheetBody]) -> StatusResponse:
        """接口英文名：update_sheet.

        该接口用于更新子表。

        Args:
            **fields (Unpack[UpdateSheetBody]): UpdateSheetBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                properties: 要更新的工作表属性。可传 sheet_id、title、index。

        Returns:
            StatusResponse: 微信返回的操作状态，包含错误码和状态说明。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99898
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/update_sheet",
            json=self._checked_body(UpdateSheetBody, fields),
            result_processor=response_parser(StatusResponse),
        )

    async def update_view(self, **fields: Unpack[UpdateViewBody]) -> UpdateViewResponse:
        """接口英文名：update_view.

        该接口用于更新视图。

        Args:
            **fields (Unpack[UpdateViewBody]): UpdateViewBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                doc_id: 必填。文档的docid，协议字段 docid。
                sheet_id: 必填。Smartsheet 子表ID。
                view_id: 必填。视图ID。
                view_title: 视图标题。
                property: 视图的排序/过滤/分组/填色配置。可传 auto_sort、sort_spec、group_spec 等。

        Returns:
            UpdateViewResponse: 包含 view。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/99902
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/update_view",
            json=self._checked_body(UpdateViewBody, fields),
            result_processor=response_parser(UpdateViewResponse),
        )

    async def webhook(
        self, *, key: str, **fields: Unpack[WebhookBody]
    ) -> WebhookResponse:
        """接口英文名：webhook.

        该接口用于通过 Webhook 添加或更新智能表格记录。

        add_records 和 update_records 至少提供一项。

        Args:
            key (str): 目标智能表格 Webhook 地址中的 key。
            **fields (Unpack[WebhookBody]): WebhookBody 定义的关键字参数。除必填项和注明条件的字段外均可省略。
                add_records: 新增记录，与 update_records 至少提供一项。每项须含 values。
                update_records: 更新记录，与 add_records 至少提供一项。每项须含 values、record_id。

        Returns:
            WebhookResponse: 包含 add_records、update_records。

        Raises:
            WorkAPIError: 企业微信拒绝本次操作。
            ValueError: 请求字段或凭据不符合接口要求。

        Notes:
            https://developer.work.weixin.qq.com/document/path/101240
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/wedoc/smartsheet/webhook",
            params=WebhookKeyParams(key=key).to_payload(),
            json=self._checked_body(
                WebhookBody, fields, any_of=("add_records", "update_records")
            ),
            credential=None,
            result_processor=response_parser(WebhookResponse),
        )


SmartsheetAPI = SmartSheetAPI
