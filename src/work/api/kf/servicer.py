from typing_extensions import Unpack

from wechat_sdk.core.responses import response_parser
from wechat_sdk.work.api import WorkAPI
from wechat_sdk.work.models.kf.servicer import (
    AddBody,
    AddResponse,
    DelBody,
    DelResponse,
    ListResponse,
)


class ServicerAPI(WorkAPI):
    def add(self, **fields: Unpack[AddBody]) -> AddResponse:
        """接口英文名：add

        该接口用于添加接待人员。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[AddBody]
        :returns: AddResponse 对象，保留微信返回的业务字段。
        :rtype: AddResponse

        https://developer.work.weixin.qq.com/document/path/94646
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/servicer/add",
            json=self._checked_body(AddBody, fields),
            result_processor=response_parser(AddResponse),
        )

    def del_(self, **fields: Unpack[DelBody]) -> DelResponse:
        """接口英文名：del

        该接口用于删除接待人员。

        :param fields: 按微信字段名传入 JSON 请求体，嵌套对象使用字典。
        :type fields: Unpack[DelBody]
        :returns: DelResponse 对象，保留微信返回的业务字段。
        :rtype: DelResponse

        https://developer.work.weixin.qq.com/document/path/94647
        """
        return self._request(
            "POST",
            "/cgi-bin/kf/servicer/del",
            json=self._checked_body(DelBody, fields),
            result_processor=response_parser(DelResponse),
        )

    def list(self, *, open_kfid: str) -> ListResponse:
        """接口英文名：list

        该接口用于获取接待人员列表。

        :type open_kfid: str
        :returns: ListResponse 对象，保留微信返回的业务字段。
        :rtype: ListResponse

        https://developer.work.weixin.qq.com/document/path/94645
        """
        return self._request(
            "GET",
            "/cgi-bin/kf/servicer/list",
            params={"open_kfid": open_kfid},
            result_processor=response_parser(ListResponse),
        )
