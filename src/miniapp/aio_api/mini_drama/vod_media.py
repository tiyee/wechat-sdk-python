# Generated from src/miniapp/api/mini_drama/vod_media.py by tools/generate_aio_api.py.
from typing import Optional

from wechat_sdk.core.request import renamed_keywords, validate_request
from wechat_sdk.core.responses import response_parser
from wechat_sdk.miniapp.aio_api._base import MiniAppAPI
from wechat_sdk.miniapp.models.mini_drama.vod_media import (
    DeleteMediaRequest,
    GetMediaLinkRequest,
    GetMediaLinkResponse,
    GetMediaRequest,
    GetMediaResponse,
    ListMediaRequest,
    ListMediaResponse,
    StatusResponse,
)


class VodMediaAPI(MiniAppAPI):
    DOWNLOAD_HOSTS = (
        "developers.weixin.qq.com",
        "wxapp.tc.qq.com",
        "mpvideo.qpic.cn",
        "mmbiz.qpic.cn",
    )
    DOWNLOAD_SUBDOMAINS = ("wxapp.tc.qq.com",)

    @validate_request
    async def delete_media(self, media_id: int) -> StatusResponse:
        """接口英文名：deleteMedia

        该接口用于删除媒资。

        :param media_id: 媒资文件id。
        :type media_id: int
        :returns: StatusResponse 对象，记录微信返回的操作状态。errcode 为非零值时，客户端抛出接口异常。
        :rtype: StatusResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_media/api_deletemedia.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_media/api_deletemedia.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/deletemedia",
            json=DeleteMediaRequest(media_id=media_id).to_payload(),
            result_processor=response_parser(StatusResponse),
        )

    @validate_request
    async def get_media(self, media_id: int) -> GetMediaResponse:
        """接口英文名：getMedia

        该接口用于获取媒资详细信息。

        :param media_id: 媒资文件id。
        :type media_id: int
        :returns: GetMediaResponse 的 media_info 包含单集媒资详情，可从 media_info.media_id 读取视频 ID，从 media_info.audit_detail 读取审核结果。
        :rtype: GetMediaResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_media/api_getmedia.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_media/api_getmedia.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/getmedia",
            json=GetMediaRequest(media_id=media_id).to_payload(),
            result_processor=self._with_download_urls(
                response_parser(GetMediaResponse),
                "media_info.cover_url",
                "media_info.original_url",
                "media_info.mp4_url",
                "media_info.hls_url",
            ),
        )

    @renamed_keywords(rlimit="r_limit", whref="wh_ref", bkref="bk_ref")
    @validate_request
    async def get_media_link(
        self,
        media_id: int,
        t: int,
        *,
        us: Optional[str] = None,
        exper: Optional[int] = None,
        r_limit: Optional[int] = None,
        wh_ref: Optional[str] = None,
        bk_ref: Optional[str] = None,
    ) -> GetMediaLinkResponse:
        """接口英文名：getMediaLink

        该接口用于获取媒资播放链接。

        :param media_id: 媒资文件id。
        :type media_id: int
        :param t: 播放地址的过期时间戳。
        :type t: int
        :param us: 链接标识。
        :type us: Optional[str]
        :param exper: 试看时长，单位：秒，最大值不能超过视频长度。
        :type exper: Optional[int]
        :param r_limit: 最多允许多少个不同 IP 的终端播放，以十进制表示，最大值为9，不填表示不做限制。
        :type r_limit: Optional[int]
        :param wh_ref: 允许访问的域名列表，支持1条 - 10条，用半角逗号分隔。
        :type wh_ref: Optional[str]
        :param bk_ref: 禁止访问的域名列表，支持1条 - 10条，用半角逗号分隔。
        :type bk_ref: Optional[str]
        :returns: GetMediaLinkResponse 对象中的 media_info 表示媒体播放信息。
        :rtype: GetMediaLinkResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_media/api_getmedialink.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_media/api_getmedialink.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/getmedialink",
            json=GetMediaLinkRequest(
                media_id=media_id,
                t=t,
                us=us,
                exper=exper,
                rlimit=r_limit,
                whref=wh_ref,
                bkref=bk_ref,
            ).to_payload(),
            result_processor=self._with_download_urls(
                response_parser(GetMediaLinkResponse),
                "media_info.cover_url",
                "media_info.mp4_url",
                "media_info.hls_url",
            ),
        )

    @validate_request
    async def list_media(
        self,
        *,
        drama_id: Optional[int] = None,
        media_name: Optional[str] = None,
        media_name_fuzzy: Optional[str] = None,
        start_time: Optional[int] = None,
        end_time: Optional[int] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
    ) -> ListMediaResponse:
        """接口英文名：listMedia

        该接口用于获取媒资列表。

        :param drama_id: 剧目 ID。
        :type drama_id: Optional[int]
        :param media_name: 按媒资名称精确匹配。
        :type media_name: Optional[str]
        :param media_name_fuzzy: 按媒资名称模糊匹配。
        :type media_name_fuzzy: Optional[str]
        :param start_time: 查询时间范围的起点。
        :type start_time: Optional[int]
        :param end_time: 查询时间范围的终点。
        :type end_time: Optional[int]
        :param limit: 每次请求的记录数上限。
        :type limit: Optional[int]
        :param offset: 从首条记录起计算的分页偏移量。
        :type offset: Optional[int]
        :returns: 包含 media_info_list 的 ListMediaResponse 对象。
        :rtype: ListMediaResponse

        适用账号：以微信实际开通的业务权限为准。
        调用凭据：access_token 或 authorizer_access_token。
        官方页面：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_media/api_listmedia.html
        Markdown：https://developers.weixin.qq.com/miniprogram/dev/server/API/minidrama/vod_media/api_listmedia.md
        """
        return await self._arequest(
            "POST",
            "/wxa/sec/vod/listmedia",
            json=ListMediaRequest(
                drama_id=drama_id,
                media_name=media_name,
                media_name_fuzzy=media_name_fuzzy,
                start_time=start_time,
                end_time=end_time,
                limit=limit,
                offset=offset,
            ).to_payload(),
            result_processor=self._with_download_urls(
                response_parser(ListMediaResponse),
                "media_info_list.cover_url",
                "media_info_list.original_url",
                "media_info_list.mp4_url",
                "media_info_list.hls_url",
            ),
        )
