"""公众号服务端调用示例。直接运行本文件可离线回放模板消息发送流程。"""

from typing import Any, Dict, Iterator, Optional

import httpx

from wechat_sdk_python.core import MemoryTokenStore
from wechat_sdk_python.core.models import AccessTokenResponse
from wechat_sdk_python.official_account import OfficialAccountClient
from wechat_sdk_python.official_account.api.base import BaseAPI
from wechat_sdk_python.official_account.api.draft_box.draft_manage import DraftManageAPI
from wechat_sdk_python.official_account.api.notify.template import TemplateAPI
from wechat_sdk_python.official_account.api.public import PublicAPI
from wechat_sdk_python.official_account.api.user_manage.user_info import UserInfoAPI
from wechat_sdk_python.official_account.api.we_data.news import NewsAPI
from wechat_sdk_python.official_account.models.public import FreePublishGetResponse
from wechat_sdk_python.official_account.models.we_data.news import (
    GetArticleReadResponse,
)


def get_credentials(app_id: str, secret: str) -> AccessTokenResponse:
    """返回 access_token 和 expires_in，供调用方缓存。"""
    with OfficialAccountClient(app_id=app_id, secret_id=secret) as client:
        return BaseAPI(client).get_stable_access_token()


def publish_article(
    client: OfficialAccountClient, title: str, content: str, cover_id: str
) -> str:
    """用永久封面素材创建并提交草稿，返回用于查询状态的 publish_id。"""
    article = {
        "article_type": "news",
        "title": title,
        "content": content,
        "thumb_media_id": cover_id,
    }
    draft = DraftManageAPI(client).draft_add(articles=[article])
    if not draft.media_id:
        raise ValueError("草稿响应缺少 media_id")
    job = PublicAPI(client).free_publish_submit(media_id=draft.media_id)
    if job.publish_id is None:
        raise ValueError("发布响应缺少 publish_id")
    return str(job.publish_id)


def publication_status(
    client: OfficialAccountClient, publish_id: str
) -> FreePublishGetResponse:
    return PublicAPI(client).free_publish_get(publish_id=publish_id)


def followers(client: OfficialAccountClient) -> Iterator[str]:
    """按微信返回的游标读取下一页，包括空列表的情况。"""
    cursor: Optional[str] = None
    users = UserInfoAPI(client)
    while True:
        page = users.get_fans(next_open_id=cursor)
        if page.data and page.data.open_id:
            yield from page.data.open_id
        cursor = page.next_open_id
        if not cursor:
            return


def daily_reads(token: str, day: str) -> GetArticleReadResponse:
    """按 YYYY-MM-DD 日期查询已开放的每日阅读指标。"""
    store = MemoryTokenStore()
    store.set("access_token", token)
    with OfficialAccountClient(token_store=store) as client:
        return NewsAPI(client).get_article_read(begin_date=day, end_date=day)


def send_template(
    client: OfficialAccountClient,
    open_id: str,
    template_id: str,
    data: Dict[str, Any],
) -> int:
    """返回微信受理消息时分配的 msgid。"""
    message = TemplateAPI(client).send_template_message(open_id, template_id, data)
    if not isinstance(message.msg_id, int):
        raise ValueError("模板消息响应缺少整数 msgid")
    return message.msg_id


def offline_example() -> int:
    def wechat(request: httpx.Request) -> httpx.Response:
        if request.url.path == "/cgi-bin/stable_token":
            return httpx.Response(
                200, json={"access_token": "demo-token", "expires_in": 7200}
            )
        if request.url.path == "/cgi-bin/message/template/send":
            return httpx.Response(
                200, json={"errcode": 0, "errmsg": "ok", "msgid": 12345}
            )
        raise AssertionError(f"Unexpected endpoint: {request.url.path}")

    with (
        httpx.Client(transport=httpx.MockTransport(wechat)) as http,
        OfficialAccountClient(
            app_id="demo-app", secret_id="demo-secret", http_client=http
        ) as client,
    ):
        return send_template(
            client,
            "demo-openid",
            "demo-template",
            {"thing1": {"value": "取件通知"}},
        )


if __name__ == "__main__":
    print(offline_example())
