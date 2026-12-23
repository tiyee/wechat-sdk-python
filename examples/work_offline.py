"""用模拟的企业微信服务端演示收发消息、接收票据和取证，全程无需网络."""

import asyncio
import base64
import json
import time

import httpx
from defusedxml import ElementTree

from wechat_sdk_python.work import WorkClient, WorkHardwareClient, WorkThirdPartyClient
from wechat_sdk_python.work.aio_api.open_hw import OpenHwAPI
from wechat_sdk_python.work.api.message import MessageAPI
from wechat_sdk_python.work.callback import MemoryTicketStore
from wechat_sdk_python.work.callback.models import TextMessage
from wechat_sdk_python.work.callback.replies import TextReply
from wechat_sdk_python.work.crypto import CipherBox

# 仅用于本地演示。生产环境为每个接收地址配置独立的 Token 和密钥。
_CONFIG = dict(
    token="demo", encoding_aes_key=base64.b64encode(bytes(range(32))).decode()[:-1]
)
_PLATFORM = CipherBox(**_CONFIG)


def packet(receiver: str, content: str) -> tuple[bytes, dict[str, str]]:
    """模拟平台发送一份已签名的加密请求.

    Args:
        receiver: 本例中的 corp、suite 或 model。
        content: 型号推送使用 JSON，其余使用 XML。

    Returns:
        tuple[bytes, dict[str, str]]: 原始请求体及 URL 查询参数。
    """
    encrypted = _PLATFORM.seal(content.encode(), receiver)
    stamp, nonce = str(int(time.time())), "demo"
    body = (
        json.dumps({"tousername": receiver, "encrypt": encrypted})
        if receiver == "model"
        else f"<xml><ToUserName>{receiver}</ToUserName><Encrypt>{encrypted}</Encrypt></xml>"
    )
    return body.encode(), {
        "timestamp": stamp,
        "nonce": nonce,
        "msg_signature": _PLATFORM.sign(stamp, nonce, encrypted),
    }


def simulate_api(request: httpx.Request) -> httpx.Response:
    """核对 SDK 发出的请求并返回模拟响应.

    Args:
        request: 由 HTTPX 模拟传输层拦截的请求。

    Returns:
        httpx.Response: 模拟的令牌或发送结果。
    """
    path = request.url.path
    if path == "/cgi-bin/gettoken":
        return httpx.Response(
            200, json={"access_token": "app-token", "expires_in": 7200}
        )
    data = json.loads(request.content)
    if path == "/cgi-bin/message/send":
        assert request.url.params["access_token"] == "app-token"
        assert data["touser"] == "member" and data["text"]["content"] == "发货通知"
        return httpx.Response(200, json={"errcode": 0, "msgid": "1"})
    kind = {
        "/cgi-bin/service/get_suite_token": "suite",
        "/cgi-bin/openhw/get_model_token": "model",
    }[path]
    assert data[f"{kind}_ticket"] == f"demo-{kind}"
    return httpx.Response(
        200, json={f"{kind}_access_token": "issued", "expires_in": 7200}
    )


def messages(client: WorkClient) -> None:
    """验证接收地址、被动回复文本，再主动发送一条应用消息.

    Args:
        client: 绑定模拟传输层的企业应用客户端。
    """
    callback = client.callback(**_CONFIG)
    challenge = _PLATFORM.seal(b"echo", "corp")
    echo = callback.verify_url(
        echostr=challenge,
        timestamp="123",
        nonce="demo",
        msg_signature=_PLATFORM.sign("123", "demo", challenge),
    )
    assert echo == b"echo"

    @callback.on(TextMessage)
    def reply(message: TextMessage) -> TextReply:
        """回复收到的文本.

        Args:
            message: 通过校验的应用文本消息。

        Returns:
            TextReply: 发给原发送者的文本回复。
        """
        return TextReply(content=f"收到{message.content}")

    body, query = packet(
        "corp",
        "<xml><ToUserName>corp</ToUserName><FromUserName>member</FromUserName>"
        "<CreateTime>1700000000</CreateTime><MsgType>text</MsgType><Content>订单</Content>"
        "<MsgId>10001</MsgId><AgentID>1</AgentID></xml>",
    )
    result = callback.dispatch(body, **query)
    envelope = ElementTree.fromstring(result.body)
    plain = _PLATFORM.open(
        envelope.findtext("Encrypt"),
        envelope.findtext("MsgSignature"),
        envelope.findtext("TimeStamp"),
        envelope.findtext("Nonce"),
        "corp",
    )
    assert ElementTree.fromstring(plain).findtext("Content") == "收到订单"
    MessageAPI(client).send(
        agent_id=1, to_user="member", msg_type="text", text={"content": "发货通知"}
    )


async def main() -> None:
    """演示同步收发消息和套件取证，以及异步接收型号票据和取证."""
    tickets = MemoryTicketStore()
    with httpx.Client(transport=httpx.MockTransport(simulate_api)) as pool:
        with WorkClient(app_id="corp", secret_id="secret", http_client=pool) as app:
            messages(app)
        with WorkThirdPartyClient(
            suite_id="suite",
            suite_secret="secret",
            ticket_store=tickets,
            http_client=pool,
        ) as suite:
            commands = suite.suite_callback(**_CONFIG)
            body, query = packet(
                "suite",
                "<xml><SuiteId>suite</SuiteId><InfoType>suite_ticket</InfoType>"
                f"<TimeStamp>{int(time.time())}</TimeStamp><SuiteTicket>demo-suite</SuiteTicket></xml>",
            )
            result = commands.dispatch(body, **query)
            assert result.body == b"success"
            token = suite.get_suite_access_token()
            assert token == "issued"
        async with WorkHardwareClient(
            model_id="model",
            model_secret="secret",
            ticket_store=tickets,
            http_client=pool,
        ) as hardware:
            callback = hardware.callback(**_CONFIG)
            body, query = packet(
                "model",
                json.dumps(
                    {
                        "msg_type": "event",
                        "base_info": {
                            "model_id": "model",
                            "service_corpid": "provider",
                            "req_id": "1",
                            "createtime": int(time.time()),
                        },
                        "event": {
                            "event_type": "model_ticket",
                            "model_ticket": "demo-model",
                        },
                    }
                ),
            )
            result = await callback.adispatch(body, **query)
            assert result.ticket_update == "saved"
            response = await OpenHwAPI(hardware).get_model_token()
            assert response.model_access_token == "issued"
    print("离线验证通过，已模拟应用消息收发、套件取证和型号取证。")


if __name__ == "__main__":
    asyncio.run(main())
