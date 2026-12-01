from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.externalcontact.batch import (
    GetByUserBody,
    GetByUserResponse,
)


class BatchAPI(WorkAPI):
    def get_by_user(self, **fields: Unpack[GetByUserBody]) -> GetByUserResponse:
        """接口英文名：get_by_user

        该接口用于批量获取客户详情。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[GetByUserBody]
        :returns: GetByUserResponse 对象，保留微信返回的业务字段。
        :rtype: GetByUserResponse

        https://developer.work.weixin.qq.com/document/path/92994
        """
        return self._request(
            "POST",
            "/cgi-bin/externalcontact/batch/get_by_user",
            json=self._checked_body(GetByUserBody, fields),
            result_processor=response_parser(GetByUserResponse),
        )
