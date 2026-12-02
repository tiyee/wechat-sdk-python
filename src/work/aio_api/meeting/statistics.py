# Generated from src/work/api/meeting/statistics.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.meeting.statistics import (
    GetStartListBody,
    GetStartListResponse,
)


class StatisticsAPI(WorkAPI):
    async def get_start_list(
        self, **fields: Unpack[GetStartListBody]
    ) -> GetStartListResponse:
        """接口英文名：get_start_list

        该接口用于获取会议发起记录。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetStartListBody]
        :returns: GetStartListResponse 对象，保留微信返回的业务字段。
        :rtype: GetStartListResponse

        https://developer.work.weixin.qq.com/document/path/99651
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/meeting/statistics/get_start_list",
            json=self._checked_body(GetStartListBody, fields),
            result_processor=response_parser(GetStartListResponse),
        )
