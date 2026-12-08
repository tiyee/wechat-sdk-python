# Generated from src/miniapp/api/b2b/notify.py by tools/generate_aio_api.py.
from typing import Any, List, Optional

from ....core.request import renamed_keywords, validate_request
from ....core.responses import response_parser
from ...models.b2b.notify import (
    GetRetailMessageListRequest,
    GetRetailMessageListResponse,
    RetailNotifyBusinessRequest,
    StatusResponse,
)
from .._base import MiniAppAPI


class NotifyAPI(MiniAppAPI):
    @validate_request
    async def get_retail_message_list(
        self,
        begin_date: str,
        end_date: str,
        *,
        start: Optional[int] = 0,
        offset: Optional[int] = 20,
    ) -> GetRetailMessageListResponse:
        """接口英文名：getRetailMessageList

        该接口用于查询门店助手消息的下发效果。

        :param begin_date: 开始时间，格式为“xxxx-yy-zz”的字符串，例如：“2024-08-01”。
        :type begin_date: str
        :param end_date: 结束时间，格式为“xxxx-yy-zz”的字符串，例如：“2024-08-10”。
        :type end_date: str
        :param start: 分页起始位置，从0开始计数，用于分页查询，默认值为0。
        :type start: Optional[int]
        :param offset: 每页返回的数据条数上限，最大值为1000，默认值为20。
        :type offset: Optional[int]
        :returns: GetRetailMessageListResponse 对象，包含 total_num、data_line。
        :rtype: GetRetailMessageListResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/notify/api_getretailmessagelist.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/notify/api_getretailmessagelist.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/getretailmessagelist",
            json=GetRetailMessageListRequest(
                start=start, offset=offset, begin_date=begin_date, end_date=end_date
            ).to_payload(),
            result_processor=response_parser(GetRetailMessageListResponse),
        )

    @renamed_keywords(type="notification_type")
    @validate_request
    async def retail_notify_business(
        self,
        notification_type: int,
        to_user_list: List[Any],
        *,
        content: Optional[str] = None,
    ) -> StatusResponse:
        """接口英文名：retailNotifyBusiness

        该接口用于模板消息列表及下发。

        :param notification_type: 枚举值参考B2b门店助手模板消息汇总列表。
        :type notification_type: int
        :param to_user_list: 门店负责人openid列表，最多一次发送200个openid。
        :type to_user_list: List[Any]
        :param content: 消息内容，为json格式的字符串，不同类型对应的字符串示例见模板列表。
        :type content: Optional[str]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/notify/api_retailnotifybusiness.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/B2b/notify/api_retailnotifybusiness.md
        """
        return await self._arequest(
            "POST",
            "/wxa/business/retailnotifybusiness",
            json=RetailNotifyBusinessRequest(
                type=notification_type, to_user_list=to_user_list, content=content
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
