"""Render the public WeCom API reference from tested endpoint contracts."""

import argparse
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTRACTS = ROOT / "tests/work/fixtures/contracts.jsonl"
INDEX = ROOT / "docs/work-api.md"
ROLES = {"self-built": "自建", "customized": "代开发", "third-party": "第三方"}
SECTIONS = {
    "通讯录与应用消息": (
        "user",
        "department",
        "message",
        "media",
        "webhook",
        "cgi_bin",
    ),
    "身份与授权": (
        "service",
        "corp_group",
        "ai_bot",
        "open_hw",
        "mini_program",
        "sync",
    ),
    "企业与应用管理": (
        "agent",
        "auth",
        "corp",
        "batch",
        "contact_rule",
        "export",
        "id_convert",
        "tag",
        "ticket",
        "menu",
        "app_chat",
    ),
    "客户联系与客服": ("external_contact", "kf", "chat_data", "msg_audit"),
    "办公与行业应用": (
        "oa",
        "check_in",
        "hr",
        "school",
        "health",
        "report",
        "exmail",
        "todo",
    ),
    "文档与存储": ("we_doc", "we_drive", "doc_data"),
    "会议与通话": ("meeting", "living", "dial", "pstn_cc"),
    "服务与收款": (
        "advanced_api",
        "advanced_feature",
        "card",
        "license",
        "external_pay",
        "mini_app_pay",
        "pay_tool",
    ),
    "设备与安全": ("device_data", "hardware", "security"),
}


def load(source: Path) -> list[dict]:
    """Read the independently maintained protocol expectations.

    Args:
        source: UTF-8 JSON Lines file with one record per public method.

    Returns:
        list[dict]: Validated endpoint contracts.

    Raises:
        ValueError: A route is duplicated or lacks public interface metadata.
    """
    records = []
    identifiers = set()
    routes = set()
    for line in source.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        name = row["id"]
        key = (row["host"], row["method"], row["path"])
        if name in identifiers or key in routes:
            raise ValueError(f"Duplicate route or identifier: {name}")
        identifiers.add(name)
        routes.add(key)
        module = name.partition(".")[0]
        if not (
            row["host"] == "qyapi.weixin.qq.com"
            and row["method"] in {"GET", "POST"}
            and row["path"].startswith("/cgi-bin/")
            and row["resource"].startswith(f"api.{module}.")
            and row["source_url"].startswith(
                "https://developer.work.weixin.qq.com/document/path/"
            )
            and row["title"]
            and row["response"]
        ):
            raise ValueError(f"Incomplete protocol record: {name}")
        records.append(row)
    return records


def callback_index() -> list[str]:
    """生成独立于出站 HTTP 路由的回调索引.

    Returns:
        list[str]: 接收分支、官方依据和被动回复类型的 Markdown 行。

    Raises:
        ValueError: 回调契约缺少样例或对应的回复类别。
    """

    def read_rows(name: str) -> dict[str, dict]:
        """读取以回调标识为键的清单.

        Args:
            name: 清单名称。

        Returns:
            dict[str, dict]: 每个标识对应的唯一记录。
        """
        path = CONTRACTS.with_name(f"callback_{name}.jsonl")
        result = {}
        for line in path.read_text(encoding="utf-8").splitlines():
            row = json.loads(line)
            key = row["id"]
            if key in result:
                raise ValueError(f"Duplicate callback {key}")
            result[key] = row
        return result

    def links(record: dict) -> str:
        """列出该分支的企业微信文档.

        Args:
            record: 回调或被动回复契约。

        Returns:
            str: 以官方页面编号为文本的链接。
        """
        return "、".join(
            f"[{n}](https://developer.work.weixin.qq.com/document/path/{n})"
            for n in record["sources"]
        )

    inputs = read_rows("contracts")
    outputs = read_rows("replies")
    if inputs.keys() != read_rows("samples").keys() or {
        r["reply"] for r in inputs.values()
    } != {"none", *(r["reply"] for r in outputs.values())}:
        raise ValueError("Check callback contracts, samples and replies")
    roles = {**ROLES, "hardware": "型号"}
    groups = {"message": "普通回复", "none": "—", "card": "卡片更新"}
    lines = [
        "",
        "## 接收回调",
        "",
        "### callback",
        "",
        f"以下 {len(inputs)} 个接收分支按协议标识列出，包含同一事件的不同子类型和文档中出现的不同拼写。回调不计入出站接口数。",
        "",
        "从 `wechat_sdk_python.work.callback.models` 导入接收模型，使用 `callback.on(模型类)` 注册处理函数。应用消息按 `MsgType`、事件按 `Event`、套件指令按 `InfoType` 区分，末尾的子类型对应 `ChangeType`。未识别的应用事件使用 `UnknownEvent`。",
        "",
        "企业与套件回调采用 XML，硬件仅接收 JSON 型号票据。套件指令成功时返回 `success`，应用数据无回复时返回空正文。票据由 SDK 内置处理。型号票据的固定成功状态码和正文尚待核实，默认返回 HTTP 200 和空正文，可用 `model_ack` 指定正文。",
        "",
        "| 分支 | 接收模型 | 适用身份 | 允许的被动回复 | 官方文档 |",
        "| --- | --- | --- | --- | --- |",
    ]
    for key, row in inputs.items():
        labels = "、".join(roles[r] for r in row["roles"])
        lines.append(
            f"| `{key}` | `{row['model']}` | {labels} | {groups[row['reply']]} | {links(row)} |"
        )
    lines.extend(
        [
            "",
            "#### 被动回复",
            "",
            "从 `wechat_sdk_python.work.callback.replies` 导入回复类。整卡更新使用 `UpdateTemplateCardReply(template_card=卡片对象)`，按钮更新仅限按钮交互、投票选择和多项选择型卡片。",
            "",
            "| 消息类型或卡片子类型 | 回复或卡片模型 | 类别 | 官方文档 |",
            "| --- | --- | --- | --- |",
        ]
    )
    for key, row in outputs.items():
        lines.append(
            f"| `{key}` | `{row['model']}` | {groups[row['reply']]} | {links(row)} |"
        )
    return lines


def table(rows: list[dict]) -> list[str]:
    """生成方法、请求、凭据和模型之间的对应表.

    Args:
        rows: 同一模块下的接口契约。

    Returns:
        list[str]: 接口表的 Markdown 行。
    """
    lines = [
        "",
        "| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for row in sorted(rows, key=lambda r: r["id"]):
        denied = "、".join(ROLES[r] for r in row["unsupported"]) or "—"
        label = row["title"].replace("|", "／")
        resource = row["resource"].removeprefix("api.")
        lines.append(
            f"| `{row['id']}` | `{row['method']} {row['path']}` | {row['auth']} | {denied} | "
            f"`{resource}` | `{row['response']}` | [{label}]({row['source_url']}) |"
        )
    return lines


def render(records: list[dict]) -> str:
    """生成企业微信主接口、兼容入口及回调索引.

    Args:
        records: 通过校验的主接口清单。

    Returns:
        str: 包含业务导航和逐项契约的 Markdown 文档。
    """
    groups = defaultdict(list)
    for row in records:
        groups[row["id"].partition(".")[0]].append(row)
    names = [name for modules in SECTIONS.values() for name in modules]
    if set(groups) != set(names) or len(names) != len(groups):
        raise ValueError("Check WeCom resource groups")
    lines = [
        f"""# 企业微信服务端接口

下表收录官方快照可见正文中的 {len(records)} 个企业微信主域名 HTTP 路由。SDK 方法名和已声明的关键字参数使用蛇形命名。JSON 请求体的顶层字段以关键字参数传入，SDK 将它们转为对应接口的协议字段名，文件上传通过 `media=` 传入字节、文件对象或含文件名的元组。返回对象保留上游扩展字段，可用 `model_dump(exclude_unset=True)` 读取完整回包。[身份配置与调用示例](usage.md#企业微信)

表中以 API 分组标识方法。例如，从 `wechat_sdk_python.work.api.message` 导入 `MessageAPI`，使用 `MessageAPI(client).send(...)` 调用 `message.send`。

频道分组 `ai_bot.topic` 独立使用。从 `wechat_sdk_python.work.api.ai_bot.topic` 导入 `TopicAPI` 后，可调用 `TopicAPI(bot).search(keyword_list=["关键词"])`。异步调用从 `wechat_sdk_python.work.aio_api.ai_bot.topic` 导入同名类，使用 `await TopicAPI(bot).search(...)`。

请求模型中标注为 `Required` 的 JSON 字段若缺失或为 `None`，SDK 会在发送前报告字段位置。已声明的 JSON 字段按其类型校验，嵌套字典和未声明的扩展字段保留调用方提供的协议拼写。发送应用消息须提交应用 ID、消息类型、对应消息内容以及成员、部门或标签中的至少一种接收对象。

旧调用可继续传入会议分页参数 `cursort` 和文档版本参数 `verison`。建议改用 `cursor` 和 `version`。新旧值冲突时会在发送前报错，请求中只使用正确拼写。发送[学校通知](https://developer.work.weixin.qq.com/document/path/91609)时建议提供 `agent_id`。旧代码仍可省略，服务端是否始终要求该参数尚待核实。

以下 10 处参数缺少可核实的完整子字段定义，内部仍接受按协议拼写的 JSON 对象或对象列表。

| 方法 | 保留开放结构的参数 |
| --- | --- |
| `advanced_api.create_order` | `doc_archive_api` |
| `agent.replace_group` | `group_list` |
| `ai_bot.response` | `to_ai_assistant` |
| `ai_bot.topic.search` | `public_range` |
| `external_contact.add_follow_rule`、`external_contact.edit_follow_rule` | 各自的 `external_subscriber_range` 和 `user_range` |
| `external_contact.add_pending_subsciber` | `pending_info` |
| `service.batch_auth` | `auth_app` |

“企业”指企业级 `access_token`。自建和代开发应用使用本企业应用凭据，第三方应用使用授权企业凭据。“下游企业”使用上游 Client 通过 `for_downstream` 绑定的目标应用凭据。服务商级凭据用于标注“服务商”的路由。“明确不支持”列列出 SDK 按快照拦截的应用类型。其余权限取决于应用类别、管理员授权、可见范围及对应接口的官方说明。

[回调接入指南](work-callback.md) · [接收事件和被动回复](#callback) · [历史兼容入口](#兼容入口) · [商户证书接口](#商户证书接口)

## 主 API

| 业务 | 模块 | 接口数 |
| --- | --- | ---: |"""
    ]
    for title, modules in SECTIONS.items():
        links = "、".join(f"[{name}](#{name})" for name in modules)
        count = sum(len(groups[name]) for name in modules)
        lines.append(f"| {title} | {links} | {count} |")
    for name in names:
        lines.extend(["", f"### {name}"])
        lines.extend(table(groups[name]))
    lines.extend(
        [
            "",
            "## 兼容入口",
            "",
            "以下方法保留已有调用方式。对应路由只出现在历史快照的 HTML 注释中，其公开可用性尚待确认。",
        ]
    )
    lines.extend(table(load(CONTRACTS.with_name("legacy_contracts.jsonl"))))
    lines.extend(
        [
            "",
            """## 商户证书接口

以下四个请求发往微信支付商户域名，绑定 `PayV2Client`。客户端使用商户 API 密钥和双向 TLS 证书。发红包和付款还需通过 `secret_id` 配置对应企业应用的 secret，客户端据此计算 `workwx_sign`。金额单位为分。向员工付款仅适用于已开通该能力的商户。

| SDK 方法 | 请求 | 官方文档 |
| --- | --- | --- |
| `mm_pay_mkt_transfers.send_work_wx_red_pack` | `POST /mmpaymkttransfers/sendworkwxredpack` | [发放企业红包](https://developer.work.weixin.qq.com/document/path/90275) |
| `mm_pay_mkt_transfers.query_work_wx_red_pack` | `POST /mmpaymkttransfers/queryworkwxredpack` | [查询红包记录](https://developer.work.weixin.qq.com/document/path/90276) |
| `mm_pay_mkt_transfers.promotion.pay_ww_sp_trans_to_pocket` | `POST /mmpaymkttransfers/promotion/paywwsptrans2pocket` | [向员工付款](https://developer.work.weixin.qq.com/document/path/90278) |
| `mm_pay_mkt_transfers.promotion.query_ww_sp_trans_to_pocket` | `POST /mmpaymkttransfers/promotion/querywwsptrans2pocket` | [查询付款记录](https://developer.work.weixin.qq.com/document/path/90279) |""",
        ]
    )
    lines.extend(callback_index())
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    options = parser.parse_args()
    result = render(load(CONTRACTS))
    if options.check:
        if not INDEX.exists() or INDEX.read_text(encoding="utf-8") != result:
            raise SystemExit(
                "Regenerate docs/work-api.md using tools/generate_work_api_index.py"
            )
    else:
        INDEX.write_text(result, encoding="utf-8")
