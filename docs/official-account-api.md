# 公众号接口映射

接收微信推送时，订阅号和服务号均使用 `client.callback`。通过 `verify_url` 验证 URL，用 `receive` 解析 POST，再用 `reply` 回复用户或用 `ack` 确认收悉。[公众号消息回调接入与联调](official-account-callback.md)
