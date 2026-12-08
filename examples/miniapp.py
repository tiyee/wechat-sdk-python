"""运行 uv run python examples/miniapp.py，离线演示登录及七个阶段的接口。"""

import json
from io import BytesIO

import httpx

from wechat_sdk_python.miniapp import MiniAppClient
from wechat_sdk_python.miniapp.api.cloud_base.database import DatabaseAPI
from wechat_sdk_python.miniapp.api.express.express_by_business import (
    ExpressByBusinessAPI,
)
from wechat_sdk_python.miniapp.api.mini_drama.vod_file_upload import VodFileUploadAPI
from wechat_sdk_python.miniapp.api.mp_message_management.subscribe_message import (
    SubscribeMessageAPI,
)
from wechat_sdk_python.miniapp.api.student import StudentAPI
from wechat_sdk_python.miniapp.api.user_login import UserLoginAPI
from wechat_sdk_python.miniapp.api.virtual_payment import VirtualPaymentAPI
from wechat_sdk_python.miniapp.events import Event, parse_event


def add_waybill_reply(event: Event, orders: dict) -> bytes:
    """以商户和订单号去重。生产处理器应将此映射持久化并保证原子写入。"""
    key = (event.payload["ShopAppID"], event.payload["OrderID"])
    waybill = orders.setdefault(key, f"DEMO-{len(orders) + 1}")
    return event.reply(
        WayBillID=waybill, ResultCode=0, ResultMsg="ok", WaybillData="##bagAddr##广州##"
    )


def main() -> None:
    responses = {
        "/sns/jscode2session": {
            "openid": "demo-user",
            "session_key": "demo-session-key",
        },
        "/cgi-bin/stable_token": {"access_token": "demo-token", "expires_in": 7200},
        "/cgi-bin/message/subscribe/send": {"errcode": 0},
        "/tcb/databasemigrateexport": {"job_id": 42},
        "/tcb/databasemigratequeryinfo": {"status": "success"},
        "/cgi-bin/express/business/order/get": {"waybill_id": "DEMO-1"},
        "/xpay/query_user_balance": {"balance": 100},
        "/wxa/sec/vod/uploadpart": {"etag": "demo-etag"},
        "/intp/quickcheckstudentidentity": {"bind_status": 3, "is_student": True},
    }

    def replay(request):
        return httpx.Response(200, json=responses[request.url.path])

    with httpx.Client(transport=httpx.MockTransport(replay)) as http:
        with MiniAppClient(
            app_id="demo-app",
            secret_id="demo-secret",
            app_key="sandbox-key",
            http_client=http,
        ) as client:
            login = UserLoginAPI(client).code_to_session("login-code")
            user = login.open_id
            SubscribeMessageAPI(client).send_message(
                "demo-template", user, {"thing1": {"value": "已发货"}}
            )
            job = DatabaseAPI(client).export_database_item(
                "demo-env", "exports/orders.json", 1, 'db.collection("orders").get()'
            )
            if job.job_id is None:
                raise ValueError("导出响应缺少 job_id")
            export = DatabaseAPI(client).get_database_migrate_status(
                "demo-env", job.job_id
            )
            delivery = ExpressByBusinessAPI(client).get_order(
                "order-1", "SF", open_id=user
            )
            balance = VirtualPaymentAPI(client).query_user_balance(
                user,
                1,
                "127.0.0.1",
                session_key=login.session_key,
            )
            part = VodFileUploadAPI(client).upload_part(
                "demo-upload", 1, 1, BytesIO(b"demo-video")
            )
            student = StudentAPI(client).quick_check_student_identity(
                user, "student-code"
            )
            print(
                f"登录成功，导出状态 {export.status}，运单 {delivery.waybill_id}，代币余额 {balance.balance}，分片 {part.etag}，学生身份 {student.is_student}"
            )

    # 本地回放已验签的载荷。HTTP 服务应先通过 Callback.receive 验签。
    orders: dict[tuple[str, str], str] = {}
    payload = {
        "MsgType": "event",
        "Event": "add_waybill",
        "FromUserName": "wechat",
        "ToUserName": "provider",
        "ShopAppID": "demo-app",
        "Token": "first",
        "OrderID": "order-1",
        "BizID": "merchant",
    }
    first = json.loads(add_waybill_reply(parse_event(json.dumps(payload)), orders))
    payload["Token"] = "retry"
    second = json.loads(add_waybill_reply(parse_event(json.dumps(payload)), orders))
    assert first["WayBillID"] == second["WayBillID"] and second["Token"] == "retry"


if __name__ == "__main__":
    main()
