"""运行本文件可离线回放公众号 URL 验证、文本回复、关注欢迎语及重复推送。"""

import hashlib
import json
import sqlite3
import time
from contextlib import closing
from typing import Mapping

from wechat_sdk_python.official_account import OfficialAccountClient
from wechat_sdk_python.official_account.callback import Callback
from wechat_sdk_python.official_account.events import SubscribeEvent
from wechat_sdk_python.official_account.messages import Message, TextMessage
from wechat_sdk_python.official_account.replies import TextReply


def handle_get(callback: Callback, query: Mapping[str, str]) -> bytes:
    return callback.verify_url(
        signature=query["signature"],
        timestamp=query["timestamp"],
        nonce=query["nonce"],
        echo_str=query["echostr"],
    )


def prepare_inbox(db: sqlite3.Connection) -> None:
    db.execute(
        "CREATE TABLE IF NOT EXISTS inbox ("
        "account TEXT NOT NULL, delivery_key TEXT NOT NULL, message TEXT NOT NULL,"
        "PRIMARY KEY (account, delivery_key))"
    )


def enqueue_once(db: sqlite3.Connection, msg: Message) -> None:
    fields = msg.model_dump(exclude_unset=True)
    if "MsgId" in fields:
        delivery_key = ["message", str(fields["MsgId"])]
    else:
        delivery_key = [
            "event",
            msg.from_user_name,
            msg.create_time,
            msg.msg_type,
            fields.get("Event"),
            fields.get("EventKey"),
        ]
    with db:
        db.execute(
            "INSERT INTO inbox (account, delivery_key, message) VALUES (?, ?, ?) "
            "ON CONFLICT(account, delivery_key) DO NOTHING",
            (
                msg.to_user_name,
                json.dumps(delivery_key),
                msg.model_dump_json(exclude_unset=True),
            ),
        )


def handle_post(
    callback: Callback,
    query: Mapping[str, str],
    raw_body: bytes,
    db: sqlite3.Connection,
) -> bytes:
    incoming = callback.receive(
        raw_body,
        timestamp=query["timestamp"],
        nonce=query["nonce"],
        signature=query.get("signature", ""),
        msg_signature=query.get("msg_signature", ""),
        encrypt_type=query.get("encrypt_type"),
    )
    msg = incoming.message
    if isinstance(msg, TextMessage):
        return callback.reply(incoming, TextReply(content=f"收到：{msg.content}"))
    if isinstance(msg, SubscribeEvent):
        return callback.reply(incoming, TextReply(content="欢迎关注！"))
    # 持久化成功后再应答，微信重试时同一投递只会入队一次。
    enqueue_once(db, msg)
    return callback.ack()


def main() -> None:
    token, timestamp, nonce = "demo-token", str(int(time.time())), "123"
    signature = hashlib.sha1(
        "".join(sorted((token, timestamp, nonce))).encode()
    ).hexdigest()
    query = {
        "timestamp": timestamp,
        "nonce": nonce,
        "signature": signature,
        "echostr": "001",
    }
    common = b"<xml><ToUserName>gh_demo</ToUserName><FromUserName>alice</FromUserName><CreateTime>1714112445</CreateTime>"
    text = (
        common
        + "<MsgType>text</MsgType><MsgId>123</MsgId><Content>你好</Content></xml>".encode()
    )
    follow = common + b"<MsgType>event</MsgType><Event>subscribe</Event></xml>"
    unfollow = common + b"<MsgType>event</MsgType><Event>unsubscribe</Event></xml>"
    with (
        OfficialAccountClient(callback_token=token) as client,
        closing(sqlite3.connect(":memory:")) as db,
    ):
        prepare_inbox(db)
        print(handle_get(client.callback, query).decode())
        for body in (text, follow, unfollow, unfollow):
            print(handle_post(client.callback, query, body, db).decode())
        print("入队条数", db.execute("SELECT COUNT(*) FROM inbox").fetchone()[0])


if __name__ == "__main__":
    main()
