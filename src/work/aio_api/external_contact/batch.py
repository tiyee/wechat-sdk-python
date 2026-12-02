# Generated from src/work/api/external_contact/batch.py by tools/generate_aio_api.py.
from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.aio_api import WorkAPI
from wechat_sdk.work.models.external_contact.batch import (
    GetByUserBody,
    GetByUserResponse,
)


class BatchAPI(WorkAPI):
    async def get_by_user(self, **fields: Unpack[GetByUserBody]) -> GetByUserResponse:
        """接口英文名：get_by_user

        该接口用于批量获取客户详情。

        :param fields: 已声明的关键字参数使用蛇形命名，嵌套字典使用微信协议字段名。
        :type fields: Unpack[GetByUserBody]
        :returns: GetByUserResponse 对象，保留微信返回的业务字段。
        :rtype: GetByUserResponse

        https://developer.work.weixin.qq.com/document/path/92994
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/externalcontact/batch/get_by_user",
            json=self._checked_body(GetByUserBody, fields),
            result_processor=response_parser(GetByUserResponse),
        )
