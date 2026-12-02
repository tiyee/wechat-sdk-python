# Generated from src/official_account/api/user_manage/tag.py by tools/generate_aio_api.py.
"""微信公众号 user_manage/tag 接口。"""

from typing import Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.official_account.aio_api._base import OfficialAccountAPI
from wechat_sdk.official_account.models.user_manage.tag import (
    BatchTaggingRequest,
    BatchUntaggingRequest,
    CreateTagRequest,
    CreateTagResponse,
    DeleteTagRequest,
    GetTagFansRequest,
    GetTagFansResponse,
    GetTagIdListRequest,
    GetTagIdListResponse,
    GetTagsResponse,
    StatusResponse,
    UpdateTagRequest,
)

from ....core.request import JSON


class TagAPI(OfficialAccountAPI):
    @renamed_keywords(openid_list="open_id_list", tagid="tag_id")
    @validate_request
    async def batch_tagging(
        self, open_id_list: list[str], tag_id: int
    ) -> StatusResponse:
        """接口英文名：batchTagging

        该接口用于为一批用户添加指定标签。

        :param open_id_list: 粉丝openid列表，最多50个。
        :type open_id_list: list[str]
        :param tag_id: 标签id。
        :type tag_id: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_batchtagging.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_batchtagging.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_batchtagging.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_batchtagging.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/tags/members/batchtagging",
            json=BatchTaggingRequest(
                openid_list=open_id_list, tagid=tag_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(openid_list="open_id_list", tagid="tag_id")
    @validate_request
    async def batch_untagging(
        self, open_id_list: list[str], tag_id: int
    ) -> StatusResponse:
        """接口英文名：batchUntagging

        该接口用于为一批用户移除指定标签。

        :param open_id_list: 粉丝openid列表。
        :type open_id_list: list[str]
        :param tag_id: 标签id。
        :type tag_id: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_batchuntagging.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_batchuntagging.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_batchuntagging.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_batchuntagging.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/tags/members/batchuntagging",
            json=BatchUntaggingRequest(
                openid_list=open_id_list, tagid=tag_id
            ).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def create_tag(self, tag: JSON) -> CreateTagResponse:
        """接口英文名：createTag

        该接口用于为当前账号创建用户标签。

        :param tag: 标签信息。

            - name（str，标签名（30个字符以内））

        :type tag: JSON
        :returns: CreateTagResponse 对象中的 tag 表示标签信息。
        :rtype: CreateTagResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_createtag.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_createtag.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_createtag.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_createtag.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/tags/create",
            json=CreateTagRequest(tag=tag).to_payload(),
            result_processor=response_parser(CreateTagResponse),
        )

    @validate_request
    async def delete_tag(self, *, tag: Optional[JSON] = None) -> StatusResponse:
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
        return await self._arequest(
            "POST",
            "/cgi-bin/tags/delete",
            json=DeleteTagRequest(tag=tag).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @renamed_keywords(tagid="tag_id", next_openid="next_open_id")
    @validate_request
    async def get_tag_fans(
        self,
        *,
        tag_id: Optional[int] = None,
        next_open_id: Optional[str] = None,
    ) -> GetTagFansResponse:
        """接口英文名：getTagFans

        该接口用于分页查询带有指定标签的关注者 OpenID 列表。

        :param tag_id: 标签 ID。
        :type tag_id: Optional[int]
        :param next_open_id: 第一个拉取的OPENID，不填默认从头开始拉取。
        :type next_open_id: Optional[str]
        :returns: GetTagFansResponse 对象，包含 count、data、next_open_id。
        :rtype: GetTagFansResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_gettagfans.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_gettagfans.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_gettagfans.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_gettagfans.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/user/tag/get",
            json=GetTagFansRequest(tagid=tag_id, next_openid=next_open_id).to_payload(),
            result_processor=response_parser(GetTagFansResponse),
        )

    @renamed_keywords(openid="open_id")
    @validate_request
    async def get_tag_id_list(self, open_id: str) -> GetTagIdListResponse:
        """接口英文名：getTagidList

        该接口用于查询指定用户已有的标签 ID 列表。

        :param open_id: 用户 openid。
        :type open_id: str
        :returns: GetTagIdListResponse 对象中的 tag_id_list 表示用户的标签列表。
        :rtype: GetTagIdListResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_gettagidlist.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_gettagidlist.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_gettagidlist.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_gettagidlist.md
        """
        return await self._arequest(
            "POST",
            "/cgi-bin/tags/getidlist",
            json=GetTagIdListRequest(openid=open_id).to_payload(),
            result_processor=response_parser(GetTagIdListResponse),
        )

    @validate_request
    async def get_tags(self) -> GetTagsResponse:
        """接口英文名：getTags

        该接口用于查询当前账号已创建的用户标签。

        :returns: GetTagsResponse 对象中的 tags 表示标签列表。
        :rtype: GetTagsResponse

        适用账号：公众号（仅认证）、服务号（仅认证）。
        官方页面：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_gettags.html
        Markdown：https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_gettags.md
        服务号页面：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_gettags.html
        服务号 Markdown：https://developers.weixin.qq.com/doc/service/api/usermanage/tag/api_gettags.md
        """
        return await self._arequest(
            "GET",
            "/cgi-bin/tags/get",
            result_processor=response_parser(GetTagsResponse),
        )

    @validate_request
    async def update_tag(self, tag: JSON) -> StatusResponse:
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
        return await self._arequest(
            "POST",
            "/cgi-bin/tags/update",
            json=UpdateTagRequest(tag=tag).to_payload(),
            result_processor=response_parser(StatusResponse),
        )
