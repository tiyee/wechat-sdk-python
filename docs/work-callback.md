# 企业微信回调接入

## 接收企业微信回调

在企业微信后台设置接收地址、Token 和 EncodingAESKey。由你的 Web 服务接收 HTTP 请求，SDK 负责校验签名和接收方、解密消息、分发事件及加密回复。应用消息和套件指令使用 XML，硬件型号票据使用 JSON。

建议在仍获得安全更新的 Python 版本上部署回调服务。Python 3.9.0 和 3.9.1 需要旧版 `cryptography` 才能安装。

### 创建回调组件

只接收回调的服务可以独立创建组件。使用已有客户端时，可调用 `client.callback(token=..., encoding_aes_key=...)` 复用企业 ID。回调 Token 与调用 API 的访问令牌分别配置。

```python
import os

from wechat_sdk_python.work.callback import Callback
from wechat_sdk_python.work.callback.models import TextMessage
from wechat_sdk_python.work.callback.replies import TextReply

callback = Callback.for_corp(
    corp_id=os.environ["CORPID"],
    token=os.environ["CALLBACK_TOKEN"],
    encoding_aes_key=os.environ["CALLBACK_AES_KEY"],
)


@callback.on(TextMessage)
def receive_text(message: TextMessage) -> TextReply:
    """返回文本消息的接收回执.

    Args:
        message: 通过验签的文本消息。

    Returns:
        发送给该成员的被动回复。
    """
    return TextReply(content="已收到你的消息。")
```

在服务启动时注册处理函数。每次投递只调用最具体的匹配函数。可用 `Event` 接收未单独注册的已建模应用事件，用 `UnknownEvent` 接收尚未建模的应用事件，用 `Incoming` 兜底。未知字段保留在 `model_extra`，原始明文可从 `raw` 读取。完整列表见[回调与被动回复索引](work-api.md#callback)。

### 校验地址与分发请求

请在框架层拒绝重复的同名参数，将已做过一次 URL 解码的参数按原字符串传入。应用回调地址验证需在 1 秒内将返回的字节直接写回，避免附加引号、换行或 BOM。应用消息 POST 需在 5 秒内应答。传入原始请求体字节，单个请求上限为 2 MiB。以下函数沿用前面的 `callback`。

```python
from wechat_sdk_python.work.callback import CallbackResponse


def verify(query: dict[str, str]) -> bytes:
    """验证企业微信回调地址.

    Args:
        query: GET 查询参数。

    Returns:
        验证串明文。
    """
    return callback.verify_url(
        msg_signature=query["msg_signature"],
        timestamp=query["timestamp"],
        nonce=query["nonce"],
        echostr=query["echostr"],
    )


def receive(query: dict[str, str], body: bytes) -> CallbackResponse:
    """接收一次回调.

    Args:
        query: POST 查询参数。
        body: 原始请求体。

    Returns:
        应写回的 HTTP 响应信息。
    """
    return callback.dispatch(
        body,
        msg_signature=query["msg_signature"],
        timestamp=query["timestamp"],
        nonce=query["nonce"],
    )


async def receive_async(query: dict[str, str], body: bytes) -> CallbackResponse:
    """异步接收一次回调.

    Args:
        query: POST 查询参数。
        body: 原始请求体。

    Returns:
        应写回的 HTTP 响应信息。
    """
    return await callback.adispatch(
        body,
        msg_signature=query["msg_signature"],
        timestamp=query["timestamp"],
        nonce=query["nonce"],
    )
```

将 `result.body`、`result.status_code` 和 `result.content_type` 交给框架构造响应。异步服务改用 `await callback.adispatch(...)`，可以注册 `async def` 处理函数。异步入口会在线程中执行同步处理函数和同步票据存储操作。

如果已有自己的消息解析逻辑，可单独调用 `callback.decrypt(body, msg_signature=..., timestamp=..., nonce=...)` 取得验签并核对接收方后的明文字节。它不执行分发或更新票据。应用数据回调可用 `callback.encrypt(reply_xml)` 加密已组装好的被动回复。使用低层方法时，请自行核对事件的回复权限。

### 选择接收身份

| 回调来源 | 独立组件 | 已有客户端 |
| --- | --- | --- |
| 自建应用 | `Callback.for_corp(corp_id=..., ...)` | `WorkClient.callback(...)` |
| 代开发应用数据 | `Callback.for_corp(role="customized", corp_id=..., ...)` | `WorkCustomizedClient.callback(...)` |
| 第三方授权企业数据 | `Callback.for_corp(role="third-party", corp_id=..., ...)` | 绑定了 `auth_corp_id` 的 `WorkThirdPartyClient.callback(...)` |
| 套件或模板指令 | `Callback.for_suite(suite_id=..., ...)` | `WorkThirdPartyClient.suite_callback(...)`，代开发模板传 `role="customized"` |
| 硬件型号票据 | `Callback.for_model(model_id=..., ...)` | `WorkHardwareClient.callback(...)` |

使用服务端可信配置选择回调组件。第三方数据地址在验证和投递时可能对应不同的企业 ID，此时将服务商企业 ID 传给 `verify_id`，将授权企业 ID 传给 `corp_id`。不要直接信任请求中声明的租户或接收方。

个人主体的第三方应用需显式传 `personal=True`，此时按协议校验空的 `ReceiveId`，不能同时指定 `verify_id`。仍须配置授权企业或套件 ID，SDK 会核对解密后的接收方。

### 自动更新 Ticket

将同一份存储交给回调和取证客户端。使用 `ticket_store` 时，省略原来的 `suite_ticket` 或 `model_ticket`。可以在收到首张票据前创建组件。

```python
import os

from wechat_sdk_python.work import WorkThirdPartyClient
from wechat_sdk_python.work.callback import MemoryTicketStore

tickets = MemoryTicketStore()
client = WorkThirdPartyClient(
    suite_id=os.environ["SUITE_ID"],
    suite_secret=os.environ["SUITE_SECRET"],
    ticket_store=tickets,
)
commands = client.suite_callback(
    token=os.environ["SUITE_CALLBACK_TOKEN"],
    encoding_aes_key=os.environ["SUITE_CALLBACK_AES_KEY"],
)
```

用 `commands.verify_url` 验证指令地址，用 `commands.dispatch` 或 `commands.adispatch` 处理推送。SDK 内置处理票据，无需注册处理函数。套件指令成功时返回明文 `success`。服务退出时关闭客户端。

[型号票据推送](https://developer.work.weixin.qq.com/document/path/96053)要求在 1 秒内响应。固定成功状态码和正文尚未核实。SDK 在存储确认后默认返回 HTTP 200 和空正文，可通过 `model_ack` 指定正文字节。接入前请在设备型号的测试环境核对应答。

`result.ticket_update` 为 `saved`、`duplicate` 或 `stale`，分别表示已写入、重复或早于已有记录。票据从签发时间起有效 30 分钟。收到新票据不会强制刷新已有访问令牌。需要取证且无有效票据时抛出 `TicketError`。

内存存储只在当前进程中有效。多进程服务可实现 `TicketStore` 的 `get` 和 `put`，在同一事务内调用 `record.compare(current)` 并按结果写入。参见[SQLite 共享存储和工单去重示例](../examples/work_callback.py)。示例数据库保存票据明文，请限制文件访问权限。

### 处理错误与重复推送

- 从 `wechat_sdk_python.work.exceptions` 导入 `CallbackError`，可分别捕获 `CallbackConfigError`、`CallbackSignatureError`、`CallbackDecryptError`、`CallbackIdentityError`、`CallbackFormatError` 和 `TicketError`。向请求方返回统一的失败响应，避免泄露错误细节、消息正文或凭据。
- 处理函数返回 `None` 或没有匹配函数时，SDK 按端点生成默认应答。业务异常直接向调用方传播。需要耗时处理时，可先可靠保存任务，再确认接收。
- 普通事件每次投递都会分发。建议将企业、应用和消息 ID 与业务写入放入同一事务。缺少唯一消息 ID 的事件应结合业务状态判断是否重复。

## 离线验证与设备联调

在仓库根目录运行 `uv run python examples/work_offline.py`。这个[完整示例](../examples/work_offline.py)用模拟服务端完成地址验证、应用消息收发、套件票据写入和型号异步取证。签名、加解密和协议解析都在本地执行。示例中的固定密钥和令牌仅用于演示。

**设备联调状态**　尚未连接真实型号设备，默认应答仅通过离线测试。上线前请在测试型号上逐项确认。

1. 在型号后台登记独立的测试地址和回调密钥，用可信配置中的型号 ID 创建回调组件。检查 GET 验证返回的字节与挑战串一致。
2. 接收一次真实的型号票据推送，将原始 JSON 字节和签名参数交给组件。确认存储写入后才返回应答，记录 HTTP 状态码、正文长度、耗时和平台是否重试。日志中不要记录票据、密钥或解密后的正文。
3. 用同一个存储调用 `OpenHwAPI(client).get_model_token()`，确认首次取证和后续换票可用。检查重复推送不会延长有效期、旧票不会覆盖新票。
4. 在测试环境模拟一次写入失败，确认服务返回失败并能在恢复后接收重试。若平台要求特定成功正文，在型号回调构造时传入对应的 `model_ack` 字节，再复测。
