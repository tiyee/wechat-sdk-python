# Generated from src/work/api/hr.py by tools/generate_aio_api.py.
from typing import Optional

from ...core.models import JSONObject
from ...core.request import fields, renamed_keywords, validate_request
from ...core.responses import response_parser
from ..models.hr import (
    GetStaffInfoBody,
    GetStaffInfoResponse,
    StaffFieldsResponse,
    UpdateStaffInfoBody,
    UpdateStaffInfoResponse,
)
from . import WorkAPI


class HrAPI(WorkAPI):
    async def get_fields(self) -> StaffFieldsResponse:
        """接口英文名：get_fields

        该接口用于获取员工字段配置。

        代开发应用、第三方应用暂不支持此接口。

        :returns: StaffFieldsResponse 对象，保留微信返回的业务字段。
        :rtype: StaffFieldsResponse

        https://developer.work.weixin.qq.com/document/path/99131
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/hr/get_fields",
            unsupported=("customized", "third-party"),
            result_processor=response_parser(StaffFieldsResponse),
        )

    @renamed_keywords(userid="user_id", fieldids="field_ids")
    @validate_request
    async def get_staff_info(
        self,
        *,
        user_id: str,
        get_all: Optional[bool] = None,
        field_ids: Optional[list[JSONObject]] = None,
    ) -> GetStaffInfoResponse:
        """接口英文名：get_staff_info

        该接口用于获取员工花名册信息。

        代开发应用、第三方应用暂不支持此接口。

        :param user_id: 企业通讯录中的成员 UserID。
        :type user_id: str
        :param get_all: 取得全部字段时传 True，否则需提供 field_ids。
        :type get_all: Optional[bool]
        :param field_ids: 要读取的员工花名册字段标识列表，按接口的字段对象格式传入。
        :type field_ids: Optional[list[JSONObject]]
        :returns: GetStaffInfoResponse 对象，保留微信返回的业务字段。
        :rtype: GetStaffInfoResponse

        https://developer.work.weixin.qq.com/document/path/99132
        """
        if not get_all and not field_ids:
            raise ValueError(
                "Provide field_ids or request all fields with get_all=True"
            )
        return await self._arequest(
            "POST",
            "/cgi-bin/hr/get_staff_info",
            json=self._checked_body(
                GetStaffInfoBody,
                fields(userid=user_id, get_all=get_all, fieldids=field_ids),
            ),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(GetStaffInfoResponse),
        )

    @renamed_keywords(userid="user_id")
    @validate_request
    async def update_staff_info(
        self,
        *,
        user_id: str,
        update_items: Optional[list[JSONObject]] = None,
        remove_items: Optional[list[JSONObject]] = None,
        insert_items: Optional[list[JSONObject]] = None,
    ) -> UpdateStaffInfoResponse:
        """接口英文名：update_staff_info

        该接口用于更新员工花名册信息。

        代开发应用、第三方应用暂不支持此接口。

        :param user_id: 企业通讯录中的成员 UserID。
        :type user_id: str
        :param update_items: 要更新的员工花名册字段及其新值。
        :type update_items: Optional[list[JSONObject]]
        :param remove_items: 要从员工花名册中整组删除的可重复字段记录。
        :type remove_items: Optional[list[JSONObject]]
        :param insert_items: 要在员工花名册的可重复字段组中新增的字段组及其值。
        :type insert_items: Optional[list[JSONObject]]
        :returns: UpdateStaffInfoResponse 对象，保留微信返回的业务字段。
        :rtype: UpdateStaffInfoResponse

        https://developer.work.weixin.qq.com/document/path/99133
        """
        if not (update_items or remove_items or insert_items):
            raise ValueError(
                "Provide at least one staff field update, removal or insertion"
            )
        return await self._arequest(
            "POST",
            "/cgi-bin/hr/update_staff_info",
            json=self._checked_body(
                UpdateStaffInfoBody,
                fields(
                    userid=user_id,
                    update_items=update_items,
                    remove_items=remove_items,
                    insert_items=insert_items,
                ),
            ),
            unsupported=("customized", "third-party"),
            result_processor=response_parser(UpdateStaffInfoResponse),
        )
