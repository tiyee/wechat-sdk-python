"""微信公众号 usermanage/tag 接口。"""

from typing import Optional

from wechat_sdk.core.request import validate_request
from wechat_sdk.core.responses import (
    AccountResponse,
    account_response_parser,
    response_parser,
)
from wechat_sdk.official_account.models.usermanage.tag import (
    BatchTaggingRequest,
    BatchUntaggingRequest,
    CreateTagRequest,
    CreateTagResponse,
    DeleteTagRequest,
    GetTagFansRequest,
    GetTagFansResponse,
    GetTagidListRequest,
    GetTagIdListResponse,
    GetTagsResponse,
    StatusResponse,
    UpdateTagRequest,
)

from ....core.request import JSON
from ...base_api import OfficialAccountAPI


class TagAPI(OfficialAccountAPI):
    @validate_request
    def batchtagging(self, openid_list: list[str], tagid: int) -> StatusResponse:
        """接口英文名：batchTagging

        该接口用于为一批用户添加指定标签。

        :param openid_list: 粉丝openid列表，最多50个。
        :type openid_list: list[str]
        :param tagid: 标签id。
        :type tagid: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_batchtagging.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_batchtagging.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_batchtagging.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_batchtagging.md
        """
        return self._request(
            "POST",
            "/cgi-bin/tags/members/batchtagging",
            json=BatchTaggingRequest(openid_list=openid_list, tagid=tagid).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def batchuntagging(self, openid_list: list[str], tagid: int) -> StatusResponse:
        """接口英文名：batchUntagging

        该接口用于为一批用户移除指定标签。

        :param openid_list: 粉丝openid列表。
        :type openid_list: list[str]
        :param tagid: 标签id。
        :type tagid: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_batchuntagging.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_batchuntagging.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_batchuntagging.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_batchuntagging.md
        """
        return self._request(
            "POST",
            "/cgi-bin/tags/members/batchuntagging",
            json=BatchUntaggingRequest(
                openid_list=openid_list, tagid=tagid
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def createtag(self, tag: JSON) -> AccountResponse[CreateTagResponse]:
        """接口英文名：createTag

        该接口用于为当前账号创建用户标签。

        :param tag: 标签信息。

            - name（str，标签名（30个字符以内））

        :type tag: JSON
        :returns: CreateTagResponse 对象中的 tag 表示标签信息。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[CreateTagResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_createtag.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_createtag.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_createtag.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_createtag.md
        """
        return self._request(
            "POST",
            "/cgi-bin/tags/create",
            json=CreateTagRequest(tag=tag).to_payload(),
            result_processor=account_response_parser(CreateTagResponse),
        )

    @validate_request
    def deletetag(self, *, tag: Optional[JSON] = None) -> StatusResponse:
        """接口英文名：deleteTag

        该接口用于删除指定的用户标签。

        :param tag: 标签信息。

            - id（数值，标签ID）

        :type tag: Optional[JSON]
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_deletetag.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_deletetag.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_deletetag.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_deletetag.md
        """
        return self._request(
            "POST",
            "/cgi-bin/tags/delete",
            json=DeleteTagRequest(tag=tag).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    def gettagfans(
        self,
        *,
        tagid: Optional[int] = None,
        next_openid: Optional[str] = None,
    ) -> AccountResponse[GetTagFansResponse]:
        """接口英文名：getTagFans

        该接口用于分页查询带有指定标签的关注者 OpenID 列表。

        :param tagid: 标签 ID。
        :type tagid: Optional[int]
        :param next_openid: 第一个拉取的OPENID，不填默认从头开始拉取。
        :type next_openid: Optional[str]
        :returns: GetTagFansResponse 对象，包含 count、data、next_openid。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetTagFansResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_gettagfans.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_gettagfans.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_gettagfans.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_gettagfans.md
        """
        return self._request(
            "POST",
            "/cgi-bin/user/tag/get",
            json=GetTagFansRequest(tagid=tagid, next_openid=next_openid).to_payload(),
            result_processor=account_response_parser(GetTagFansResponse),
        )

    @validate_request
    def gettagidlist(self, openid: str) -> AccountResponse[GetTagIdListResponse]:
        """接口英文名：getTagidList

        该接口用于查询指定用户已有的标签 ID 列表。

        :param openid: 用户 openid。
        :type openid: str
        :returns: GetTagIdListResponse 对象中的 tagid_list 表示用户的标签列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetTagIdListResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_gettagidlist.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_gettagidlist.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_gettagidlist.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_gettagidlist.md
        """
        return self._request(
            "POST",
            "/cgi-bin/tags/getidlist",
            json=GetTagidListRequest(openid=openid).to_payload(),
            result_processor=account_response_parser(GetTagIdListResponse),
        )

    @validate_request
    def gettags(self) -> AccountResponse[GetTagsResponse]:
        """接口英文名：getTags

        该接口用于查询当前账号已创建的用户标签。

        :returns: GetTagsResponse 对象中的 tags 表示标签列表。仅返回操作状态时为 StatusResponse。
        :rtype: AccountResponse[GetTagsResponse]

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_gettags.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_gettags.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_gettags.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_gettags.md
        """
        return self._request(
            "GET",
            "/cgi-bin/tags/get",
            result_processor=account_response_parser(GetTagsResponse),
        )

    @validate_request
    def updatetag(self, tag: JSON) -> StatusResponse:
        """接口英文名：updateTag

        该接口用于修改指定用户标签的名称。

        :param tag: 标签信息。

            - id（数值，标签id，由微信分配）
            - name（str，修改的标签名，UTF8编码）

        :type tag: JSON
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_updatetag.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_updatetag.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_updatetag.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_updatetag.md
        """
        return self._request(
            "POST",
            "/cgi-bin/tags/update",
            json=UpdateTagRequest(tag=tag).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
