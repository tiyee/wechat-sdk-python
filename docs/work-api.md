# 企业微信服务端接口

下表收录官方快照可见正文中的 828 个企业微信主域名 HTTP 路由。SDK 方法名和已声明的关键字参数使用蛇形命名。JSON 请求体的顶层字段以关键字参数传入，SDK 将它们转为对应接口的协议字段名，文件上传通过 `media=` 传入字节、文件对象或含文件名的元组。返回对象保留上游扩展字段，可用 `model_dump(exclude_unset=True)` 读取完整回包。[身份配置与调用示例](usage.md#企业微信)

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
| --- | --- | ---: |
| 通讯录与应用消息 | [user](#user)、[department](#department)、[message](#message)、[media](#media)、[webhook](#webhook)、[cgi_bin](#cgi_bin) | 41 |
| 身份与授权 | [service](#service)、[corp_group](#corp_group)、[ai_bot](#ai_bot)、[open_hw](#open_hw)、[mini_program](#mini_program)、[sync](#sync) | 109 |
| 企业与应用管理 | [agent](#agent)、[auth](#auth)、[corp](#corp)、[batch](#batch)、[contact_rule](#contact_rule)、[export](#export)、[id_convert](#id_convert)、[tag](#tag)、[ticket](#ticket)、[menu](#menu)、[app_chat](#app_chat) | 63 |
| 客户联系与客服 | [external_contact](#external_contact)、[kf](#kf)、[chat_data](#chat_data)、[msg_audit](#msg_audit) | 165 |
| 办公与行业应用 | [oa](#oa)、[check_in](#check_in)、[hr](#hr)、[school](#school)、[health](#health)、[report](#report)、[exmail](#exmail)、[todo](#todo) | 140 |
| 文档与存储 | [we_doc](#we_doc)、[we_drive](#we_drive)、[doc_data](#doc_data) | 106 |
| 会议与通话 | [meeting](#meeting)、[living](#living)、[dial](#dial)、[pstn_cc](#pstn_cc) | 118 |
| 服务与收款 | [advanced_api](#advanced_api)、[advanced_feature](#advanced_feature)、[card](#card)、[license](#license)、[external_pay](#external_pay)、[mini_app_pay](#mini_app_pay)、[pay_tool](#pay_tool) | 60 |
| 设备与安全 | [device_data](#device_data)、[hardware](#hardware)、[security](#security) | 26 |

### user

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `user.auth_succ` | `GET /cgi-bin/user/authsucc` | 企业 | — | `user.UserAPI.auth_succ` | `StatusResponse` | [登录二次验证](https://developer.work.weixin.qq.com/document/path/90203) |
| `user.batch_delete` | `POST /cgi-bin/user/batchdelete` | 企业 | — | `user.UserAPI.batch_delete` | `StatusResponse` | [批量删除成员](https://developer.work.weixin.qq.com/document/path/90199) |
| `user.check_member_auth` | `POST /cgi-bin/user/check_member_auth` | 企业 | — | `user.UserAPI.check_member_auth` | `CheckMemberAuthResponse` | [查询成员用户是否已授权](https://developer.work.weixin.qq.com/document/path/94514) |
| `user.convert_to_open_id` | `POST /cgi-bin/user/convert_to_openid` | 企业 | — | `user.UserAPI.convert_to_open_id` | `ConvertToOpenIdResponse` | [userid转openid](https://developer.work.weixin.qq.com/document/path/90202) |
| `user.convert_to_user_id` | `POST /cgi-bin/user/convert_to_userid` | 企业 | — | `user.UserAPI.convert_to_user_id` | `ConvertToUserIdResponse` | [openid转userid](https://developer.work.weixin.qq.com/document/path/90202) |
| `user.create` | `POST /cgi-bin/user/create` | 企业 | — | `user.UserAPI.create` | `CreateResponse` | [创建成员](https://developer.work.weixin.qq.com/document/path/90195) |
| `user.delete` | `GET /cgi-bin/user/delete` | 企业 | — | `user.UserAPI.delete` | `StatusResponse` | [删除成员](https://developer.work.weixin.qq.com/document/path/90198) |
| `user.get` | `GET /cgi-bin/user/get` | 企业 | — | `user.UserAPI.get` | `GetResponse` | [读取成员](https://developer.work.weixin.qq.com/document/path/90196) |
| `user.get_user_id` | `POST /cgi-bin/user/getuserid` | 企业 | — | `user.UserAPI.get_user_id` | `GetUserIdResponse` | [手机号获取userid](https://developer.work.weixin.qq.com/document/path/95402) |
| `user.get_user_id_by_email` | `POST /cgi-bin/user/get_userid_by_email` | 企业 | — | `user.UserAPI.get_user_id_by_email` | `GetUserIdByEmailResponse` | [邮箱获取userid](https://developer.work.weixin.qq.com/document/path/95895) |
| `user.get_user_info` | `GET /cgi-bin/user/getuserinfo` | 企业 | — | `user.UserAPI.get_user_info` | `GetUserInfoResponse` | [通过授权码获取企业成员身份](https://developer.work.weixin.qq.com/document/path/91193) |
| `user.list` | `GET /cgi-bin/user/list` | 企业 | — | `user.UserAPI.list` | `ListResponse` | [获取部门成员详情](https://developer.work.weixin.qq.com/document/path/90201) |
| `user.list_id` | `POST /cgi-bin/user/list_id` | 企业 | — | `user.UserAPI.list_id` | `ListIdResponse` | [获取成员ID列表](https://developer.work.weixin.qq.com/document/path/96021) |
| `user.list_member_auth` | `POST /cgi-bin/user/list_member_auth` | 企业 | — | `user.UserAPI.list_member_auth` | `ListMemberAuthResponse` | [获取成员授权列表](https://developer.work.weixin.qq.com/document/path/94513) |
| `user.list_selected_ticket_user` | `POST /cgi-bin/user/list_selected_ticket_user` | 企业 | — | `user.UserAPI.list_selected_ticket_user` | `ListSelectedTicketUserResponse` | [获取选人ticket对应的用户](https://developer.work.weixin.qq.com/document/path/94894) |
| `user.simple_list` | `GET /cgi-bin/user/simplelist` | 企业 | — | `user.UserAPI.simple_list` | `SimpleListResponse` | [获取部门成员](https://developer.work.weixin.qq.com/document/path/90200) |
| `user.tfa_succ` | `POST /cgi-bin/user/tfa_succ` | 企业 | — | `user.UserAPI.tfa_succ` | `StatusResponse` | [使用二次验证](https://developer.work.weixin.qq.com/document/path/99500) |
| `user.update` | `POST /cgi-bin/user/update` | 企业 | — | `user.UserAPI.update` | `StatusResponse` | [更新成员](https://developer.work.weixin.qq.com/document/path/90197) |

### department

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `department.create` | `POST /cgi-bin/department/create` | 企业 | — | `department.DepartmentAPI.create` | `CreateResponse` | [创建部门](https://developer.work.weixin.qq.com/document/path/90205) |
| `department.delete` | `GET /cgi-bin/department/delete` | 企业 | — | `department.DepartmentAPI.delete` | `StatusResponse` | [删除部门](https://developer.work.weixin.qq.com/document/path/90207) |
| `department.get` | `GET /cgi-bin/department/get` | 企业 | — | `department.DepartmentAPI.get` | `GetResponse` | [获取单个部门详情](https://developer.work.weixin.qq.com/document/path/95351) |
| `department.list` | `GET /cgi-bin/department/list` | 企业 | — | `department.DepartmentAPI.list` | `ListResponse` | [获取部门列表](https://developer.work.weixin.qq.com/document/path/90208) |
| `department.simple_list` | `GET /cgi-bin/department/simplelist` | 企业 | — | `department.DepartmentAPI.simple_list` | `SimpleListResponse` | [获取子部门ID列表](https://developer.work.weixin.qq.com/document/path/95350) |
| `department.update` | `POST /cgi-bin/department/update` | 企业 | — | `department.DepartmentAPI.update` | `StatusResponse` | [更新部门](https://developer.work.weixin.qq.com/document/path/90206) |

### message

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `message.recall` | `POST /cgi-bin/message/recall` | 企业 | — | `message.MessageAPI.recall` | `StatusResponse` | [撤回应用消息](https://developer.work.weixin.qq.com/document/path/94867) |
| `message.send` | `POST /cgi-bin/message/send` | 企业 | — | `message.MessageAPI.send` | `SendResponse` | [向指定成员、部门或标签发送应用消息](https://developer.work.weixin.qq.com/document/path/90236) |
| `message.update_template_card` | `POST /cgi-bin/message/update_template_card` | 企业 | — | `message.MessageAPI.update_template_card` | `UpdateTemplateCardResponse` | [更新模版卡片消息](https://developer.work.weixin.qq.com/document/path/94888) |

### media

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `media.get` | `GET /cgi-bin/media/get` | 企业 | — | `media.media.MediaAPI.get` | `Union[bytes, MediaDownload]` | [下载指定的临时素材](https://developer.work.weixin.qq.com/document/path/90254) |
| `media.get.js_sdk` | `GET /cgi-bin/media/get/jssdk` | 企业 | — | `media.get.GetAPI.js_sdk` | `bytes` | [获取高清语音素材](https://developer.work.weixin.qq.com/document/path/90255) |
| `media.get_upload_by_url_result` | `POST /cgi-bin/media/get_upload_by_url_result` | 企业 | — | `media.media.MediaAPI.get_upload_by_url_result` | `GetUploadByUrlResultResponse` | [查询异步任务结果](https://developer.work.weixin.qq.com/document/path/96219) |
| `media.upload` | `POST /cgi-bin/media/upload` | 企业 | — | `media.media.MediaAPI.upload` | `MediaUploadResponse` | [上传临时素材](https://developer.work.weixin.qq.com/document/path/90253) |
| `media.upload_attachment` | `POST /cgi-bin/media/upload_attachment` | 企业 | — | `media.media.MediaAPI.upload_attachment` | `MediaUploadResponse` | [上传附件资源](https://developer.work.weixin.qq.com/document/path/95098) |
| `media.upload_by_url` | `POST /cgi-bin/media/upload_by_url` | 企业 | — | `media.media.MediaAPI.upload_by_url` | `UploadByUrlResponse` | [生成异步上传任务](https://developer.work.weixin.qq.com/document/path/96219) |
| `media.upload_img` | `POST /cgi-bin/media/uploadimg` | 企业 | — | `media.media.MediaAPI.upload_img` | `UploadImgResponse` | [上传图片](https://developer.work.weixin.qq.com/document/path/90256) |

### webhook

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `webhook.send` | `POST /cgi-bin/webhook/send` | Webhook key | — | `webhook.WebhookAPI.send` | `StatusResponse` | [通过群机器人 Webhook 发送消息](https://developer.work.weixin.qq.com/document/path/99110) |
| `webhook.upload_media` | `POST /cgi-bin/webhook/upload_media` | Webhook key | — | `webhook.WebhookAPI.upload_media` | `MediaUploadResponse` | [为群机器人上传临时文件或语音素材](https://developer.work.weixin.qq.com/document/path/99110) |

### cgi_bin

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `cgi_bin.get_api_domain_ip` | `GET /cgi-bin/get_api_domain_ip` | 企业 | — | `cgi_bin.CgiBinAPI.get_api_domain_ip` | `GetApiDomainIpResponse` | [获取企业微信接口IP段](https://developer.work.weixin.qq.com/document/path/92520) |
| `cgi_bin.get_callback_ip` | `GET /cgi-bin/getcallbackip` | 企业 | — | `cgi_bin.CgiBinAPI.get_callback_ip` | `GetCallbackIpResponse` | [获取企业微信回调服务器的 IP 段](https://developer.work.weixin.qq.com/document/path/92521) |
| `cgi_bin.get_js_api_ticket` | `GET /cgi-bin/get_jsapi_ticket` | 企业 | — | `cgi_bin.CgiBinAPI.get_js_api_ticket` | `GetJsApiTicketResponse` | [获取企业的 JS-SDK 签名票据](https://developer.work.weixin.qq.com/document/path/90506) |
| `cgi_bin.get_launch_code` | `POST /cgi-bin/get_launch_code` | 企业 | — | `cgi_bin.CgiBinAPI.get_launch_code` | `GetLaunchCodeResponse` | [打开个人聊天窗口schema](https://developer.work.weixin.qq.com/document/path/94345) |
| `cgi_bin.get_token` | `GET /cgi-bin/gettoken` | 企业 secret | — | `cgi_bin.CgiBinAPI.get_token` | `AccessTokenResponse` | [获取当前企业应用的接口调用凭据](https://developer.work.weixin.qq.com/document/path/91039) |

### service

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `service.add_device` | `POST /cgi-bin/service/add_device` | 服务商 | — | `service.service.ServiceAPI.add_device` | `AddDeviceResponse` | [添加设备实例](https://developer.work.weixin.qq.com/document/path/90626) |
| `service.auth.get_user_detail_3rd` | `POST /cgi-bin/service/auth/getuserdetail3rd` | 套件 | — | `service.auth.AuthAPI.get_user_detail_3rd` | `GetUserDetail3rdResponse` | [获取访问用户敏感信息](https://developer.work.weixin.qq.com/document/path/91122) |
| `service.auth.get_user_info_3rd` | `GET /cgi-bin/service/auth/getuserinfo3rd` | 套件 | — | `service.auth.AuthAPI.get_user_info_3rd` | `GetUserInfo3rdResponse` | [获取访问用户身份](https://developer.work.weixin.qq.com/document/path/91121) |
| `service.batch.get_result` | `GET /cgi-bin/service/batch/getresult` | 服务商 | — | `service.batch.BatchAPI.get_result` | `GetResultResponse` | [获取异步任务结果](https://developer.work.weixin.qq.com/document/path/91882) |
| `service.batch.user_id_to_open_user_id` | `POST /cgi-bin/service/batch/userid_to_openuserid` | 服务商 | — | `service.batch.BatchAPI.user_id_to_open_user_id` | `UserIdToOpenUserIdResponse` | [批量将成员 userid 转为服务商的 open_userid](https://developer.work.weixin.qq.com/document/path/97062) |
| `service.batch_auth` | `POST /cgi-bin/service/batch_auth` | 企业 | — | `service.service.ServiceAPI.batch_auth` | `BatchAuthResponse` | [安装第三方应用](https://developer.work.weixin.qq.com/document/path/92823) |
| `service.contact.batch_search` | `POST /cgi-bin/service/contact/batchsearch` | 服务商 | — | `service.contact.ContactAPI.batch_search` | `BatchSearchResponse` | [通讯录批量搜索](https://developer.work.weixin.qq.com/document/path/91844) |
| `service.contact.id_translate` | `POST /cgi-bin/service/contact/id_translate` | 服务商 | — | `service.contact.ContactAPI.id_translate` | `IdTranslateResponse` | [异步通讯录id转译](https://developer.work.weixin.qq.com/document/path/91846) |
| `service.contact.search` | `POST /cgi-bin/service/contact/search` | 服务商 | — | `service.contact.ContactAPI.search` | `SearchResponse` | [通讯录单个搜索](https://developer.work.weixin.qq.com/document/path/91844) |
| `service.contact.sort` | `POST /cgi-bin/service/contact/sort` | 服务商 | — | `service.contact.ContactAPI.sort` | `SortResponse` | [通讯录userid排序](https://developer.work.weixin.qq.com/document/path/92093) |
| `service.corp_id_to_open_corp_id` | `POST /cgi-bin/service/corpid_to_opencorpid` | 服务商 | — | `service.service.ServiceAPI.corp_id_to_open_corp_id` | `StatusResponse` | [corpid转换](https://developer.work.weixin.qq.com/document/path/96516) |
| `service.customer_acquisition.get_bill_list` | `POST /cgi-bin/service/customer_acquisition/get_bill_list` | 套件 | — | `service.customer_acquisition.CustomerAcquisitionAPI.get_bill_list` | `GetBillListResponse` | [获取代支付流水](https://developer.work.weixin.qq.com/document/path/99602) |
| `service.del_contact_auth` | `GET /cgi-bin/service/del_contact_auth` | 企业 | — | `service.service.ServiceAPI.del_contact_auth` | `StatusResponse` | [取消授权通讯录应用](https://developer.work.weixin.qq.com/document/path/92824) |
| `service.del_device` | `POST /cgi-bin/service/del_device` | 服务商 | — | `service.service.ServiceAPI.del_device` | `StatusResponse` | [删除设备实例](https://developer.work.weixin.qq.com/document/path/92770) |
| `service.external_contact.finish_external_user_id_migration` | `POST /cgi-bin/service/externalcontact/finish_external_userid_migration` | 服务商 | — | `service.external_contact.ExternalContactAPI.finish_external_user_id_migration` | `StatusResponse` | [设置迁移完成](https://developer.work.weixin.qq.com/document/path/96516) |
| `service.fetch_device_log` | `POST /cgi-bin/service/fetch_device_log` | 服务商 | — | `service.service.ServiceAPI.fetch_device_log` | `StatusResponse` | [上传设备日志](https://developer.work.weixin.qq.com/document/path/91475) |
| `service.finish_open_id_migration` | `POST /cgi-bin/service/finish_openid_migration` | 服务商 | — | `service.service.ServiceAPI.finish_open_id_migration` | `StatusResponse` | [代开发应用设置迁移完成](https://developer.work.weixin.qq.com/document/path/96518) |
| `service.get_account_balance` | `GET /cgi-bin/service/get_account_balance` | 服务商 | — | `service.service.ServiceAPI.get_account_balance` | `GetAccountBalanceResponse` | [充值账户余额查询](https://developer.work.weixin.qq.com/document/path/100137) |
| `service.get_admin_list` | `POST /cgi-bin/service/get_admin_list` | 套件 | — | `service.service.ServiceAPI.get_admin_list` | `GetAdminListResponse` | [获取应用的管理员列表](https://developer.work.weixin.qq.com/document/path/90791) |
| `service.get_app_qr_code` | `POST /cgi-bin/service/get_app_qrcode` | 套件 | — | `service.service.ServiceAPI.get_app_qr_code` | `Union[bytes, StatusResponse]` | [获取应用二维码](https://developer.work.weixin.qq.com/document/path/95430) |
| `service.get_auth_info` | `POST /cgi-bin/service/get_auth_info` | 套件 | — | `service.service.ServiceAPI.get_auth_info` | `GetAuthInfoResponse` | [查询授权企业的应用授权信息](https://developer.work.weixin.qq.com/document/path/90604) |
| `service.get_corp_token` | `POST /cgi-bin/service/get_corp_token` | 套件 | — | `service.service.ServiceAPI.get_corp_token` | `AccessTokenResponse` | [获取第三方应用在授权企业的调用凭据](https://developer.work.weixin.qq.com/document/path/90605) |
| `service.get_customized_auth_url` | `POST /cgi-bin/service/get_customized_auth_url` | 服务商 | — | `service.service.ServiceAPI.get_customized_auth_url` | `GetCustomizedAuthUrlResponse` | [获取带参授权链接](https://developer.work.weixin.qq.com/document/path/98744) |
| `service.get_device_auth_info` | `POST /cgi-bin/service/get_device_auth_info` | 服务商 | — | `service.service.ServiceAPI.get_device_auth_info` | `GetDeviceAuthInfoResponse` | [查询设备绑定信息](https://developer.work.weixin.qq.com/document/path/90753) |
| `service.get_login_info` | `POST /cgi-bin/service/get_login_info` | 服务商 | — | `service.service.ServiceAPI.get_login_info` | `GetLoginInfoResponse` | [获取登录服务商网站的用户信息](https://developer.work.weixin.qq.com/document/path/91125) |
| `service.get_order` | `POST /cgi-bin/service/get_order` | 套件 | — | `service.service.ServiceAPI.get_order` | `GetOrderResponse` | [获取订单详情](https://developer.work.weixin.qq.com/document/path/91909) |
| `service.get_order_list` | `POST /cgi-bin/service/get_order_list` | 套件 | — | `service.service.ServiceAPI.get_order_list` | `GetOrderListResponse` | [获取订单列表](https://developer.work.weixin.qq.com/document/path/91910) |
| `service.get_permanent_code` | `POST /cgi-bin/service/get_permanent_code` | 套件 | — | `service.service.ServiceAPI.get_permanent_code` | `GetPermanentCodeResponse` | [获取企业永久授权码](https://developer.work.weixin.qq.com/document/path/90603) |
| `service.get_pre_auth_code` | `GET /cgi-bin/service/get_pre_auth_code` | 套件 | — | `service.service.ServiceAPI.get_pre_auth_code` | `GetPreAuthCodeResponse` | [获取预授权码](https://developer.work.weixin.qq.com/document/path/90601) |
| `service.get_provider_token` | `POST /cgi-bin/service/get_provider_token` | 服务商 secret | — | `service.service.ServiceAPI.get_provider_token` | `ProviderTokenResponse` | [获取服务商的接口调用凭据](https://developer.work.weixin.qq.com/document/path/91200) |
| `service.get_register_code` | `POST /cgi-bin/service/get_register_code` | 服务商 | — | `service.service.ServiceAPI.get_register_code` | `GetRegisterCodeResponse` | [获取注册码](https://developer.work.weixin.qq.com/document/path/90581) |
| `service.get_register_info` | `POST /cgi-bin/service/get_register_info` | 服务商 | — | `service.service.ServiceAPI.get_register_info` | `GetRegisterInfoResponse` | [查询注册状态](https://developer.work.weixin.qq.com/document/path/90582) |
| `service.get_suite_token` | `POST /cgi-bin/service/get_suite_token` | 套件 ticket | — | `service.service.ServiceAPI.get_suite_token` | `SuiteTokenResponse` | [获取第三方应用或代开发模板的调用凭据](https://developer.work.weixin.qq.com/document/path/90600) |
| `service.get_user_info_3rd` | `GET /cgi-bin/service/getuserinfo3rd` | 套件 | — | `service.service.ServiceAPI.get_user_info_3rd` | `GetUserInfo3rdResponse` | [获取访问用户身份](https://developer.work.weixin.qq.com/document/path/91711) |
| `service.list_device` | `POST /cgi-bin/service/list_device` | 服务商 | — | `service.service.ServiceAPI.list_device` | `ListDeviceResponse` | [获取设备列表](https://developer.work.weixin.qq.com/document/path/91346) |
| `service.media.upload` | `POST /cgi-bin/service/media/upload` | 服务商 | — | `service.media.MediaAPI.upload` | `MediaUploadResponse` | [服务商上传临时素材](https://developer.work.weixin.qq.com/document/path/99310) |
| `service.mini_program.js_code_to_session` | `GET /cgi-bin/service/miniprogram/jscode2session` | 套件 | — | `service.mini_program.MiniProgramAPI.js_code_to_session` | `JsCodeToSessionResponse` | [用小程序临时登录码换取用户身份和会话密钥](https://developer.work.weixin.qq.com/document/path/92423) |
| `service.prolong_try` | `POST /cgi-bin/service/prolong_try` | 套件 | — | `service.service.ServiceAPI.prolong_try` | `ProlongTryResponse` | [延长试用期](https://developer.work.weixin.qq.com/document/path/91913) |
| `service.reset_secret_no` | `POST /cgi-bin/service/reset_secret_no` | 服务商 | — | `service.service.ServiceAPI.reset_secret_no` | `StatusResponse` | [重置设备SecretNo](https://developer.work.weixin.qq.com/document/path/90631) |
| `service.school.get_user_info_3rd` | `GET /cgi-bin/service/school/getuserinfo3rd` | 套件 | — | `service.school.SchoolAPI.get_user_info_3rd` | `GetUserInfo3rdResponse` | [获取家校访问用户身份](https://developer.work.weixin.qq.com/document/path/95790) |
| `service.set_printer_support_state` | `POST /cgi-bin/service/set_printer_support_state` | 服务商 | — | `service.service.ServiceAPI.set_printer_support_state` | `StatusResponse` | [设置打印机支持状态](https://developer.work.weixin.qq.com/document/path/92782) |
| `service.set_school_config` | `POST /cgi-bin/service/set_school_config` | 企业 | — | `service.service.ServiceAPI.set_school_config` | `StatusResponse` | [设置企业相关配置](https://developer.work.weixin.qq.com/document/path/92821) |
| `service.set_session_info` | `POST /cgi-bin/service/set_session_info` | 套件 | — | `service.service.ServiceAPI.set_session_info` | `StatusResponse` | [设置授权配置](https://developer.work.weixin.qq.com/document/path/90602) |
| `service.v2.get_auth_info` | `POST /cgi-bin/service/v2/get_auth_info` | 套件 | — | `service.v2.V2API.get_auth_info` | `GetAuthInfoResponse` | [查询授权企业的应用授权信息](https://developer.work.weixin.qq.com/document/path/100779) |
| `service.v2.get_permanent_code` | `POST /cgi-bin/service/v2/get_permanent_code` | 套件 | — | `service.v2.V2API.get_permanent_code` | `GetPermanentCodeResponse` | [用临时授权码换取企业永久授权码及授权信息](https://developer.work.weixin.qq.com/document/path/100776) |

### corp_group

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `corp_group.batch.external_user_id_to_pending_id` | `POST /cgi-bin/corpgroup/batch/external_userid_to_pending_id` | 企业 | — | `corp_group.batch.BatchAPI.external_user_id_to_pending_id` | `ExternalUserIdToPendingIdResponse` | [external_userid查询pending_id](https://developer.work.weixin.qq.com/document/path/97357) |
| `corp_group.corp.get_chain_corp_info` | `POST /cgi-bin/corpgroup/corp/get_chain_corpinfo` | 企业 | — | `corp_group.corp.CorpAPI.get_chain_corp_info` | `GetChainCorpInfoResponse` | [获取企业上下游通讯录下的企业信息](https://developer.work.weixin.qq.com/document/path/95820) |
| `corp_group.corp.get_chain_corp_info_list` | `POST /cgi-bin/corpgroup/corp/get_chain_corpinfo_list` | 企业 | — | `corp_group.corp.CorpAPI.get_chain_corp_info_list` | `GetChainCorpInfoListResponse` | [获取企业上下游通讯录分组下的企业详情列表](https://developer.work.weixin.qq.com/document/path/95820) |
| `corp_group.corp.get_chain_group` | `POST /cgi-bin/corpgroup/corp/get_chain_group` | 企业 | — | `corp_group.corp.CorpAPI.get_chain_group` | `GetChainGroupResponse` | [获取上下游通讯录分组](https://developer.work.weixin.qq.com/document/path/95820) |
| `corp_group.corp.get_chain_list` | `GET /cgi-bin/corpgroup/corp/get_chain_list` | 企业 | — | `corp_group.corp.CorpAPI.get_chain_list` | `GetChainListResponse` | [获取上下游列表](https://developer.work.weixin.qq.com/document/path/95820) |
| `corp_group.corp.get_chain_user_custom_id` | `POST /cgi-bin/corpgroup/corp/get_chain_user_custom_id` | 企业 | — | `corp_group.corp.CorpAPI.get_chain_user_custom_id` | `GetChainUserCustomIdResponse` | [查询成员自定义id](https://developer.work.weixin.qq.com/document/path/97441) |
| `corp_group.corp.get_token` | `POST /cgi-bin/corpgroup/corp/gettoken` | 企业 | 第三方 | `corp_group.corp.CorpAPI.get_token` | `AccessTokenResponse` | [获取下级/下游企业的access_token](https://developer.work.weixin.qq.com/document/path/93359) |
| `corp_group.corp.list_app_share_info` | `POST /cgi-bin/corpgroup/corp/list_app_share_info` | 企业 | — | `corp_group.corp.CorpAPI.list_app_share_info` | `ListAppShareInfoResponse` | [获取应用共享信息](https://developer.work.weixin.qq.com/document/path/93403) |
| `corp_group.corp.remove_corp` | `POST /cgi-bin/corpgroup/corp/remove_corp` | 企业 | — | `corp_group.corp.CorpAPI.remove_corp` | `StatusResponse` | [移除企业](https://developer.work.weixin.qq.com/document/path/95822) |
| `corp_group.get_corp_shared_chain_list` | `POST /cgi-bin/corpgroup/get_corp_shared_chain_list` | 企业 | — | `corp_group.corp_group.CorpGroupAPI.get_corp_shared_chain_list` | `GetCorpSharedChainListResponse` | [获取下级企业加入的上下游](https://developer.work.weixin.qq.com/document/path/97442) |
| `corp_group.get_result` | `GET /cgi-bin/corpgroup/getresult` | 企业 | — | `corp_group.corp_group.CorpGroupAPI.get_result` | `GetResultResponse` | [获取异步任务结果](https://developer.work.weixin.qq.com/document/path/95823) |
| `corp_group.import_chain_contact` | `POST /cgi-bin/corpgroup/import_chain_contact` | 企业 | — | `corp_group.corp_group.CorpGroupAPI.import_chain_contact` | `ImportChainContactResponse` | [批量导入上下游联系人](https://developer.work.weixin.qq.com/document/path/95821) |
| `corp_group.rule.add_rule` | `POST /cgi-bin/corpgroup/rule/add_rule` | 企业 | — | `corp_group.rule.RuleAPI.add_rule` | `AddRuleResponse` | [新增对接规则](https://developer.work.weixin.qq.com/document/path/95634) |
| `corp_group.rule.delete_rule` | `POST /cgi-bin/corpgroup/rule/delete_rule` | 企业 | — | `corp_group.rule.RuleAPI.delete_rule` | `StatusResponse` | [删除对接规则](https://developer.work.weixin.qq.com/document/path/95632) |
| `corp_group.rule.get_rule_info` | `POST /cgi-bin/corpgroup/rule/get_rule_info` | 企业 | — | `corp_group.rule.RuleAPI.get_rule_info` | `GetRuleInfoResponse` | [获取对接规则详情](https://developer.work.weixin.qq.com/document/path/95633) |
| `corp_group.rule.list_ids` | `POST /cgi-bin/corpgroup/rule/list_ids` | 企业 | — | `corp_group.rule.RuleAPI.list_ids` | `ListIdsResponse` | [获取对接规则id列表](https://developer.work.weixin.qq.com/document/path/95631) |
| `corp_group.rule.modify_rule` | `POST /cgi-bin/corpgroup/rule/modify_rule` | 企业 | — | `corp_group.rule.RuleAPI.modify_rule` | `StatusResponse` | [更新对接规则](https://developer.work.weixin.qq.com/document/path/95635) |
| `corp_group.union_id_to_external_user_id` | `POST /cgi-bin/corpgroup/unionid_to_external_userid` | 企业 | — | `corp_group.corp_group.CorpGroupAPI.union_id_to_external_user_id` | `UnionIdToExternalUserIdResponse` | [将 unionid 转换为上下游已添加客户的 external_userid](https://developer.work.weixin.qq.com/document/path/95818) |
| `corp_group.union_id_to_pending_id` | `POST /cgi-bin/corpgroup/unionid_to_pending_id` | 企业 | — | `corp_group.corp_group.CorpGroupAPI.union_id_to_pending_id` | `UnionIdToPendingIdResponse` | [unionid查询pending_id](https://developer.work.weixin.qq.com/document/path/97357) |

### ai_bot

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `ai_bot.get_compat_sync` | `GET /cgi-bin/aibot/get_compat_sync` | 机器人 | — | `ai_bot.ai_bot.AiBotAPI.get_compat_sync` | `GetCompatSyncResponse` | [查询群聊同步开关](https://developer.work.weixin.qq.com/document/path/101948) |
| `ai_bot.get_token` | `POST /cgi-bin/aibot/get_token` | 机器人签名 | — | `ai_bot.ai_bot.AiBotAPI.get_token` | `BotTokenResponse` | [获取调用凭证](https://developer.work.weixin.qq.com/document/path/101910) |
| `ai_bot.response` | `POST /cgi-bin/aibot/response` | response_code | — | `ai_bot.ai_bot.AiBotAPI.response` | `StatusResponse` | [使用响应码主动回复机器人消息](https://developer.work.weixin.qq.com/document/path/101138) |
| `ai_bot.set_compat_sync` | `POST /cgi-bin/aibot/set_compat_sync` | 机器人 | — | `ai_bot.ai_bot.AiBotAPI.set_compat_sync` | `StatusResponse` | [修改群聊同步开关](https://developer.work.weixin.qq.com/document/path/101948) |
| `ai_bot.topic.edit` | `POST /cgi-bin/aibot/topic/edit` | 机器人 | — | `ai_bot.topic.TopicAPI.edit` | `StatusResponse` | [编辑帖子/评论](https://developer.work.weixin.qq.com/document/path/101924) |
| `ai_bot.topic.get_chat_record` | `POST /cgi-bin/aibot/topic/get_chat_record` | 机器人 | — | `ai_bot.topic.TopicAPI.get_chat_record` | `GetChatRecordResponse` | [获取聊天记录内容](https://developer.work.weixin.qq.com/document/path/101959) |
| `ai_bot.topic.get_post_list` | `POST /cgi-bin/aibot/topic/get_post_list` | 机器人 | — | `ai_bot.topic.TopicAPI.get_post_list` | `GetPostListResponse` | [获取指定的帖子列表和内容](https://developer.work.weixin.qq.com/document/path/101913) |
| `ai_bot.topic.get_reply_list` | `POST /cgi-bin/aibot/topic/get_reply_list` | 机器人 | — | `ai_bot.topic.TopicAPI.get_reply_list` | `GetReplyListResponse` | [获取指定的评论列表和内容](https://developer.work.weixin.qq.com/document/path/101913) |
| `ai_bot.topic.get_search_result` | `POST /cgi-bin/aibot/topic/get_search_result` | 机器人 | — | `ai_bot.topic.TopicAPI.get_search_result` | `GetSearchResultResponse` | [获取搜索结果详情](https://developer.work.weixin.qq.com/document/path/101923) |
| `ai_bot.topic.get_topic_list` | `POST /cgi-bin/aibot/topic/get_topic_list` | 机器人 | — | `ai_bot.topic.TopicAPI.get_topic_list` | `GetTopicListResponse` | [获取频道列表](https://developer.work.weixin.qq.com/document/path/101925) |
| `ai_bot.topic.get_topic_member_list` | `POST /cgi-bin/aibot/topic/get_topic_member_list` | 机器人 | — | `ai_bot.topic.TopicAPI.get_topic_member_list` | `GetTopicMemberListResponse` | [获取频道成员列表](https://developer.work.weixin.qq.com/document/path/101925) |
| `ai_bot.topic.post_emoji` | `POST /cgi-bin/aibot/topic/post_emoji` | 机器人 | — | `ai_bot.topic.TopicAPI.post_emoji` | `StatusResponse` | [贴表情/取消贴表情](https://developer.work.weixin.qq.com/document/path/101915) |
| `ai_bot.topic.recall` | `POST /cgi-bin/aibot/topic/recall` | 机器人 | — | `ai_bot.topic.TopicAPI.recall` | `StatusResponse` | [撤回帖子/评论](https://developer.work.weixin.qq.com/document/path/101924) |
| `ai_bot.topic.search` | `POST /cgi-bin/aibot/topic/search` | 机器人 | — | `ai_bot.topic.TopicAPI.search` | `SearchResponse` | [搜索频道列表](https://developer.work.weixin.qq.com/document/path/101923) |
| `ai_bot.topic.send_post` | `POST /cgi-bin/aibot/topic/send_post` | 机器人 | — | `ai_bot.topic.TopicAPI.send_post` | `SendPostResponse` | [发送帖子](https://developer.work.weixin.qq.com/document/path/101924) |
| `ai_bot.topic.send_reply` | `POST /cgi-bin/aibot/topic/send_reply` | 机器人 | — | `ai_bot.topic.TopicAPI.send_reply` | `SendReplyResponse` | [发送评论](https://developer.work.weixin.qq.com/document/path/101915) |
| `ai_bot.upload_media_chunk` | `POST /cgi-bin/aibot/upload_media_chunk` | 机器人 | — | `ai_bot.ai_bot.AiBotAPI.upload_media_chunk` | `StatusResponse` | [上传分片](https://developer.work.weixin.qq.com/document/path/101917) |
| `ai_bot.upload_media_finish` | `POST /cgi-bin/aibot/upload_media_finish` | 机器人 | — | `ai_bot.ai_bot.AiBotAPI.upload_media_finish` | `UploadMediaFinishResponse` | [完成上传](https://developer.work.weixin.qq.com/document/path/101917) |
| `ai_bot.upload_media_init` | `POST /cgi-bin/aibot/upload_media_init` | 机器人 | — | `ai_bot.ai_bot.AiBotAPI.upload_media_init` | `UploadMediaInitResponse` | [上传初始化](https://developer.work.weixin.qq.com/document/path/101917) |

### open_hw

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `open_hw.device.gen_id_dynamic_qr_code` | `POST /cgi-bin/openhw/device/gen_id_dynamic_qrcode` | 型号 | — | `open_hw.device.DeviceAPI.gen_id_dynamic_qr_code` | `GenIdDynamicQrCodeResponse` | [获取设备身份识别二维码](https://developer.work.weixin.qq.com/document/path/98024) |
| `open_hw.device.gen_login_qr_code` | `POST /cgi-bin/openhw/device/gen_login_qrcode` | 设备 | — | `open_hw.device.DeviceAPI.gen_login_qr_code` | `GenLoginQrCodeResponse` | [获取设备管理二维码](https://developer.work.weixin.qq.com/document/path/98023) |
| `open_hw.device.get_device_detail` | `POST /cgi-bin/openhw/device/get_device_detail` | 型号 | — | `open_hw.device.DeviceAPI.get_device_detail` | `GetDeviceDetailResponse` | [获取设备详情](https://developer.work.weixin.qq.com/document/path/95982) |
| `open_hw.device.get_printer_job_download_url` | `POST /cgi-bin/openhw/device/get_printer_job_download_url` | 设备 | — | `open_hw.device.DeviceAPI.get_printer_job_download_url` | `GetPrinterJobDownloadUrlResponse` | [获取打印文件](https://developer.work.weixin.qq.com/document/path/96408) |
| `open_hw.device.get_printer_job_list` | `POST /cgi-bin/openhw/device/get_printer_job_list` | 设备 | — | `open_hw.device.DeviceAPI.get_printer_job_list` | `GetPrinterJobListResponse` | [获取打印任务列表](https://developer.work.weixin.qq.com/document/path/96407) |
| `open_hw.device.get_user_info_by_ids` | `POST /cgi-bin/openhw/device/get_userinfo_by_ids` | 设备 | — | `open_hw.device.DeviceAPI.get_user_info_by_ids` | `GetUserInfoByIdsResponse` | [获取设备中指定成员的信息](https://developer.work.weixin.qq.com/document/path/96037) |
| `open_hw.device.get_user_info_by_page` | `POST /cgi-bin/openhw/device/get_userinfo_by_page` | 设备 | — | `open_hw.device.DeviceAPI.get_user_info_by_page` | `GetUserInfoByPageResponse` | [全量获取设备成员列表](https://developer.work.weixin.qq.com/document/path/95984) |
| `open_hw.device.push_scan_file` | `POST /cgi-bin/openhw/device/push_scan_file` | 设备 | — | `open_hw.device.DeviceAPI.push_scan_file` | `StatusResponse` | [上传扫描文件](https://developer.work.weixin.qq.com/document/path/96410) |
| `open_hw.device.report_access_data` | `POST /cgi-bin/openhw/device/report_access_data` | 设备 | — | `open_hw.device.DeviceAPI.report_access_data` | `ReportAccessDataResponse` | [上报门禁通行记录](https://developer.work.weixin.qq.com/document/path/95997) |
| `open_hw.device.report_bio_info_result` | `POST /cgi-bin/openhw/device/report_bio_info_result` | 设备 | — | `open_hw.device.DeviceAPI.report_bio_info_result` | `StatusResponse` | [上报成员识别信息变化结果](https://developer.work.weixin.qq.com/document/path/96000) |
| `open_hw.device.report_check_in_data` | `POST /cgi-bin/openhw/device/report_checkin_data` | 设备 | — | `open_hw.device.DeviceAPI.report_check_in_data` | `ReportCheckInDataResponse` | [上报考勤打卡记录](https://developer.work.weixin.qq.com/document/path/95985) |
| `open_hw.device.report_device_status` | `POST /cgi-bin/openhw/device/report_device_status` | 设备 | — | `open_hw.device.DeviceAPI.report_device_status` | `StatusResponse` | [更新设备状态](https://developer.work.weixin.qq.com/document/path/95983) |
| `open_hw.device.report_firmware_upgrade_result` | `POST /cgi-bin/openhw/device/report_firmware_upgrade_result` | 设备 | — | `open_hw.device.DeviceAPI.report_firmware_upgrade_result` | `StatusResponse` | [上报设备固件升级结果](https://developer.work.weixin.qq.com/document/path/95999) |
| `open_hw.device.report_printer_job_status` | `POST /cgi-bin/openhw/device/report_printer_job_status` | 设备 | — | `open_hw.device.DeviceAPI.report_printer_job_status` | `StatusResponse` | [上报打印任务状态](https://developer.work.weixin.qq.com/document/path/96409) |
| `open_hw.device.report_printer_status` | `POST /cgi-bin/openhw/device/report_printer_status` | 设备 | — | `open_hw.device.DeviceAPI.report_printer_status` | `StatusResponse` | [上报打印机状态变更](https://developer.work.weixin.qq.com/document/path/96411) |
| `open_hw.device.report_remote_open_result` | `POST /cgi-bin/openhw/device/report_remote_open_result` | 设备 | — | `open_hw.device.DeviceAPI.report_remote_open_result` | `StatusResponse` | [上报远程开门结果](https://developer.work.weixin.qq.com/document/path/96048) |
| `open_hw.device.report_temperature_data` | `POST /cgi-bin/openhw/device/report_temperature_data` | 设备 | — | `open_hw.device.DeviceAPI.report_temperature_data` | `ReportTemperatureDataResponse` | [上报体温检测记录](https://developer.work.weixin.qq.com/document/path/95986) |
| `open_hw.device.set_printer_job_trans_result` | `POST /cgi-bin/openhw/device/set_printer_job_trans_result` | 设备 | — | `open_hw.device.DeviceAPI.set_printer_job_trans_result` | `StatusResponse` | [返回转码后的打印文件](https://developer.work.weixin.qq.com/document/path/96412) |
| `open_hw.get_device_secret` | `POST /cgi-bin/openhw/get_device_secret` | 型号 | — | `open_hw.open_hw.OpenHwAPI.get_device_secret` | `GetDeviceSecretResponse` | [获取设备授权密钥](https://developer.work.weixin.qq.com/document/path/95993) |
| `open_hw.get_device_token` | `POST /cgi-bin/openhw/get_device_token` | 型号 | — | `open_hw.open_hw.OpenHwAPI.get_device_token` | `DeviceTokenResponse` | [获取设备调用凭证](https://developer.work.weixin.qq.com/document/path/96022) |
| `open_hw.get_model_token` | `POST /cgi-bin/openhw/get_model_token` | 型号 ticket | — | `open_hw.open_hw.OpenHwAPI.get_model_token` | `ModelTokenResponse` | [获取设备型号调用凭证](https://developer.work.weixin.qq.com/document/path/95992) |
| `open_hw.model.register_sn` | `POST /cgi-bin/openhw/model/register_sn` | 型号 | — | `open_hw.model.ModelAPI.register_sn` | `RegisterSnResponse` | [录入设备](https://developer.work.weixin.qq.com/document/path/95980) |
| `open_hw.model.unregister_sn` | `POST /cgi-bin/openhw/model/unregister_sn` | 型号 | — | `open_hw.model.ModelAPI.unregister_sn` | `StatusResponse` | [删除设备](https://developer.work.weixin.qq.com/document/path/95981) |

### mini_program

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `mini_program.js_code_to_session` | `GET /cgi-bin/miniprogram/jscode2session` | 企业 | — | `mini_program.MiniProgramAPI.js_code_to_session` | `JsCodeToSessionResponse` | [用小程序临时登录码换取用户身份和会话密钥](https://developer.work.weixin.qq.com/document/path/91507) |
| `mini_program.transfer_session` | `POST /cgi-bin/miniprogram/transfer_session` | 下游企业 | — | `mini_program.MiniProgramAPI.transfer_session` | `TransferSessionResponse` | [获取下级/下游企业小程序session](https://developer.work.weixin.qq.com/document/path/93355) |

### sync

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `sync.contact_sync_success` | `GET /cgi-bin/sync/contact_sync_success` | 注册同步 | — | `sync.SyncAPI.contact_sync_success` | `StatusResponse` | [设置通讯录同步完成](https://developer.work.weixin.qq.com/document/path/90584) |

### agent

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `agent.batch_set_workbench_data` | `POST /cgi-bin/agent/batch_set_workbench_data` | 企业 | — | `agent.AgentAPI.batch_set_workbench_data` | `StatusResponse` | [批量设置应用在用户工作台展示的数据](https://developer.work.weixin.qq.com/document/path/92535) |
| `agent.claim_customized_app` | `POST /cgi-bin/agent/claim_customized_app` | 企业 | — | `agent.AgentAPI.claim_customized_app` | `StatusResponse` | [自建应用迁移成代开发应用](https://developer.work.weixin.qq.com/document/path/99617) |
| `agent.delete` | `POST /cgi-bin/agent/delete` | 企业 | — | `agent.AgentAPI.delete` | `StatusResponse` | [删除应用](https://developer.work.weixin.qq.com/document/path/92827) |
| `agent.get` | `GET /cgi-bin/agent/get` | 企业 | — | `agent.AgentAPI.get` | `GetResponse` | [获取指定的应用详情](https://developer.work.weixin.qq.com/document/path/90227) |
| `agent.get_admin_list` | `POST /cgi-bin/agent/get_admin_list` | 企业 | — | `agent.AgentAPI.get_admin_list` | `GetAdminListResponse` | [获取应用管理员列表](https://developer.work.weixin.qq.com/document/path/100073) |
| `agent.get_permissions` | `POST /cgi-bin/agent/get_permissions` | 企业 | — | `agent.AgentAPI.get_permissions` | `GetPermissionsResponse` | [获取应用权限详情](https://developer.work.weixin.qq.com/document/path/99052) |
| `agent.get_workbench_data` | `POST /cgi-bin/agent/get_workbench_data` | 企业 | — | `agent.AgentAPI.get_workbench_data` | `GetWorkbenchDataResponse` | [获取应用在用户工作台展示的数据](https://developer.work.weixin.qq.com/document/path/92535) |
| `agent.get_workbench_template` | `POST /cgi-bin/agent/get_workbench_template` | 企业 | — | `agent.AgentAPI.get_workbench_template` | `GetWorkbenchTemplateResponse` | [获取应用在工作台展示的模版](https://developer.work.weixin.qq.com/document/path/92535) |
| `agent.list` | `GET /cgi-bin/agent/list` | 企业 | — | `agent.AgentAPI.list` | `ListResponse` | [获取access_token对应的应用列表](https://developer.work.weixin.qq.com/document/path/90227) |
| `agent.list_group` | `GET /cgi-bin/agent/list_group` | 企业 | — | `agent.AgentAPI.list_group` | `ListGroupResponse` | [获取企业应用分组列表](https://developer.work.weixin.qq.com/document/path/92820) |
| `agent.migrate_to_customized_app` | `POST /cgi-bin/agent/migrate_to_customized_app` | 企业 | — | `agent.AgentAPI.migrate_to_customized_app` | `StatusResponse` | [自建应用迁移成代开发自建应用](https://developer.work.weixin.qq.com/document/path/96072) |
| `agent.replace_group` | `POST /cgi-bin/agent/replace_group` | 企业 | — | `agent.AgentAPI.replace_group` | `StatusResponse` | [批量设置分组](https://developer.work.weixin.qq.com/document/path/92820) |
| `agent.set` | `POST /cgi-bin/agent/set` | 企业 | 代开发、第三方 | `agent.AgentAPI.set` | `StatusResponse` | [设置应用](https://developer.work.weixin.qq.com/document/path/90228) |
| `agent.set_scope` | `POST /cgi-bin/agent/set_scope` | 注册同步 | — | `agent.AgentAPI.set_scope` | `SetScopeResponse` | [设置授权应用可见范围](https://developer.work.weixin.qq.com/document/path/90583) |
| `agent.set_workbench_data` | `POST /cgi-bin/agent/set_workbench_data` | 企业 | — | `agent.AgentAPI.set_workbench_data` | `StatusResponse` | [设置应用在用户工作台展示的数据](https://developer.work.weixin.qq.com/document/path/92535) |
| `agent.set_workbench_template` | `POST /cgi-bin/agent/set_workbench_template` | 企业 | — | `agent.AgentAPI.set_workbench_template` | `StatusResponse` | [设置应用在工作台展示的模版](https://developer.work.weixin.qq.com/document/path/92535) |

### auth

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `auth.get_tfa_info` | `POST /cgi-bin/auth/get_tfa_info` | 企业 | 代开发、第三方 | `auth.AuthAPI.get_tfa_info` | `GetTfaInfoResponse` | [获取用户二次验证信息](https://developer.work.weixin.qq.com/document/path/99499) |
| `auth.get_user_detail` | `POST /cgi-bin/auth/getuserdetail` | 企业 | — | `auth.AuthAPI.get_user_detail` | `GetUserDetailResponse` | [获取访问用户敏感信息](https://developer.work.weixin.qq.com/document/path/95833) |
| `auth.get_user_info` | `GET /cgi-bin/auth/getuserinfo` | 企业 | — | `auth.AuthAPI.get_user_info` | `GetUserInfoResponse` | [获取访问用户身份](https://developer.work.weixin.qq.com/document/path/91023) |

### corp

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `corp.apply_mass_call_ticket` | `GET /cgi-bin/corp/apply_mass_call_ticket` | 企业 | — | `corp.CorpAPI.apply_mass_call_ticket` | `ApplyMassCallTicketResponse` | [获取接口高频调用凭据](https://developer.work.weixin.qq.com/document/path/96168) |
| `corp.get_approval_data` | `POST /cgi-bin/corp/getapprovaldata` | 企业 | — | `corp.CorpAPI.get_approval_data` | `GetApprovalDataResponse` | [获取审批数据（旧）](https://developer.work.weixin.qq.com/document/path/91530) |
| `corp.get_join_qr_code` | `GET /cgi-bin/corp/get_join_qrcode` | 企业 | — | `corp.CorpAPI.get_join_qr_code` | `GetJoinQrCodeResponse` | [获取加入企业二维码](https://developer.work.weixin.qq.com/document/path/91714) |
| `corp.get_open_approval_data` | `POST /cgi-bin/corp/getopenapprovaldata` | 企业 | — | `corp.CorpAPI.get_open_approval_data` | `GetOpenApprovalDataResponse` | [查询应用审批单的当前状态](https://developer.work.weixin.qq.com/document/path/90269) |
| `corp.get_open_id_migration` | `POST /cgi-bin/corp/get_openid_migration` | 企业 | 自建 | `corp.CorpAPI.get_open_id_migration` | `GetOpenIdMigrationResponse` | [代开发应用查询迁移状态](https://developer.work.weixin.qq.com/document/path/96518) |

### batch

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `batch.get_result` | `GET /cgi-bin/batch/getresult` | 企业 | — | `batch.BatchAPI.get_result` | `GetResultResponse` | [获取异步任务结果](https://developer.work.weixin.qq.com/document/path/90983) |
| `batch.invite` | `POST /cgi-bin/batch/invite` | 企业 | — | `batch.BatchAPI.invite` | `InviteResponse` | [邀请成员](https://developer.work.weixin.qq.com/document/path/90975) |
| `batch.open_user_id_to_user_id` | `POST /cgi-bin/batch/openuserid_to_userid` | 企业 | 代开发、第三方 | `batch.BatchAPI.open_user_id_to_user_id` | `OpenUserIdToUserIdResponse` | [将服务商或机器人的密文成员 ID 转为企业 userid](https://developer.work.weixin.qq.com/document/path/95884) |
| `batch.replace_party` | `POST /cgi-bin/batch/replaceparty` | 企业 | — | `batch.BatchAPI.replace_party` | `ReplacePartyResponse` | [全量覆盖部门](https://developer.work.weixin.qq.com/document/path/90982) |
| `batch.replace_user` | `POST /cgi-bin/batch/replaceuser` | 企业 | — | `batch.BatchAPI.replace_user` | `ReplaceUserResponse` | [全量覆盖成员](https://developer.work.weixin.qq.com/document/path/90981) |
| `batch.sync_user` | `POST /cgi-bin/batch/syncuser` | 企业 | — | `batch.BatchAPI.sync_user` | `SyncUserResponse` | [增量更新成员](https://developer.work.weixin.qq.com/document/path/90980) |
| `batch.user_id_to_open_user_id` | `POST /cgi-bin/batch/userid_to_openuserid` | 企业 | 自建 | `batch.BatchAPI.user_id_to_open_user_id` | `UserIdToOpenUserIdResponse` | [将企业 userid 转为服务商的 open_userid](https://developer.work.weixin.qq.com/document/path/96516) |

### contact_rule

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `contact_rule.create` | `POST /cgi-bin/contactrule/create` | 企业 | — | `contact_rule.ContactRuleAPI.create` | `CreateResponse` | [创建规则](https://developer.work.weixin.qq.com/document/path/101536) |
| `contact_rule.delete` | `POST /cgi-bin/contactrule/delete` | 企业 | — | `contact_rule.ContactRuleAPI.delete` | `StatusResponse` | [删除规则](https://developer.work.weixin.qq.com/document/path/101540) |
| `contact_rule.list` | `POST /cgi-bin/contactrule/list` | 企业 | — | `contact_rule.ContactRuleAPI.list` | `ListResponse` | [读取规则列表](https://developer.work.weixin.qq.com/document/path/101537) |
| `contact_rule.update` | `POST /cgi-bin/contactrule/update` | 企业 | — | `contact_rule.ContactRuleAPI.update` | `UpdateResponse` | [修改规则](https://developer.work.weixin.qq.com/document/path/101539) |

### export

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `export.department` | `POST /cgi-bin/export/department` | 企业 | — | `export.ExportAPI.department` | `DepartmentResponse` | [导出部门](https://developer.work.weixin.qq.com/document/path/94852) |
| `export.get_result` | `GET /cgi-bin/export/get_result` | 企业 | — | `export.ExportAPI.get_result` | `GetResultResponse` | [获取导出结果](https://developer.work.weixin.qq.com/document/path/94854) |
| `export.simple_user` | `POST /cgi-bin/export/simple_user` | 企业 | — | `export.ExportAPI.simple_user` | `SimpleUserResponse` | [导出成员](https://developer.work.weixin.qq.com/document/path/94849) |
| `export.tag_user` | `POST /cgi-bin/export/taguser` | 企业 | — | `export.ExportAPI.tag_user` | `TagUserResponse` | [导出标签成员](https://developer.work.weixin.qq.com/document/path/94853) |
| `export.user` | `POST /cgi-bin/export/user` | 企业 | — | `export.ExportAPI.user` | `UserResponse` | [导出成员详情](https://developer.work.weixin.qq.com/document/path/94851) |

### id_convert

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `id_convert.apply_to_upgrade_chat_id` | `POST /cgi-bin/idconvert/apply_to_upgrade_chatid` | 企业 | 自建、第三方 | `id_convert.id_convert.IdConvertAPI.apply_to_upgrade_chat_id` | `StatusResponse` | [申请群ID的升级](https://developer.work.weixin.qq.com/document/path/99601) |
| `id_convert.batch.external_user_id_to_pending_id` | `POST /cgi-bin/idconvert/batch/external_userid_to_pending_id` | 企业 | 自建 | `id_convert.batch.BatchAPI.external_user_id_to_pending_id` | `ExternalUserIdToPendingIdResponse` | [external_userid查询pending_id](https://developer.work.weixin.qq.com/document/path/95900) |
| `id_convert.chat_id` | `POST /cgi-bin/idconvert/chatid` | 企业 | 自建、第三方 | `id_convert.id_convert.IdConvertAPI.chat_id` | `ChatIdResponse` | [批量转换升级后的客户群 ID](https://developer.work.weixin.qq.com/document/path/99601) |
| `id_convert.convert_tmp_external_user_id` | `POST /cgi-bin/idconvert/convert_tmp_external_userid` | 企业 | — | `id_convert.id_convert.IdConvertAPI.convert_tmp_external_user_id` | `ConvertTmpExternalUserIdResponse` | [tmp_external_userid的转换](https://developer.work.weixin.qq.com/document/path/98729) |
| `id_convert.external_tag_id` | `POST /cgi-bin/idconvert/external_tagid` | 企业 | 自建 | `id_convert.id_convert.IdConvertAPI.external_tag_id` | `ExternalTagIdResponse` | [客户标签ID的转换](https://developer.work.weixin.qq.com/document/path/96169) |
| `id_convert.open_kf_id` | `POST /cgi-bin/idconvert/open_kfid` | 企业 | 自建 | `id_convert.id_convert.IdConvertAPI.open_kf_id` | `OpenKfIdResponse` | [微信客服ID的转换](https://developer.work.weixin.qq.com/document/path/97064) |
| `id_convert.union_id_to_external_user_id` | `POST /cgi-bin/idconvert/unionid_to_external_userid` | 企业 | 自建 | `id_convert.id_convert.IdConvertAPI.union_id_to_external_user_id` | `StatusResponse` | [unionid转换为第三方external_userid](https://developer.work.weixin.qq.com/document/path/95900) |
| `id_convert.upgrade_chat_id_for_new_corp` | `GET /cgi-bin/idconvert/upgrade_chatid_for_new_corp` | 套件 | — | `id_convert.id_convert.IdConvertAPI.upgrade_chat_id_for_new_corp` | `StatusResponse` | [为代开发模板新授权的企业升级群 ID](https://developer.work.weixin.qq.com/document/path/99601) |

### tag

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `tag.add_tag_users` | `POST /cgi-bin/tag/addtagusers` | 企业 | — | `tag.TagAPI.add_tag_users` | `TagUsersResponse` | [增加标签成员](https://developer.work.weixin.qq.com/document/path/90214) |
| `tag.create` | `POST /cgi-bin/tag/create` | 企业 | — | `tag.TagAPI.create` | `CreateResponse` | [创建标签](https://developer.work.weixin.qq.com/document/path/90210) |
| `tag.del_tag_users` | `POST /cgi-bin/tag/deltagusers` | 企业 | — | `tag.TagAPI.del_tag_users` | `TagUsersResponse` | [删除标签成员](https://developer.work.weixin.qq.com/document/path/90215) |
| `tag.delete` | `GET /cgi-bin/tag/delete` | 企业 | — | `tag.TagAPI.delete` | `StatusResponse` | [删除标签](https://developer.work.weixin.qq.com/document/path/90212) |
| `tag.get` | `GET /cgi-bin/tag/get` | 企业 | — | `tag.TagAPI.get` | `GetResponse` | [获取标签成员](https://developer.work.weixin.qq.com/document/path/90213) |
| `tag.list` | `GET /cgi-bin/tag/list` | 企业 | — | `tag.TagAPI.list` | `ListResponse` | [获取标签列表](https://developer.work.weixin.qq.com/document/path/90216) |
| `tag.update` | `POST /cgi-bin/tag/update` | 企业 | — | `tag.TagAPI.update` | `StatusResponse` | [更新标签名字](https://developer.work.weixin.qq.com/document/path/90211) |

### ticket

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `ticket.get` | `GET /cgi-bin/ticket/get` | 企业 | — | `ticket.TicketAPI.get` | `GetResponse` | [按类型获取应用 JS-SDK 或微信卡券签名票据](https://developer.work.weixin.qq.com/document/path/90506) |

### menu

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `menu.create` | `POST /cgi-bin/menu/create` | 企业 | — | `menu.MenuAPI.create` | `StatusResponse` | [创建菜单](https://developer.work.weixin.qq.com/document/path/90231) |
| `menu.delete` | `GET /cgi-bin/menu/delete` | 企业 | — | `menu.MenuAPI.delete` | `StatusResponse` | [删除菜单](https://developer.work.weixin.qq.com/document/path/90233) |
| `menu.get` | `GET /cgi-bin/menu/get` | 企业 | — | `menu.MenuAPI.get` | `StatusResponse` | [获取菜单](https://developer.work.weixin.qq.com/document/path/90232) |

### app_chat

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `app_chat.create` | `POST /cgi-bin/appchat/create` | 企业 | — | `app_chat.AppChatAPI.create` | `CreateResponse` | [创建群聊会话](https://developer.work.weixin.qq.com/document/path/90245) |
| `app_chat.get` | `GET /cgi-bin/appchat/get` | 企业 | — | `app_chat.AppChatAPI.get` | `GetResponse` | [获取群聊会话](https://developer.work.weixin.qq.com/document/path/98914) |
| `app_chat.send` | `POST /cgi-bin/appchat/send` | 企业 | — | `app_chat.AppChatAPI.send` | `StatusResponse` | [应用推送消息](https://developer.work.weixin.qq.com/document/path/90248) |
| `app_chat.update` | `POST /cgi-bin/appchat/update` | 企业 | — | `app_chat.AppChatAPI.update` | `StatusResponse` | [修改群聊会话](https://developer.work.weixin.qq.com/document/path/98913) |

### external_contact

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `external_contact.add_contact_way` | `POST /cgi-bin/externalcontact/add_contact_way` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.add_contact_way` | `AddContactWayResponse` | [配置客户联系「联系我」方式](https://developer.work.weixin.qq.com/document/path/92228) |
| `external_contact.add_corp_tag` | `POST /cgi-bin/externalcontact/add_corp_tag` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.add_corp_tag` | `AddCorpTagResponse` | [添加企业客户或班级标签](https://developer.work.weixin.qq.com/document/path/92305) |
| `external_contact.add_follow_rule` | `POST /cgi-bin/externalcontact/add_follow_rule` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.add_follow_rule` | `AddFollowRuleResponse` | [添加规则配置](https://developer.work.weixin.qq.com/document/path/92289) |
| `external_contact.add_intercept_rule` | `POST /cgi-bin/externalcontact/add_intercept_rule` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.add_intercept_rule` | `AddInterceptRuleResponse` | [新建敏感词规则](https://developer.work.weixin.qq.com/document/path/95097) |
| `external_contact.add_moment_task` | `POST /cgi-bin/externalcontact/add_moment_task` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.add_moment_task` | `AddMomentTaskResponse` | [创建发表任务](https://developer.work.weixin.qq.com/document/path/95094) |
| `external_contact.add_msg_template` | `POST /cgi-bin/externalcontact/add_msg_template` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.add_msg_template` | `AddMsgTemplateResponse` | [创建企业群发](https://developer.work.weixin.qq.com/document/path/92135) |
| `external_contact.add_pending_subsciber` | `POST /cgi-bin/externalcontact/add_pending_subsciber` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.add_pending_subsciber` | `AddPendingSubsciberResponse` | [批量导入家长](https://developer.work.weixin.qq.com/document/path/92310) |
| `external_contact.add_product_album` | `POST /cgi-bin/externalcontact/add_product_album` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.add_product_album` | `AddProductAlbumResponse` | [创建商品图册](https://developer.work.weixin.qq.com/document/path/95096) |
| `external_contact.add_strategy_tag` | `POST /cgi-bin/externalcontact/add_strategy_tag` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.add_strategy_tag` | `AddStrategyTagResponse` | [为指定规则组创建企业客户标签](https://developer.work.weixin.qq.com/document/path/94882) |
| `external_contact.batch.get_by_user` | `POST /cgi-bin/externalcontact/batch/get_by_user` | 企业 | — | `external_contact.batch.BatchAPI.get_by_user` | `GetByUserResponse` | [批量获取客户详情](https://developer.work.weixin.qq.com/document/path/92994) |
| `external_contact.batch_to_external_user_id` | `POST /cgi-bin/externalcontact/batch_to_external_userid` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.batch_to_external_user_id` | `BatchToExternalUserIdResponse` | [手机号转外部联系人ID](https://developer.work.weixin.qq.com/document/path/92506) |
| `external_contact.cancel_group_msg_send` | `POST /cgi-bin/externalcontact/cancel_groupmsg_send` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.cancel_group_msg_send` | `StatusResponse` | [停止企业群发](https://developer.work.weixin.qq.com/document/path/97611) |
| `external_contact.cancel_moment_task` | `POST /cgi-bin/externalcontact/cancel_moment_task` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.cancel_moment_task` | `StatusResponse` | [停止发表企业朋友圈](https://developer.work.weixin.qq.com/document/path/97612) |
| `external_contact.check_follow_user` | `POST /cgi-bin/externalcontact/check_follow_user` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.check_follow_user` | `CheckFollowUserResponse` | [检查用户是否配置了客户联系功能使用权限](https://developer.work.weixin.qq.com/document/path/96312) |
| `external_contact.close_temp_chat` | `POST /cgi-bin/externalcontact/close_temp_chat` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.close_temp_chat` | `StatusResponse` | [结束临时会话](https://developer.work.weixin.qq.com/document/path/92228) |
| `external_contact.contact_list` | `POST /cgi-bin/externalcontact/contact_list` | 企业 | 代开发、第三方 | `external_contact.external_contact.ExternalContactAPI.contact_list` | `ContactListResponse` | [获取已服务的外部联系人](https://developer.work.weixin.qq.com/document/path/99434) |
| `external_contact.convert_to_open_id` | `POST /cgi-bin/externalcontact/convert_to_openid` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.convert_to_open_id` | `StatusResponse` | [外部联系人openid转换](https://developer.work.weixin.qq.com/document/path/92323) |
| `external_contact.customer_acquisition.create_link` | `POST /cgi-bin/externalcontact/customer_acquisition/create_link` | 企业 | — | `external_contact.customer_acquisition.CustomerAcquisitionAPI.create_link` | `CreateLinkResponse` | [创建获客链接](https://developer.work.weixin.qq.com/document/path/97297) |
| `external_contact.customer_acquisition.create_once_key` | `POST /cgi-bin/externalcontact/customer_acquisition/create_once_key` | 企业 | — | `external_contact.customer_acquisition.CustomerAcquisitionAPI.create_once_key` | `CreateOnceKeyResponse` | [生成代支付key](https://developer.work.weixin.qq.com/document/path/99603) |
| `external_contact.customer_acquisition.customer` | `POST /cgi-bin/externalcontact/customer_acquisition/customer` | 企业 | — | `external_contact.customer_acquisition.CustomerAcquisitionAPI.customer` | `CustomerResponse` | [获取由获客链接添加的客户信息](https://developer.work.weixin.qq.com/document/path/97298) |
| `external_contact.customer_acquisition.delete_link` | `POST /cgi-bin/externalcontact/customer_acquisition/delete_link` | 企业 | — | `external_contact.customer_acquisition.CustomerAcquisitionAPI.delete_link` | `StatusResponse` | [删除获客链接](https://developer.work.weixin.qq.com/document/path/97297) |
| `external_contact.customer_acquisition.get` | `POST /cgi-bin/externalcontact/customer_acquisition/get` | 企业 | — | `external_contact.customer_acquisition.CustomerAcquisitionAPI.get` | `GetResponse` | [获取获客链接详情](https://developer.work.weixin.qq.com/document/path/97297) |
| `external_contact.customer_acquisition.get_chat_info` | `POST /cgi-bin/externalcontact/customer_acquisition/get_chat_info` | 企业 | — | `external_contact.customer_acquisition.CustomerAcquisitionAPI.get_chat_info` | `GetChatInfoResponse` | [获取成员多次收消息详情](https://developer.work.weixin.qq.com/document/path/100130) |
| `external_contact.customer_acquisition.get_comp_auth_info` | `POST /cgi-bin/externalcontact/customer_acquisition/get_comp_auth_info` | 企业 | — | `external_contact.customer_acquisition.CustomerAcquisitionAPI.get_comp_auth_info` | `GetCompAuthInfoResponse` | [获取组件授权信息](https://developer.work.weixin.qq.com/document/path/99610) |
| `external_contact.customer_acquisition.list_link` | `POST /cgi-bin/externalcontact/customer_acquisition/list_link` | 企业 | — | `external_contact.customer_acquisition.CustomerAcquisitionAPI.list_link` | `ListLinkResponse` | [获取获客链接列表](https://developer.work.weixin.qq.com/document/path/97297) |
| `external_contact.customer_acquisition.statistic` | `POST /cgi-bin/externalcontact/customer_acquisition/statistic` | 企业 | — | `external_contact.customer_acquisition.CustomerAcquisitionAPI.statistic` | `StatisticResponse` | [查询链接使用详情](https://developer.work.weixin.qq.com/document/path/97375) |
| `external_contact.customer_acquisition.update_link` | `POST /cgi-bin/externalcontact/customer_acquisition/update_link` | 企业 | — | `external_contact.customer_acquisition.CustomerAcquisitionAPI.update_link` | `StatusResponse` | [编辑获客链接](https://developer.work.weixin.qq.com/document/path/97297) |
| `external_contact.customer_acquisition_app.get_permit` | `GET /cgi-bin/externalcontact/customer_acquisition_app/get_permit` | 企业 | 自建、代开发 | `external_contact.customer_acquisition_app.CustomerAcquisitionAppAPI.get_permit` | `GetPermitResponse` | [获取客户可建联成员](https://developer.work.weixin.qq.com/document/path/101146) |
| `external_contact.customer_acquisition_quota` | `GET /cgi-bin/externalcontact/customer_acquisition_quota` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.customer_acquisition_quota` | `CustomerAcquisitionQuotaResponse` | [查询剩余使用量](https://developer.work.weixin.qq.com/document/path/97375) |
| `external_contact.customer_strategy.create` | `POST /cgi-bin/externalcontact/customer_strategy/create` | 企业 | — | `external_contact.customer_strategy.CustomerStrategyAPI.create` | `CreateResponse` | [创建新的规则组](https://developer.work.weixin.qq.com/document/path/94883) |
| `external_contact.customer_strategy.del_` | `POST /cgi-bin/externalcontact/customer_strategy/del` | 企业 | — | `external_contact.customer_strategy.CustomerStrategyAPI.del_` | `StatusResponse` | [删除规则组](https://developer.work.weixin.qq.com/document/path/94883) |
| `external_contact.customer_strategy.edit` | `POST /cgi-bin/externalcontact/customer_strategy/edit` | 企业 | — | `external_contact.customer_strategy.CustomerStrategyAPI.edit` | `StatusResponse` | [编辑规则组及其管理范围](https://developer.work.weixin.qq.com/document/path/94883) |
| `external_contact.customer_strategy.get` | `POST /cgi-bin/externalcontact/customer_strategy/get` | 企业 | — | `external_contact.customer_strategy.CustomerStrategyAPI.get` | `GetResponse` | [获取规则组详情](https://developer.work.weixin.qq.com/document/path/94883) |
| `external_contact.customer_strategy.get_range` | `POST /cgi-bin/externalcontact/customer_strategy/get_range` | 企业 | — | `external_contact.customer_strategy.CustomerStrategyAPI.get_range` | `GetRangeResponse` | [获取规则组管理范围](https://developer.work.weixin.qq.com/document/path/94883) |
| `external_contact.customer_strategy.list` | `POST /cgi-bin/externalcontact/customer_strategy/list` | 企业 | — | `external_contact.customer_strategy.CustomerStrategyAPI.list` | `ListResponse` | [获取规则组列表](https://developer.work.weixin.qq.com/document/path/94883) |
| `external_contact.del_contact_way` | `POST /cgi-bin/externalcontact/del_contact_way` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.del_contact_way` | `StatusResponse` | [删除企业已配置的「联系我」方式](https://developer.work.weixin.qq.com/document/path/92228) |
| `external_contact.del_corp_tag` | `POST /cgi-bin/externalcontact/del_corp_tag` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.del_corp_tag` | `StatusResponse` | [删除企业客户或班级标签](https://developer.work.weixin.qq.com/document/path/92305) |
| `external_contact.del_follow_rule` | `POST /cgi-bin/externalcontact/del_follow_rule` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.del_follow_rule` | `StatusResponse` | [删除规则配置](https://developer.work.weixin.qq.com/document/path/92289) |
| `external_contact.del_intercept_rule` | `POST /cgi-bin/externalcontact/del_intercept_rule` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.del_intercept_rule` | `StatusResponse` | [删除敏感词规则](https://developer.work.weixin.qq.com/document/path/95097) |
| `external_contact.del_pending_subsciber` | `POST /cgi-bin/externalcontact/del_pending_subsciber` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.del_pending_subsciber` | `StatusResponse` | [批量删除家长](https://developer.work.weixin.qq.com/document/path/92310) |
| `external_contact.del_strategy_tag` | `POST /cgi-bin/externalcontact/del_strategy_tag` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.del_strategy_tag` | `StatusResponse` | [删除指定规则组下的企业客户标签](https://developer.work.weixin.qq.com/document/path/94882) |
| `external_contact.delete_product_album` | `POST /cgi-bin/externalcontact/delete_product_album` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.delete_product_album` | `StatusResponse` | [删除商品图册](https://developer.work.weixin.qq.com/document/path/95096) |
| `external_contact.edit_corp_tag` | `POST /cgi-bin/externalcontact/edit_corp_tag` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.edit_corp_tag` | `StatusResponse` | [编辑企业客户或班级标签](https://developer.work.weixin.qq.com/document/path/92305) |
| `external_contact.edit_follow_rule` | `POST /cgi-bin/externalcontact/edit_follow_rule` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.edit_follow_rule` | `StatusResponse` | [编辑规则配置](https://developer.work.weixin.qq.com/document/path/92289) |
| `external_contact.edit_strategy_tag` | `POST /cgi-bin/externalcontact/edit_strategy_tag` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.edit_strategy_tag` | `StatusResponse` | [编辑指定规则组下的企业客户标签](https://developer.work.weixin.qq.com/document/path/94882) |
| `external_contact.edit_subscriber` | `POST /cgi-bin/externalcontact/edit_subscriber` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.edit_subscriber` | `StatusResponse` | [编辑已关注「学校通知」的家长](https://developer.work.weixin.qq.com/document/path/92308) |
| `external_contact.from_service_external_user_id` | `POST /cgi-bin/externalcontact/from_service_external_userid` | 企业 | 代开发、第三方 | `external_contact.external_contact.ExternalContactAPI.from_service_external_user_id` | `FromServiceExternalUserIdResponse` | [external_userid转换](https://developer.work.weixin.qq.com/document/path/95884) |
| `external_contact.get` | `GET /cgi-bin/externalcontact/get` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get` | `GetResponse` | [获取客户详情](https://developer.work.weixin.qq.com/document/path/92114) |
| `external_contact.get_contact_way` | `POST /cgi-bin/externalcontact/get_contact_way` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_contact_way` | `GetContactWayResponse` | [获取企业已配置的「联系我」方式](https://developer.work.weixin.qq.com/document/path/92228) |
| `external_contact.get_corp_tag_list` | `POST /cgi-bin/externalcontact/get_corp_tag_list` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_corp_tag_list` | `GetCorpTagListResponse` | [获取企业客户或班级标签库](https://developer.work.weixin.qq.com/document/path/92305) |
| `external_contact.get_follow_user_list` | `GET /cgi-bin/externalcontact/get_follow_user_list` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_follow_user_list` | `GetFollowUserListResponse` | [获取配置了客户联系功能的成员列表](https://developer.work.weixin.qq.com/document/path/92571) |
| `external_contact.get_group_msg_list_v2` | `POST /cgi-bin/externalcontact/get_groupmsg_list_v2` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_group_msg_list_v2` | `GetGroupMsgListV2Response` | [获取群发记录列表](https://developer.work.weixin.qq.com/document/path/93338) |
| `external_contact.get_group_msg_send_result` | `POST /cgi-bin/externalcontact/get_groupmsg_send_result` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_group_msg_send_result` | `GetGroupMsgSendResultResponse` | [获取企业群发成员执行结果](https://developer.work.weixin.qq.com/document/path/93338) |
| `external_contact.get_group_msg_task` | `POST /cgi-bin/externalcontact/get_groupmsg_task` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_group_msg_task` | `GetGroupMsgTaskResponse` | [获取群发成员发送任务列表](https://developer.work.weixin.qq.com/document/path/93338) |
| `external_contact.get_intercept_rule` | `POST /cgi-bin/externalcontact/get_intercept_rule` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_intercept_rule` | `GetInterceptRuleResponse` | [获取敏感词规则详情](https://developer.work.weixin.qq.com/document/path/95097) |
| `external_contact.get_intercept_rule_list` | `GET /cgi-bin/externalcontact/get_intercept_rule_list` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_intercept_rule_list` | `GetInterceptRuleListResponse` | [获取敏感词规则列表](https://developer.work.weixin.qq.com/document/path/95097) |
| `external_contact.get_moment_comments` | `POST /cgi-bin/externalcontact/get_moment_comments` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_moment_comments` | `GetMomentCommentsResponse` | [获取客户朋友圈的互动数据](https://developer.work.weixin.qq.com/document/path/93333) |
| `external_contact.get_moment_customer_list` | `POST /cgi-bin/externalcontact/get_moment_customer_list` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_moment_customer_list` | `GetMomentCustomerListResponse` | [获取客户朋友圈发表时选择的可见范围](https://developer.work.weixin.qq.com/document/path/93333) |
| `external_contact.get_moment_list` | `POST /cgi-bin/externalcontact/get_moment_list` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_moment_list` | `GetMomentListResponse` | [获取企业全部的发表列表](https://developer.work.weixin.qq.com/document/path/93333) |
| `external_contact.get_moment_send_result` | `POST /cgi-bin/externalcontact/get_moment_send_result` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_moment_send_result` | `GetMomentSendResultResponse` | [获取客户朋友圈发表后的可见客户列表](https://developer.work.weixin.qq.com/document/path/93333) |
| `external_contact.get_moment_task` | `POST /cgi-bin/externalcontact/get_moment_task` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_moment_task` | `GetMomentTaskResponse` | [获取客户朋友圈企业发表的列表](https://developer.work.weixin.qq.com/document/path/93333) |
| `external_contact.get_moment_task_result` | `GET /cgi-bin/externalcontact/get_moment_task_result` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_moment_task_result` | `GetMomentTaskResultResponse` | [获取任务创建结果](https://developer.work.weixin.qq.com/document/path/95094) |
| `external_contact.get_new_external_user_id` | `POST /cgi-bin/externalcontact/get_new_external_userid` | 企业 | 自建 | `external_contact.external_contact.ExternalContactAPI.get_new_external_user_id` | `GetNewExternalUserIdResponse` | [转换external_userid](https://developer.work.weixin.qq.com/document/path/96516) |
| `external_contact.get_pending_subsciber` | `POST /cgi-bin/externalcontact/get_pending_subsciber` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_pending_subsciber` | `GetPendingSubsciberResponse` | [获取家长信息](https://developer.work.weixin.qq.com/document/path/92310) |
| `external_contact.get_product_album` | `POST /cgi-bin/externalcontact/get_product_album` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_product_album` | `GetProductAlbumResponse` | [获取商品图册](https://developer.work.weixin.qq.com/document/path/95096) |
| `external_contact.get_product_album_list` | `POST /cgi-bin/externalcontact/get_product_album_list` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_product_album_list` | `GetProductAlbumListResponse` | [获取商品图册列表](https://developer.work.weixin.qq.com/document/path/95096) |
| `external_contact.get_strategy_tag_list` | `POST /cgi-bin/externalcontact/get_strategy_tag_list` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_strategy_tag_list` | `GetStrategyTagListResponse` | [获取指定规则组下的企业客户标签](https://developer.work.weixin.qq.com/document/path/94882) |
| `external_contact.get_subscribe_mode` | `GET /cgi-bin/externalcontact/get_subscribe_mode` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_subscribe_mode` | `GetSubscribeModeResponse` | [获取关注「学校通知」的模式](https://developer.work.weixin.qq.com/document/path/92318) |
| `external_contact.get_subscribe_qr_code` | `GET /cgi-bin/externalcontact/get_subscribe_qr_code` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_subscribe_qr_code` | `GetSubscribeQrCodeResponse` | [获取「学校通知」二维码](https://developer.work.weixin.qq.com/document/path/92320) |
| `external_contact.get_unassigned_list` | `POST /cgi-bin/externalcontact/get_unassigned_list` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_unassigned_list` | `GetUnassignedListResponse` | [获取待分配的离职成员列表](https://developer.work.weixin.qq.com/document/path/92124) |
| `external_contact.get_user_behavior_data` | `POST /cgi-bin/externalcontact/get_user_behavior_data` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.get_user_behavior_data` | `GetUserBehaviorDataResponse` | [获取「联系客户统计」数据](https://developer.work.weixin.qq.com/document/path/92132) |
| `external_contact.group_chat.add_join_way` | `POST /cgi-bin/externalcontact/groupchat/add_join_way` | 企业 | — | `external_contact.group_chat.GroupChatAPI.add_join_way` | `AddJoinWayResponse` | [配置客户群进群方式](https://developer.work.weixin.qq.com/document/path/92229) |
| `external_contact.group_chat.del_join_way` | `POST /cgi-bin/externalcontact/groupchat/del_join_way` | 企业 | — | `external_contact.group_chat.GroupChatAPI.del_join_way` | `StatusResponse` | [删除客户群进群方式配置](https://developer.work.weixin.qq.com/document/path/92229) |
| `external_contact.group_chat.get` | `POST /cgi-bin/externalcontact/groupchat/get` | 企业 | — | `external_contact.group_chat.GroupChatAPI.get` | `GetResponse` | [获取客户群详情](https://developer.work.weixin.qq.com/document/path/92122) |
| `external_contact.group_chat.get_join_way` | `POST /cgi-bin/externalcontact/groupchat/get_join_way` | 企业 | — | `external_contact.group_chat.GroupChatAPI.get_join_way` | `GetJoinWayResponse` | [获取客户群进群方式配置](https://developer.work.weixin.qq.com/document/path/92229) |
| `external_contact.group_chat.get_new_external_user_id` | `POST /cgi-bin/externalcontact/groupchat/get_new_external_userid` | 企业 | 自建 | `external_contact.group_chat.GroupChatAPI.get_new_external_user_id` | `GetNewExternalUserIdResponse` | [转换客户群成员external_userid](https://developer.work.weixin.qq.com/document/path/96516) |
| `external_contact.group_chat.get_room_template_list` | `POST /cgi-bin/externalcontact/groupchat/get_room_template_list` | 企业 | — | `external_contact.group_chat.GroupChatAPI.get_room_template_list` | `GetRoomTemplateListResponse` | [获取群模板列表](https://developer.work.weixin.qq.com/document/path/92229) |
| `external_contact.group_chat.list` | `POST /cgi-bin/externalcontact/groupchat/list` | 企业 | — | `external_contact.group_chat.GroupChatAPI.list` | `ListResponse` | [获取客户群列表](https://developer.work.weixin.qq.com/document/path/92120) |
| `external_contact.group_chat.on_job_transfer` | `POST /cgi-bin/externalcontact/groupchat/onjob_transfer` | 企业 | — | `external_contact.group_chat.GroupChatAPI.on_job_transfer` | `OnJobTransferResponse` | [分配在职成员的客户群](https://developer.work.weixin.qq.com/document/path/95703) |
| `external_contact.group_chat.statistic` | `POST /cgi-bin/externalcontact/groupchat/statistic` | 企业 | — | `external_contact.group_chat.GroupChatAPI.statistic` | `StatisticResponse` | [按群主聚合的方式](https://developer.work.weixin.qq.com/document/path/92133) |
| `external_contact.group_chat.statistic_group_by_day` | `POST /cgi-bin/externalcontact/groupchat/statistic_group_by_day` | 企业 | — | `external_contact.group_chat.GroupChatAPI.statistic_group_by_day` | `StatisticGroupByDayResponse` | [按自然日聚合的方式](https://developer.work.weixin.qq.com/document/path/92133) |
| `external_contact.group_chat.transfer` | `POST /cgi-bin/externalcontact/groupchat/transfer` | 企业 | — | `external_contact.group_chat.GroupChatAPI.transfer` | `TransferResponse` | [分配离职成员的客户群](https://developer.work.weixin.qq.com/document/path/92127) |
| `external_contact.group_chat.update_join_way` | `POST /cgi-bin/externalcontact/groupchat/update_join_way` | 企业 | — | `external_contact.group_chat.GroupChatAPI.update_join_way` | `StatusResponse` | [更新客户群进群方式配置](https://developer.work.weixin.qq.com/document/path/92229) |
| `external_contact.group_welcome_template.add` | `POST /cgi-bin/externalcontact/group_welcome_template/add` | 企业 | — | `external_contact.group_welcome_template.GroupWelcomeTemplateAPI.add` | `AddResponse` | [添加入群欢迎语素材](https://developer.work.weixin.qq.com/document/path/92366) |
| `external_contact.group_welcome_template.del_` | `POST /cgi-bin/externalcontact/group_welcome_template/del` | 企业 | — | `external_contact.group_welcome_template.GroupWelcomeTemplateAPI.del_` | `StatusResponse` | [删除入群欢迎语素材](https://developer.work.weixin.qq.com/document/path/92366) |
| `external_contact.group_welcome_template.edit` | `POST /cgi-bin/externalcontact/group_welcome_template/edit` | 企业 | — | `external_contact.group_welcome_template.GroupWelcomeTemplateAPI.edit` | `StatusResponse` | [编辑入群欢迎语素材](https://developer.work.weixin.qq.com/document/path/92366) |
| `external_contact.group_welcome_template.get` | `POST /cgi-bin/externalcontact/group_welcome_template/get` | 企业 | — | `external_contact.group_welcome_template.GroupWelcomeTemplateAPI.get` | `GetResponse` | [获取入群欢迎语素材](https://developer.work.weixin.qq.com/document/path/92366) |
| `external_contact.list` | `GET /cgi-bin/externalcontact/list` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.list` | `ListResponse` | [获取客户列表](https://developer.work.weixin.qq.com/document/path/92113) |
| `external_contact.list_contact_way` | `POST /cgi-bin/externalcontact/list_contact_way` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.list_contact_way` | `ListContactWayResponse` | [获取企业已配置的「联系我」列表](https://developer.work.weixin.qq.com/document/path/92228) |
| `external_contact.list_follow_rule` | `GET /cgi-bin/externalcontact/list_follow_rule` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.list_follow_rule` | `ListFollowRuleResponse` | [获取家长可添加老师的规则配置](https://developer.work.weixin.qq.com/document/path/92289) |
| `external_contact.list_pending_subsciber` | `POST /cgi-bin/externalcontact/list_pending_subsciber` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.list_pending_subsciber` | `ListPendingSubsciberResponse` | [获取家长列表](https://developer.work.weixin.qq.com/document/path/92310) |
| `external_contact.list_subscriber` | `POST /cgi-bin/externalcontact/list_subscriber` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.list_subscriber` | `ListSubscriberResponse` | [获取已关注「学校通知」的家长列表](https://developer.work.weixin.qq.com/document/path/92288) |
| `external_contact.mark_tag` | `POST /cgi-bin/externalcontact/mark_tag` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.mark_tag` | `StatusResponse` | [编辑客户企业标签](https://developer.work.weixin.qq.com/document/path/92118) |
| `external_contact.message.send` | `POST /cgi-bin/externalcontact/message/send` | 企业 | — | `external_contact.message.MessageAPI.send` | `SendResponse` | [发送「学校通知」](https://developer.work.weixin.qq.com/document/path/91609) |
| `external_contact.moment_strategy.create` | `POST /cgi-bin/externalcontact/moment_strategy/create` | 企业 | — | `external_contact.moment_strategy.MomentStrategyAPI.create` | `CreateResponse` | [创建新的规则组](https://developer.work.weixin.qq.com/document/path/94890) |
| `external_contact.moment_strategy.del_` | `POST /cgi-bin/externalcontact/moment_strategy/del` | 企业 | — | `external_contact.moment_strategy.MomentStrategyAPI.del_` | `StatusResponse` | [删除规则组](https://developer.work.weixin.qq.com/document/path/94890) |
| `external_contact.moment_strategy.edit` | `POST /cgi-bin/externalcontact/moment_strategy/edit` | 企业 | — | `external_contact.moment_strategy.MomentStrategyAPI.edit` | `StatusResponse` | [编辑规则组及其管理范围](https://developer.work.weixin.qq.com/document/path/94890) |
| `external_contact.moment_strategy.get` | `POST /cgi-bin/externalcontact/moment_strategy/get` | 企业 | — | `external_contact.moment_strategy.MomentStrategyAPI.get` | `GetResponse` | [获取规则组详情](https://developer.work.weixin.qq.com/document/path/94890) |
| `external_contact.moment_strategy.get_range` | `POST /cgi-bin/externalcontact/moment_strategy/get_range` | 企业 | — | `external_contact.moment_strategy.MomentStrategyAPI.get_range` | `GetRangeResponse` | [获取规则组管理范围](https://developer.work.weixin.qq.com/document/path/94890) |
| `external_contact.moment_strategy.list` | `POST /cgi-bin/externalcontact/moment_strategy/list` | 企业 | — | `external_contact.moment_strategy.MomentStrategyAPI.list` | `ListResponse` | [获取规则组列表](https://developer.work.weixin.qq.com/document/path/94890) |
| `external_contact.open_gid_to_chat_id` | `POST /cgi-bin/externalcontact/opengid_to_chatid` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.open_gid_to_chat_id` | `StatusResponse` | [客户群opengid转换](https://developer.work.weixin.qq.com/document/path/94822) |
| `external_contact.remark` | `POST /cgi-bin/externalcontact/remark` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.remark` | `StatusResponse` | [修改客户备注信息](https://developer.work.weixin.qq.com/document/path/92115) |
| `external_contact.remind_group_msg_send` | `POST /cgi-bin/externalcontact/remind_groupmsg_send` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.remind_group_msg_send` | `StatusResponse` | [提醒成员群发](https://developer.work.weixin.qq.com/document/path/97610) |
| `external_contact.remove_subscriber` | `POST /cgi-bin/externalcontact/remove_subscriber` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.remove_subscriber` | `StatusResponse` | [移除已关注「学校通知」的家长](https://developer.work.weixin.qq.com/document/path/92309) |
| `external_contact.resigned.transfer_customer` | `POST /cgi-bin/externalcontact/resigned/transfer_customer` | 企业 | — | `external_contact.resigned.ResignedAPI.transfer_customer` | `TransferCustomerResponse` | [分配离职成员的客户](https://developer.work.weixin.qq.com/document/path/94081) |
| `external_contact.resigned.transfer_result` | `POST /cgi-bin/externalcontact/resigned/transfer_result` | 企业 | — | `external_contact.resigned.ResignedAPI.transfer_result` | `TransferResultResponse` | [查询客户接替状态](https://developer.work.weixin.qq.com/document/path/94082) |
| `external_contact.send_welcome_msg` | `POST /cgi-bin/externalcontact/send_welcome_msg` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.send_welcome_msg` | `StatusResponse` | [发送新客户欢迎语](https://developer.work.weixin.qq.com/document/path/92137) |
| `external_contact.set_subscribe_mode` | `POST /cgi-bin/externalcontact/set_subscribe_mode` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.set_subscribe_mode` | `StatusResponse` | [设置关注「学校通知」的模式](https://developer.work.weixin.qq.com/document/path/92318) |
| `external_contact.to_service_external_user_id` | `POST /cgi-bin/externalcontact/to_service_external_userid` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.to_service_external_user_id` | `StatusResponse` | [代开发应用external_userid转换](https://developer.work.weixin.qq.com/document/path/95195) |
| `external_contact.transfer` | `POST /cgi-bin/externalcontact/transfer` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.transfer` | `StatusResponse` | [离职成员的外部联系人再分配](https://developer.work.weixin.qq.com/document/path/92304) |
| `external_contact.transfer_customer` | `POST /cgi-bin/externalcontact/transfer_customer` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.transfer_customer` | `TransferCustomerResponse` | [分配在职成员的客户](https://developer.work.weixin.qq.com/document/path/92125) |
| `external_contact.transfer_result` | `POST /cgi-bin/externalcontact/transfer_result` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.transfer_result` | `TransferResultResponse` | [查询客户接替状态](https://developer.work.weixin.qq.com/document/path/94088) |
| `external_contact.update_contact_way` | `POST /cgi-bin/externalcontact/update_contact_way` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.update_contact_way` | `StatusResponse` | [更新企业已配置的「联系我」方式](https://developer.work.weixin.qq.com/document/path/92228) |
| `external_contact.update_intercept_rule` | `POST /cgi-bin/externalcontact/update_intercept_rule` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.update_intercept_rule` | `StatusResponse` | [修改敏感词规则](https://developer.work.weixin.qq.com/document/path/95097) |
| `external_contact.update_pending_subsciber` | `POST /cgi-bin/externalcontact/update_pending_subsciber` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.update_pending_subsciber` | `StatusResponse` | [修改家长信息](https://developer.work.weixin.qq.com/document/path/92310) |
| `external_contact.update_product_album` | `POST /cgi-bin/externalcontact/update_product_album` | 企业 | — | `external_contact.external_contact.ExternalContactAPI.update_product_album` | `StatusResponse` | [编辑商品图册](https://developer.work.weixin.qq.com/document/path/95096) |

### kf

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `kf.account.add` | `POST /cgi-bin/kf/account/add` | 企业 | — | `kf.account.AccountAPI.add` | `AddResponse` | [添加客服账号](https://developer.work.weixin.qq.com/document/path/94662) |
| `kf.account.del_` | `POST /cgi-bin/kf/account/del` | 企业 | — | `kf.account.AccountAPI.del_` | `StatusResponse` | [删除客服账号](https://developer.work.weixin.qq.com/document/path/94663) |
| `kf.account.list` | `POST /cgi-bin/kf/account/list` | 企业 | — | `kf.account.AccountAPI.list` | `ListResponse` | [获取客服账号列表](https://developer.work.weixin.qq.com/document/path/94661) |
| `kf.account.update` | `POST /cgi-bin/kf/account/update` | 企业 | — | `kf.account.AccountAPI.update` | `StatusResponse` | [修改客服账号](https://developer.work.weixin.qq.com/document/path/94664) |
| `kf.add_contact_way` | `POST /cgi-bin/kf/add_contact_way` | 企业 | — | `kf.kf.KfAPI.add_contact_way` | `AddContactWayResponse` | [获取客服账号链接](https://developer.work.weixin.qq.com/document/path/94751) |
| `kf.customer.batch_get` | `POST /cgi-bin/kf/customer/batchget` | 企业 | — | `kf.customer.CustomerAPI.batch_get` | `BatchGetResponse` | [获取客户基础信息](https://developer.work.weixin.qq.com/document/path/95159) |
| `kf.customer.cancel_upgrade_service` | `POST /cgi-bin/kf/customer/cancel_upgrade_service` | 企业 | — | `kf.customer.CustomerAPI.cancel_upgrade_service` | `StatusResponse` | [为客户取消推荐](https://developer.work.weixin.qq.com/document/path/94674) |
| `kf.customer.get_upgrade_service_config` | `GET /cgi-bin/kf/customer/get_upgrade_service_config` | 企业 | — | `kf.customer.CustomerAPI.get_upgrade_service_config` | `GetUpgradeServiceConfigResponse` | [获取配置的专员与客户群](https://developer.work.weixin.qq.com/document/path/94674) |
| `kf.customer.upgrade_service` | `POST /cgi-bin/kf/customer/upgrade_service` | 企业 | — | `kf.customer.CustomerAPI.upgrade_service` | `StatusResponse` | [为客户升级为专员或客户群服务](https://developer.work.weixin.qq.com/document/path/94674) |
| `kf.get_corp_statistic` | `POST /cgi-bin/kf/get_corp_statistic` | 企业 | — | `kf.kf.KfAPI.get_corp_statistic` | `GetCorpStatisticResponse` | [获取「客户数据统计」企业汇总数据](https://developer.work.weixin.qq.com/document/path/95489) |
| `kf.get_servicer_statistic` | `POST /cgi-bin/kf/get_servicer_statistic` | 企业 | — | `kf.kf.KfAPI.get_servicer_statistic` | `GetServicerStatisticResponse` | [获取「客户数据统计」接待人员明细数据](https://developer.work.weixin.qq.com/document/path/95490) |
| `kf.get_statistic` | `POST /cgi-bin/kf/get_statistic` | 企业 | — | `kf.kf.KfAPI.get_statistic` | `GetStatisticResponse` | [获取客服数据统计](https://developer.work.weixin.qq.com/document/path/99367) |
| `kf.knowledge.add_group` | `POST /cgi-bin/kf/knowledge/add_group` | 企业 | — | `kf.knowledge.KnowledgeAPI.add_group` | `StatusResponse` | [添加分组](https://developer.work.weixin.qq.com/document/path/95971) |
| `kf.knowledge.add_intent` | `POST /cgi-bin/kf/knowledge/add_intent` | 企业 | — | `kf.knowledge.KnowledgeAPI.add_intent` | `AddIntentResponse` | [添加问答](https://developer.work.weixin.qq.com/document/path/95972) |
| `kf.knowledge.del_group` | `POST /cgi-bin/kf/knowledge/del_group` | 企业 | — | `kf.knowledge.KnowledgeAPI.del_group` | `StatusResponse` | [删除分组](https://developer.work.weixin.qq.com/document/path/95971) |
| `kf.knowledge.del_intent` | `POST /cgi-bin/kf/knowledge/del_intent` | 企业 | — | `kf.knowledge.KnowledgeAPI.del_intent` | `StatusResponse` | [删除问答](https://developer.work.weixin.qq.com/document/path/95972) |
| `kf.knowledge.list_group` | `POST /cgi-bin/kf/knowledge/list_group` | 企业 | — | `kf.knowledge.KnowledgeAPI.list_group` | `ListGroupResponse` | [获取分组列表](https://developer.work.weixin.qq.com/document/path/95971) |
| `kf.knowledge.list_intent` | `POST /cgi-bin/kf/knowledge/list_intent` | 企业 | — | `kf.knowledge.KnowledgeAPI.list_intent` | `ListIntentResponse` | [获取问答列表](https://developer.work.weixin.qq.com/document/path/95972) |
| `kf.knowledge.mod_group` | `POST /cgi-bin/kf/knowledge/mod_group` | 企业 | — | `kf.knowledge.KnowledgeAPI.mod_group` | `StatusResponse` | [修改分组](https://developer.work.weixin.qq.com/document/path/95971) |
| `kf.knowledge.mod_intent` | `POST /cgi-bin/kf/knowledge/mod_intent` | 企业 | — | `kf.knowledge.KnowledgeAPI.mod_intent` | `StatusResponse` | [修改问答](https://developer.work.weixin.qq.com/document/path/95972) |
| `kf.recall_msg` | `POST /cgi-bin/kf/recall_msg` | 企业 | — | `kf.kf.KfAPI.recall_msg` | `StatusResponse` | [撤回消息](https://developer.work.weixin.qq.com/document/path/96020) |
| `kf.send_msg` | `POST /cgi-bin/kf/send_msg` | 企业 | — | `kf.kf.KfAPI.send_msg` | `SendMsgResponse` | [发送消息](https://developer.work.weixin.qq.com/document/path/94744) |
| `kf.send_msg_on_event` | `POST /cgi-bin/kf/send_msg_on_event` | 企业 | — | `kf.kf.KfAPI.send_msg_on_event` | `SendMsgOnEventResponse` | [发送欢迎语等事件响应消息](https://developer.work.weixin.qq.com/document/path/95122) |
| `kf.service_state.get` | `POST /cgi-bin/kf/service_state/get` | 企业 | — | `kf.service_state.ServiceStateAPI.get` | `GetResponse` | [获取会话状态](https://developer.work.weixin.qq.com/document/path/94669) |
| `kf.service_state.trans` | `POST /cgi-bin/kf/service_state/trans` | 企业 | — | `kf.service_state.ServiceStateAPI.trans` | `TransResponse` | [变更会话状态](https://developer.work.weixin.qq.com/document/path/94669) |
| `kf.servicer.add` | `POST /cgi-bin/kf/servicer/add` | 企业 | — | `kf.servicer.ServicerAPI.add` | `AddResponse` | [添加接待人员](https://developer.work.weixin.qq.com/document/path/94646) |
| `kf.servicer.del_` | `POST /cgi-bin/kf/servicer/del` | 企业 | — | `kf.servicer.ServicerAPI.del_` | `DelResponse` | [删除接待人员](https://developer.work.weixin.qq.com/document/path/94647) |
| `kf.servicer.list` | `GET /cgi-bin/kf/servicer/list` | 企业 | — | `kf.servicer.ServicerAPI.list` | `ListResponse` | [获取接待人员列表](https://developer.work.weixin.qq.com/document/path/94645) |
| `kf.sync_msg` | `POST /cgi-bin/kf/sync_msg` | 企业 | — | `kf.kf.KfAPI.sync_msg` | `SyncMsgResponse` | [接收消息和事件](https://developer.work.weixin.qq.com/document/path/94745) |

### chat_data

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `chat_data.async_program_result` | `POST /cgi-bin/chatdata/async_program_result` | 企业 | — | `chat_data.ChatDataAPI.async_program_result` | `AsyncProgramResultResponse` | [获取专区程序任务结果](https://developer.work.weixin.qq.com/document/path/99966) |
| `chat_data.async_program_task` | `POST /cgi-bin/chatdata/async_program_task` | 企业 | — | `chat_data.ChatDataAPI.async_program_task` | `AsyncProgramTaskResponse` | [创建专区程序调用任务](https://developer.work.weixin.qq.com/document/path/99966) |
| `chat_data.check_debug_mode` | `POST /cgi-bin/chatdata/check_debug_mode` | 企业 | — | `chat_data.ChatDataAPI.check_debug_mode` | `CheckDebugModeResponse` | [获取专区调试模式状态](https://developer.work.weixin.qq.com/document/path/100113) |
| `chat_data.close_debug_mode` | `POST /cgi-bin/chatdata/close_debug_mode` | 企业 | — | `chat_data.ChatDataAPI.close_debug_mode` | `StatusResponse` | [关闭专区调试模式](https://developer.work.weixin.qq.com/document/path/100088) |
| `chat_data.get_auth_user_list` | `POST /cgi-bin/chatdata/get_auth_user_list` | 企业 | — | `chat_data.ChatDataAPI.get_auth_user_list` | `GetAuthUserListResponse` | [获取会话存档授权成员列表](https://developer.work.weixin.qq.com/document/path/99962) |
| `chat_data.get_corp_auth_info` | `POST /cgi-bin/chatdata/get_corp_auth_info` | 企业 | 自建 | `chat_data.ChatDataAPI.get_corp_auth_info` | `GetCorpAuthInfoResponse` | [获取数据与智能专区授权信息](https://developer.work.weixin.qq.com/document/path/100244) |
| `chat_data.get_hide_sensitive_info_config` | `POST /cgi-bin/chatdata/get_hide_sensitiveinfo_config` | 企业 | — | `chat_data.ChatDataAPI.get_hide_sensitive_info_config` | `GetHideSensitiveInfoConfigResponse` | [获取成员会话组件敏感信息隐藏配置](https://developer.work.weixin.qq.com/document/path/100139) |
| `chat_data.get_log_level` | `POST /cgi-bin/chatdata/get_log_level` | 企业 | — | `chat_data.ChatDataAPI.get_log_level` | `GetLogLevelResponse` | [获取当前日志打印级别](https://developer.work.weixin.qq.com/document/path/100108) |
| `chat_data.open_debug_mode` | `POST /cgi-bin/chatdata/open_debug_mode` | 企业 | — | `chat_data.ChatDataAPI.open_debug_mode` | `StatusResponse` | [开启专区调试模式](https://developer.work.weixin.qq.com/document/path/100087) |
| `chat_data.set_hide_sensitive_info_config` | `POST /cgi-bin/chatdata/set_hide_sensitiveinfo_config` | 企业 | — | `chat_data.ChatDataAPI.set_hide_sensitive_info_config` | `StatusResponse` | [设置成员会话组件敏感信息隐藏配置](https://developer.work.weixin.qq.com/document/path/100139) |
| `chat_data.set_log_level` | `POST /cgi-bin/chatdata/set_log_level` | 企业 | — | `chat_data.ChatDataAPI.set_log_level` | `StatusResponse` | [设置日志打印级别](https://developer.work.weixin.qq.com/document/path/100108) |
| `chat_data.set_public_key` | `POST /cgi-bin/chatdata/set_public_key` | 企业 | — | `chat_data.ChatDataAPI.set_public_key` | `StatusResponse` | [设置公钥](https://developer.work.weixin.qq.com/document/path/99961) |
| `chat_data.set_receive_callback` | `POST /cgi-bin/chatdata/set_receive_callback` | 企业 | — | `chat_data.ChatDataAPI.set_receive_callback` | `StatusResponse` | [设置专区接收回调事件](https://developer.work.weixin.qq.com/document/path/99963) |
| `chat_data.sync_call_program` | `POST /cgi-bin/chatdata/sync_call_program` | 企业 | — | `chat_data.ChatDataAPI.sync_call_program` | `SyncCallProgramResponse` | [应用同步调用专区程序](https://developer.work.weixin.qq.com/document/path/99965) |
| `chat_data.upload_media` | `POST /cgi-bin/chatdata/upload_media` | 企业 | — | `chat_data.ChatDataAPI.upload_media` | `MediaUploadResponse` | [上传临时文件到专区](https://developer.work.weixin.qq.com/document/path/100174) |

### msg_audit

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `msg_audit.check_room_agree` | `POST /cgi-bin/msgaudit/check_room_agree` | 企业 | — | `msg_audit.msg_audit.MsgAuditAPI.check_room_agree` | `CheckRoomAgreeResponse` | [查询群聊中外部成员的会话存档同意情况](https://developer.work.weixin.qq.com/document/path/91782) |
| `msg_audit.check_single_agree` | `POST /cgi-bin/msgaudit/check_single_agree` | 企业 | — | `msg_audit.msg_audit.MsgAuditAPI.check_single_agree` | `CheckSingleAgreeResponse` | [查询单聊中外部成员的会话存档同意情况](https://developer.work.weixin.qq.com/document/path/91782) |
| `msg_audit.get_permit_user_list` | `POST /cgi-bin/msgaudit/get_permit_user_list` | 企业 | — | `msg_audit.msg_audit.MsgAuditAPI.get_permit_user_list` | `GetPermitUserListResponse` | [获取会话内容存档开启成员列表](https://developer.work.weixin.qq.com/document/path/91614) |
| `msg_audit.get_robot_info` | `GET /cgi-bin/msgaudit/get_robot_info` | 企业 | — | `msg_audit.msg_audit.MsgAuditAPI.get_robot_info` | `GetRobotInfoResponse` | [获取会话内容](https://developer.work.weixin.qq.com/document/path/91774) |
| `msg_audit.group_chat.get` | `POST /cgi-bin/msgaudit/groupchat/get` | 企业 | — | `msg_audit.group_chat.GroupChatAPI.get` | `GetResponse` | [获取会话内容存档内部群信息](https://developer.work.weixin.qq.com/document/path/92951) |

### oa

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `oa.apply_event` | `POST /cgi-bin/oa/applyevent` | 企业 | — | `oa.oa.OaAPI.apply_event` | `ApplyEventResponse` | [提交审批申请](https://developer.work.weixin.qq.com/document/path/91853) |
| `oa.approval.copy_template` | `POST /cgi-bin/oa/approval/copytemplate` | 企业 | 自建、代开发 | `oa.approval.ApprovalAPI.copy_template` | `CopyTemplateResponse` | [复制/更新模板到企业](https://developer.work.weixin.qq.com/document/path/92630) |
| `oa.approval.create_template` | `POST /cgi-bin/oa/approval/create_template` | 企业 | 第三方 | `oa.approval.ApprovalAPI.create_template` | `CreateTemplateResponse` | [创建审批模板](https://developer.work.weixin.qq.com/document/path/97437) |
| `oa.approval.update_template` | `POST /cgi-bin/oa/approval/update_template` | 企业 | 第三方 | `oa.approval.ApprovalAPI.update_template` | `StatusResponse` | [更新审批模板](https://developer.work.weixin.qq.com/document/path/97438) |
| `oa.calendar.add` | `POST /cgi-bin/oa/calendar/add` | 企业 | — | `oa.calendar.CalendarAPI.add` | `AddResponse` | [创建日历](https://developer.work.weixin.qq.com/document/path/92618) |
| `oa.calendar.del_` | `POST /cgi-bin/oa/calendar/del` | 企业 | — | `oa.calendar.CalendarAPI.del_` | `StatusResponse` | [删除日历](https://developer.work.weixin.qq.com/document/path/92620) |
| `oa.calendar.get` | `POST /cgi-bin/oa/calendar/get` | 企业 | — | `oa.calendar.CalendarAPI.get` | `GetResponse` | [获取日历](https://developer.work.weixin.qq.com/document/path/92621) |
| `oa.calendar.update` | `POST /cgi-bin/oa/calendar/update` | 企业 | — | `oa.calendar.CalendarAPI.update` | `StatusResponse` | [更新日历](https://developer.work.weixin.qq.com/document/path/92619) |
| `oa.get_approval_detail` | `POST /cgi-bin/oa/getapprovaldetail` | 企业 | — | `oa.oa.OaAPI.get_approval_detail` | `GetApprovalDetailResponse` | [获取审批申请详情](https://developer.work.weixin.qq.com/document/path/91983) |
| `oa.get_approval_info` | `POST /cgi-bin/oa/getapprovalinfo` | 企业 | — | `oa.oa.OaAPI.get_approval_info` | `GetApprovalInfoResponse` | [批量获取审批单号](https://developer.work.weixin.qq.com/document/path/91816) |
| `oa.get_template_detail` | `POST /cgi-bin/oa/gettemplatedetail` | 企业 | — | `oa.oa.OaAPI.get_template_detail` | `GetTemplateDetailResponse` | [获取审批模板详情](https://developer.work.weixin.qq.com/document/path/91982) |
| `oa.journal.download_we_drive_file` | `POST /cgi-bin/oa/journal/download_wedrive_file` | 企业 | 代开发、第三方 | `oa.journal.JournalAPI.download_we_drive_file` | `DownloadWeDriveFileResponse` | [下载微盘文件](https://developer.work.weixin.qq.com/document/path/98021) |
| `oa.journal.get_record_detail` | `POST /cgi-bin/oa/journal/get_record_detail` | 企业 | 代开发、第三方 | `oa.journal.JournalAPI.get_record_detail` | `GetRecordDetailResponse` | [获取汇报记录详情](https://developer.work.weixin.qq.com/document/path/93394) |
| `oa.journal.get_record_list` | `POST /cgi-bin/oa/journal/get_record_list` | 企业 | 代开发、第三方 | `oa.journal.JournalAPI.get_record_list` | `GetRecordListResponse` | [批量获取汇报记录单号](https://developer.work.weixin.qq.com/document/path/93393) |
| `oa.journal.get_stat_list` | `POST /cgi-bin/oa/journal/get_stat_list` | 企业 | 代开发、第三方 | `oa.journal.JournalAPI.get_stat_list` | `GetStatListResponse` | [获取汇报统计数据](https://developer.work.weixin.qq.com/document/path/93395) |
| `oa.meeting_room.add` | `POST /cgi-bin/oa/meetingroom/add` | 企业 | — | `oa.meeting_room.meeting_room.MeetingRoomAPI.add` | `AddResponse` | [添加会议室](https://developer.work.weixin.qq.com/document/path/93619) |
| `oa.meeting_room.book` | `POST /cgi-bin/oa/meetingroom/book` | 企业 | — | `oa.meeting_room.meeting_room.MeetingRoomAPI.book` | `BookResponse` | [预定会议室](https://developer.work.weixin.qq.com/document/path/93620) |
| `oa.meeting_room.book_by_meeting` | `POST /cgi-bin/oa/meetingroom/book_by_meeting` | 企业 | — | `oa.meeting_room.meeting_room.MeetingRoomAPI.book_by_meeting` | `BookByMeetingResponse` | [通过会议预定会议室](https://developer.work.weixin.qq.com/document/path/93620) |
| `oa.meeting_room.book_by_schedule` | `POST /cgi-bin/oa/meetingroom/book_by_schedule` | 企业 | — | `oa.meeting_room.meeting_room.MeetingRoomAPI.book_by_schedule` | `BookByScheduleResponse` | [通过日程预定会议室](https://developer.work.weixin.qq.com/document/path/93620) |
| `oa.meeting_room.book_info.get` | `POST /cgi-bin/oa/meetingroom/bookinfo/get` | 企业 | — | `oa.meeting_room.book_info.BookInfoAPI.get` | `GetResponse` | [根据会议室预定ID查询预定详情](https://developer.work.weixin.qq.com/document/path/93620) |
| `oa.meeting_room.cancel_book` | `POST /cgi-bin/oa/meetingroom/cancel_book` | 企业 | — | `oa.meeting_room.meeting_room.MeetingRoomAPI.cancel_book` | `StatusResponse` | [取消预定会议室](https://developer.work.weixin.qq.com/document/path/93620) |
| `oa.meeting_room.del_` | `POST /cgi-bin/oa/meetingroom/del` | 企业 | — | `oa.meeting_room.meeting_room.MeetingRoomAPI.del_` | `StatusResponse` | [删除会议室](https://developer.work.weixin.qq.com/document/path/93619) |
| `oa.meeting_room.edit` | `POST /cgi-bin/oa/meetingroom/edit` | 企业 | — | `oa.meeting_room.meeting_room.MeetingRoomAPI.edit` | `StatusResponse` | [编辑会议室](https://developer.work.weixin.qq.com/document/path/93619) |
| `oa.meeting_room.get_booking_info` | `POST /cgi-bin/oa/meetingroom/get_booking_info` | 企业 | — | `oa.meeting_room.meeting_room.MeetingRoomAPI.get_booking_info` | `GetBookingInfoResponse` | [查询会议室的预定信息](https://developer.work.weixin.qq.com/document/path/93620) |
| `oa.meeting_room.list` | `POST /cgi-bin/oa/meetingroom/list` | 企业 | — | `oa.meeting_room.meeting_room.MeetingRoomAPI.list` | `ListResponse` | [查询会议室](https://developer.work.weixin.qq.com/document/path/93619) |
| `oa.schedule.add` | `POST /cgi-bin/oa/schedule/add` | 企业 | — | `oa.schedule.ScheduleAPI.add` | `AddResponse` | [创建日程](https://developer.work.weixin.qq.com/document/path/92622) |
| `oa.schedule.add_attendees` | `POST /cgi-bin/oa/schedule/add_attendees` | 企业 | — | `oa.schedule.ScheduleAPI.add_attendees` | `StatusResponse` | [新增日程参与者](https://developer.work.weixin.qq.com/document/path/97721) |
| `oa.schedule.del_` | `POST /cgi-bin/oa/schedule/del` | 企业 | — | `oa.schedule.ScheduleAPI.del_` | `StatusResponse` | [取消日程](https://developer.work.weixin.qq.com/document/path/92625) |
| `oa.schedule.del_attendees` | `POST /cgi-bin/oa/schedule/del_attendees` | 企业 | — | `oa.schedule.ScheduleAPI.del_attendees` | `StatusResponse` | [删除日程参与者](https://developer.work.weixin.qq.com/document/path/97722) |
| `oa.schedule.get` | `POST /cgi-bin/oa/schedule/get` | 企业 | — | `oa.schedule.ScheduleAPI.get` | `GetResponse` | [获取日程](https://developer.work.weixin.qq.com/document/path/92624) |
| `oa.schedule.get_by_calendar` | `POST /cgi-bin/oa/schedule/get_by_calendar` | 企业 | — | `oa.schedule.ScheduleAPI.get_by_calendar` | `GetByCalendarResponse` | [获取日历下的日程列表](https://developer.work.weixin.qq.com/document/path/92626) |
| `oa.schedule.update` | `POST /cgi-bin/oa/schedule/update` | 企业 | — | `oa.schedule.ScheduleAPI.update` | `UpdateResponse` | [更新日程](https://developer.work.weixin.qq.com/document/path/92623) |
| `oa.vacation.get_corp_conf` | `GET /cgi-bin/oa/vacation/getcorpconf` | 企业 | — | `oa.vacation.VacationAPI.get_corp_conf` | `GetCorpConfResponse` | [获取企业假期管理配置](https://developer.work.weixin.qq.com/document/path/93375) |
| `oa.vacation.get_user_vacation_quota` | `POST /cgi-bin/oa/vacation/getuservacationquota` | 企业 | — | `oa.vacation.VacationAPI.get_user_vacation_quota` | `GetUserVacationQuotaResponse` | [获取成员假期余额](https://developer.work.weixin.qq.com/document/path/93376) |
| `oa.vacation.set_one_user_quota` | `POST /cgi-bin/oa/vacation/setoneuserquota` | 企业 | — | `oa.vacation.VacationAPI.set_one_user_quota` | `StatusResponse` | [修改成员假期余额](https://developer.work.weixin.qq.com/document/path/93377) |

### check_in

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `check_in.add_check_in_option` | `POST /cgi-bin/checkin/add_checkin_option` | 企业 | 第三方 | `check_in.CheckInAPI.add_check_in_option` | `StatusResponse` | [创建打卡规则](https://developer.work.weixin.qq.com/document/path/98041) |
| `check_in.add_check_in_record` | `POST /cgi-bin/checkin/add_checkin_record` | 企业 | 代开发、第三方 | `check_in.CheckInAPI.add_check_in_record` | `StatusResponse` | [添加打卡记录](https://developer.work.weixin.qq.com/document/path/99647) |
| `check_in.add_check_in_user_face` | `POST /cgi-bin/checkin/addcheckinuserface` | 企业 | 代开发、第三方 | `check_in.CheckInAPI.add_check_in_user_face` | `StatusResponse` | [录入打卡人员人脸信息](https://developer.work.weixin.qq.com/document/path/93378) |
| `check_in.clear_check_in_option_array_field` | `POST /cgi-bin/checkin/clear_checkin_option_array_field` | 企业 | 第三方 | `check_in.CheckInAPI.clear_check_in_option_array_field` | `StatusResponse` | [清空打卡规则数组元素](https://developer.work.weixin.qq.com/document/path/98041) |
| `check_in.del_check_in_option` | `POST /cgi-bin/checkin/del_checkin_option` | 企业 | 第三方 | `check_in.CheckInAPI.del_check_in_option` | `StatusResponse` | [删除打卡规则](https://developer.work.weixin.qq.com/document/path/98041) |
| `check_in.get_check_in_data` | `POST /cgi-bin/checkin/getcheckindata` | 企业 | — | `check_in.CheckInAPI.get_check_in_data` | `GetCheckInDataResponse` | [获取打卡记录数据](https://developer.work.weixin.qq.com/document/path/90262) |
| `check_in.get_check_in_day_data` | `POST /cgi-bin/checkin/getcheckin_daydata` | 企业 | — | `check_in.CheckInAPI.get_check_in_day_data` | `GetCheckInDayDataResponse` | [获取打卡日报数据](https://developer.work.weixin.qq.com/document/path/93374) |
| `check_in.get_check_in_month_data` | `POST /cgi-bin/checkin/getcheckin_monthdata` | 企业 | — | `check_in.CheckInAPI.get_check_in_month_data` | `GetCheckInMonthDataResponse` | [获取打卡月报数据](https://developer.work.weixin.qq.com/document/path/93387) |
| `check_in.get_check_in_option` | `POST /cgi-bin/checkin/getcheckinoption` | 企业 | — | `check_in.CheckInAPI.get_check_in_option` | `GetCheckInOptionResponse` | [获取员工打卡规则](https://developer.work.weixin.qq.com/document/path/90263) |
| `check_in.get_check_in_schedule_list` | `POST /cgi-bin/checkin/getcheckinschedulist` | 企业 | — | `check_in.CheckInAPI.get_check_in_schedule_list` | `GetCheckInScheduleListResponse` | [获取打卡人员排班信息](https://developer.work.weixin.qq.com/document/path/93380) |
| `check_in.get_corp_check_in_option` | `POST /cgi-bin/checkin/getcorpcheckinoption` | 企业 | 第三方 | `check_in.CheckInAPI.get_corp_check_in_option` | `GetCorpCheckInOptionResponse` | [获取企业所有打卡规则](https://developer.work.weixin.qq.com/document/path/93384) |
| `check_in.punch_correction` | `POST /cgi-bin/checkin/punch_correction` | 企业 | 代开发、第三方 | `check_in.CheckInAPI.punch_correction` | `StatusResponse` | [为打卡人员补卡](https://developer.work.weixin.qq.com/document/path/95803) |
| `check_in.set_check_in_schedule_list` | `POST /cgi-bin/checkin/setcheckinschedulist` | 企业 | — | `check_in.CheckInAPI.set_check_in_schedule_list` | `StatusResponse` | [为打卡人员排班](https://developer.work.weixin.qq.com/document/path/93385) |
| `check_in.update_check_in_option` | `POST /cgi-bin/checkin/update_checkin_option` | 企业 | 第三方 | `check_in.CheckInAPI.update_check_in_option` | `StatusResponse` | [修改打卡规则](https://developer.work.weixin.qq.com/document/path/98041) |

### hr

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `hr.get_fields` | `GET /cgi-bin/hr/get_fields` | 企业 | 代开发、第三方 | `hr.HrAPI.get_fields` | `StaffFieldsResponse` | [获取员工字段配置](https://developer.work.weixin.qq.com/document/path/99131) |
| `hr.get_staff_info` | `POST /cgi-bin/hr/get_staff_info` | 企业 | 代开发、第三方 | `hr.HrAPI.get_staff_info` | `GetStaffInfoResponse` | [获取员工花名册信息](https://developer.work.weixin.qq.com/document/path/99132) |
| `hr.update_staff_info` | `POST /cgi-bin/hr/update_staff_info` | 企业 | 代开发、第三方 | `hr.HrAPI.update_staff_info` | `UpdateStaffInfoResponse` | [更新员工花名册信息](https://developer.work.weixin.qq.com/document/path/99133) |

### school

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `school.agent.get_allow_scope` | `GET /cgi-bin/school/agent/get_allow_scope` | 企业 | — | `school.agent.AgentAPI.get_allow_scope` | `GetAllowScopeResponse` | [获取可使用的家长范围](https://developer.work.weixin.qq.com/document/path/94895) |
| `school.department.create` | `POST /cgi-bin/school/department/create` | 企业 | — | `school.department.DepartmentAPI.create` | `CreateResponse` | [创建部门](https://developer.work.weixin.qq.com/document/path/92340) |
| `school.department.delete` | `GET /cgi-bin/school/department/delete` | 企业 | — | `school.department.DepartmentAPI.delete` | `StatusResponse` | [删除部门](https://developer.work.weixin.qq.com/document/path/92342) |
| `school.department.list` | `GET /cgi-bin/school/department/list` | 企业 | — | `school.department.DepartmentAPI.list` | `ListResponse` | [获取部门列表](https://developer.work.weixin.qq.com/document/path/92343) |
| `school.department.update` | `POST /cgi-bin/school/department/update` | 企业 | — | `school.department.DepartmentAPI.update` | `StatusResponse` | [更新部门](https://developer.work.weixin.qq.com/document/path/92341) |
| `school.get_chat_create_mode` | `GET /cgi-bin/school/get_chat_create_mode` | 企业 | — | `school.school.SchoolAPI.get_chat_create_mode` | `GetChatCreateModeResponse` | [获取创建方式](https://developer.work.weixin.qq.com/document/path/92430) |
| `school.get_payment_result` | `POST /cgi-bin/school/get_payment_result` | 企业 | — | `school.school.SchoolAPI.get_payment_result` | `GetPaymentResultResponse` | [获取学生付款结果](https://developer.work.weixin.qq.com/document/path/94470) |
| `school.get_teacher_view_mode` | `GET /cgi-bin/school/get_teacher_view_mode` | 企业 | — | `school.school.SchoolAPI.get_teacher_view_mode` | `GetTeacherViewModeResponse` | [获取「老师可查看班级」的模式](https://developer.work.weixin.qq.com/document/path/92652) |
| `school.get_trade` | `POST /cgi-bin/school/get_trade` | 企业 | — | `school.school.SchoolAPI.get_trade` | `GetTradeResponse` | [获取订单详情](https://developer.work.weixin.qq.com/document/path/94471) |
| `school.get_user_info` | `GET /cgi-bin/school/getuserinfo` | 企业 | — | `school.school.SchoolAPI.get_user_info` | `GetUserInfoResponse` | [获取家校访问用户身份](https://developer.work.weixin.qq.com/document/path/95791) |
| `school.living.get_living_info` | `GET /cgi-bin/school/living/get_living_info` | 企业 | — | `school.living.LivingAPI.get_living_info` | `GetLivingInfoResponse` | [获取直播详情](https://developer.work.weixin.qq.com/document/path/93740) |
| `school.living.get_unwatch_stat` | `POST /cgi-bin/school/living/get_unwatch_stat` | 企业 | — | `school.living.LivingAPI.get_unwatch_stat` | `GetUnwatchStatResponse` | [获取未观看直播统计](https://developer.work.weixin.qq.com/document/path/93742) |
| `school.living.get_unwatch_stat_v2` | `POST /cgi-bin/school/living/get_unwatch_stat_v2` | 企业 | — | `school.living.LivingAPI.get_unwatch_stat_v2` | `GetUnwatchStatV2Response` | [获取未观看直播统计V2](https://developer.work.weixin.qq.com/document/path/95795) |
| `school.living.get_watch_stat` | `POST /cgi-bin/school/living/get_watch_stat` | 企业 | — | `school.living.LivingAPI.get_watch_stat` | `GetWatchStatResponse` | [获取观看直播统计](https://developer.work.weixin.qq.com/document/path/93741) |
| `school.living.get_watch_stat_v2` | `POST /cgi-bin/school/living/get_watch_stat_v2` | 企业 | — | `school.living.LivingAPI.get_watch_stat_v2` | `GetWatchStatV2Response` | [获取观看直播统计V2](https://developer.work.weixin.qq.com/document/path/95793) |
| `school.set_arch_sync_mode` | `POST /cgi-bin/school/set_arch_sync_mode` | 企业 | — | `school.school.SchoolAPI.set_arch_sync_mode` | `StatusResponse` | [设置家校通讯录自动同步模式](https://developer.work.weixin.qq.com/document/path/92345) |
| `school.set_chat_create_mode` | `POST /cgi-bin/school/set_chat_create_mode` | 企业 | — | `school.school.SchoolAPI.set_chat_create_mode` | `StatusResponse` | [设置创建方式](https://developer.work.weixin.qq.com/document/path/92430) |
| `school.set_parent_visible_agent` | `POST /cgi-bin/school/set_parent_visible_agent` | 企业 | — | `school.school.SchoolAPI.set_parent_visible_agent` | `SetParentVisibleAgentResponse` | [设置家长可使用的应用](https://developer.work.weixin.qq.com/document/path/92822) |
| `school.set_teacher_view_mode` | `POST /cgi-bin/school/set_teacher_view_mode` | 企业 | — | `school.school.SchoolAPI.set_teacher_view_mode` | `StatusResponse` | [设置「老师可查看班级」的模式](https://developer.work.weixin.qq.com/document/path/92652) |
| `school.set_upgrade_info` | `POST /cgi-bin/school/set_upgrade_info` | 企业 | — | `school.school.SchoolAPI.set_upgrade_info` | `SetUpgradeInfoResponse` | [修改自动升年级的配置](https://developer.work.weixin.qq.com/document/path/92949) |
| `school.user.batch_create_parent` | `POST /cgi-bin/school/user/batch_create_parent` | 企业 | — | `school.user.UserAPI.batch_create_parent` | `BatchCreateParentResponse` | [批量创建家长](https://developer.work.weixin.qq.com/document/path/92334) |
| `school.user.batch_create_student` | `POST /cgi-bin/school/user/batch_create_student` | 企业 | — | `school.user.UserAPI.batch_create_student` | `BatchCreateStudentResponse` | [批量创建学生](https://developer.work.weixin.qq.com/document/path/92328) |
| `school.user.batch_delete_parent` | `POST /cgi-bin/school/user/batch_delete_parent` | 企业 | — | `school.user.UserAPI.batch_delete_parent` | `BatchDeleteParentResponse` | [批量删除家长](https://developer.work.weixin.qq.com/document/path/92335) |
| `school.user.batch_delete_student` | `POST /cgi-bin/school/user/batch_delete_student` | 企业 | — | `school.user.UserAPI.batch_delete_student` | `BatchDeleteStudentResponse` | [批量删除学生](https://developer.work.weixin.qq.com/document/path/92329) |
| `school.user.batch_update_parent` | `POST /cgi-bin/school/user/batch_update_parent` | 企业 | — | `school.user.UserAPI.batch_update_parent` | `BatchUpdateParentResponse` | [批量更新家长](https://developer.work.weixin.qq.com/document/path/92336) |
| `school.user.batch_update_student` | `POST /cgi-bin/school/user/batch_update_student` | 企业 | — | `school.user.UserAPI.batch_update_student` | `BatchUpdateStudentResponse` | [批量更新学生](https://developer.work.weixin.qq.com/document/path/92330) |
| `school.user.create_parent` | `POST /cgi-bin/school/user/create_parent` | 企业 | — | `school.user.UserAPI.create_parent` | `StatusResponse` | [创建家长](https://developer.work.weixin.qq.com/document/path/92331) |
| `school.user.create_student` | `POST /cgi-bin/school/user/create_student` | 企业 | — | `school.user.UserAPI.create_student` | `StatusResponse` | [创建学生](https://developer.work.weixin.qq.com/document/path/92325) |
| `school.user.delete_parent` | `GET /cgi-bin/school/user/delete_parent` | 企业 | — | `school.user.UserAPI.delete_parent` | `StatusResponse` | [删除家长](https://developer.work.weixin.qq.com/document/path/92332) |
| `school.user.delete_student` | `GET /cgi-bin/school/user/delete_student` | 企业 | — | `school.user.UserAPI.delete_student` | `StatusResponse` | [删除学生](https://developer.work.weixin.qq.com/document/path/92326) |
| `school.user.get` | `GET /cgi-bin/school/user/get` | 企业 | — | `school.user.UserAPI.get` | `GetResponse` | [读取学生或家长](https://developer.work.weixin.qq.com/document/path/92337) |
| `school.user.get_health_qr_code` | `POST /cgi-bin/school/user/get_health_qrcode` | 企业 | — | `school.user.UserAPI.get_health_qr_code` | `GetHealthQrCodeResponse` | [获取企业成员健康码](https://developer.work.weixin.qq.com/document/path/96794) |
| `school.user.get_teacher_customize_health_info` | `POST /cgi-bin/school/user/get_teacher_customize_health_info` | 企业 | — | `school.user.UserAPI.get_teacher_customize_health_info` | `GetTeacherCustomizeHealthInfoResponse` | [获取企业成员健康信息](https://developer.work.weixin.qq.com/document/path/96793) |
| `school.user.list` | `GET /cgi-bin/school/user/list` | 企业 | — | `school.user.UserAPI.list` | `ListResponse` | [获取部门学生详情](https://developer.work.weixin.qq.com/document/path/92338) |
| `school.user.list_parent` | `GET /cgi-bin/school/user/list_parent` | 企业 | — | `school.user.UserAPI.list_parent` | `ListParentResponse` | [获取部门家长详情](https://developer.work.weixin.qq.com/document/path/92446) |
| `school.user.update_parent` | `POST /cgi-bin/school/user/update_parent` | 企业 | — | `school.user.UserAPI.update_parent` | `StatusResponse` | [更新家长](https://developer.work.weixin.qq.com/document/path/92333) |
| `school.user.update_student` | `POST /cgi-bin/school/user/update_student` | 企业 | — | `school.user.UserAPI.update_student` | `StatusResponse` | [更新学生](https://developer.work.weixin.qq.com/document/path/92327) |

### health

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `health.get_health_report_stat` | `POST /cgi-bin/health/get_health_report_stat` | 企业 | 代开发、第三方 | `health.HealthAPI.get_health_report_stat` | `GetHealthReportStatResponse` | [获取健康上报使用统计](https://developer.work.weixin.qq.com/document/path/93676) |
| `health.get_report_answer` | `POST /cgi-bin/health/get_report_answer` | 企业 | 代开发、第三方 | `health.HealthAPI.get_report_answer` | `GetReportAnswerResponse` | [获取用户填写答案](https://developer.work.weixin.qq.com/document/path/93679) |
| `health.get_report_job_ids` | `POST /cgi-bin/health/get_report_jobids` | 企业 | 代开发、第三方 | `health.HealthAPI.get_report_job_ids` | `GetReportJobIdsResponse` | [获取健康上报任务ID列表](https://developer.work.weixin.qq.com/document/path/93677) |
| `health.get_report_job_info` | `POST /cgi-bin/health/get_report_job_info` | 企业 | 代开发、第三方 | `health.HealthAPI.get_report_job_info` | `GetReportJobInfoResponse` | [获取健康上报任务详情](https://developer.work.weixin.qq.com/document/path/93678) |

### report

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `report.grid.add` | `POST /cgi-bin/report/grid/add` | 企业 | 第三方 | `report.grid.GridAPI.add` | `AddResponse` | [添加网格](https://developer.work.weixin.qq.com/document/path/94478) |
| `report.grid.add_cata` | `POST /cgi-bin/report/grid/add_cata` | 企业 | 第三方 | `report.grid.GridAPI.add_cata` | `AddCataResponse` | [添加事件类别](https://developer.work.weixin.qq.com/document/path/94536) |
| `report.grid.delete` | `POST /cgi-bin/report/grid/delete` | 企业 | 第三方 | `report.grid.GridAPI.delete` | `StatusResponse` | [删除网格](https://developer.work.weixin.qq.com/document/path/94480) |
| `report.grid.delete_cata` | `POST /cgi-bin/report/grid/delete_cata` | 企业 | 第三方 | `report.grid.GridAPI.delete_cata` | `StatusResponse` | [删除事件类别](https://developer.work.weixin.qq.com/document/path/94538) |
| `report.grid.get_user_grid_info` | `POST /cgi-bin/report/grid/get_user_grid_info` | 企业 | 第三方 | `report.grid.GridAPI.get_user_grid_info` | `GetUserGridInfoResponse` | [获取用户负责及参与的网格列表](https://developer.work.weixin.qq.com/document/path/94482) |
| `report.grid.list` | `POST /cgi-bin/report/grid/list` | 企业 | 代开发、第三方 | `report.grid.GridAPI.list` | `ListResponse` | [获取网格列表](https://developer.work.weixin.qq.com/document/path/94481) |
| `report.grid.list_cata` | `POST /cgi-bin/report/grid/list_cata` | 企业 | 第三方 | `report.grid.GridAPI.list_cata` | `ListCataResponse` | [获取事件类别列表](https://developer.work.weixin.qq.com/document/path/94540) |
| `report.grid.update` | `POST /cgi-bin/report/grid/update` | 企业 | 第三方 | `report.grid.GridAPI.update` | `UpdateResponse` | [编辑网格](https://developer.work.weixin.qq.com/document/path/94479) |
| `report.grid.update_cata` | `POST /cgi-bin/report/grid/update_cata` | 企业 | 第三方 | `report.grid.GridAPI.update_cata` | `StatusResponse` | [修改事件类别](https://developer.work.weixin.qq.com/document/path/94537) |
| `report.patrol.category_statistic` | `POST /cgi-bin/report/patrol/category_statistic` | 企业 | 代开发、第三方 | `report.patrol.PatrolAPI.category_statistic` | `CategoryStatisticResponse` | [获取上报事件分类统计](https://developer.work.weixin.qq.com/document/path/93534) |
| `report.patrol.get_corp_status` | `POST /cgi-bin/report/patrol/get_corp_status` | 企业 | 代开发、第三方 | `report.patrol.PatrolAPI.get_corp_status` | `GetCorpStatusResponse` | [获取单位巡查上报数据统计](https://developer.work.weixin.qq.com/document/path/93532) |
| `report.patrol.get_grid_info` | `GET /cgi-bin/report/patrol/get_grid_info` | 企业 | 代开发、第三方 | `report.patrol.PatrolAPI.get_grid_info` | `GetGridInfoResponse` | [获取配置的网格及网格负责人](https://developer.work.weixin.qq.com/document/path/93531) |
| `report.patrol.get_order_info` | `POST /cgi-bin/report/patrol/get_order_info` | 企业 | 代开发、第三方 | `report.patrol.PatrolAPI.get_order_info` | `GetOrderInfoResponse` | [获取巡查上报的事件详情信息](https://developer.work.weixin.qq.com/document/path/93535) |
| `report.patrol.get_order_list` | `POST /cgi-bin/report/patrol/get_order_list` | 企业 | 代开发、第三方 | `report.patrol.PatrolAPI.get_order_list` | `GetOrderListResponse` | [获取巡查上报事件列表](https://developer.work.weixin.qq.com/document/path/93536) |
| `report.patrol.get_user_status` | `POST /cgi-bin/report/patrol/get_user_status` | 企业 | 代开发、第三方 | `report.patrol.PatrolAPI.get_user_status` | `GetUserStatusResponse` | [获取个人巡查上报数据统计](https://developer.work.weixin.qq.com/document/path/93533) |
| `report.resident.category_statistic` | `POST /cgi-bin/report/resident/category_statistic` | 企业 | 代开发、第三方 | `report.resident.ResidentAPI.category_statistic` | `CategoryStatisticResponse` | [获取上报事件分类统计](https://developer.work.weixin.qq.com/document/path/93517) |
| `report.resident.get_corp_status` | `POST /cgi-bin/report/resident/get_corp_status` | 企业 | 代开发、第三方 | `report.resident.ResidentAPI.get_corp_status` | `GetCorpStatusResponse` | [获取单位居民上报数据统计](https://developer.work.weixin.qq.com/document/path/93515) |
| `report.resident.get_grid_info` | `GET /cgi-bin/report/resident/get_grid_info` | 企业 | 代开发、第三方 | `report.resident.ResidentAPI.get_grid_info` | `GetGridInfoResponse` | [获取配置的网格及网格负责人](https://developer.work.weixin.qq.com/document/path/93514) |
| `report.resident.get_order_info` | `POST /cgi-bin/report/resident/get_order_info` | 企业 | 代开发、第三方 | `report.resident.ResidentAPI.get_order_info` | `GetOrderInfoResponse` | [获取居民上报的事件详情信息](https://developer.work.weixin.qq.com/document/path/93519) |
| `report.resident.get_order_list` | `POST /cgi-bin/report/resident/get_order_list` | 企业 | 代开发、第三方 | `report.resident.ResidentAPI.get_order_list` | `GetOrderListResponse` | [获取居民上报事件列表](https://developer.work.weixin.qq.com/document/path/93518) |
| `report.resident.get_user_status` | `POST /cgi-bin/report/resident/get_user_status` | 企业 | 代开发、第三方 | `report.resident.ResidentAPI.get_user_status` | `GetUserStatusResponse` | [获取个人居民上报数据统计](https://developer.work.weixin.qq.com/document/path/93516) |

### exmail

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `exmail.account.act_email` | `POST /cgi-bin/exmail/account/act_email` | 企业 | — | `exmail.account.AccountAPI.act_email` | `StatusResponse` | [禁用/启用邮箱账号](https://developer.work.weixin.qq.com/document/path/95512) |
| `exmail.app.compose_send` | `POST /cgi-bin/exmail/app/compose_send` | 企业 | — | `exmail.app.AppAPI.compose_send` | `StatusResponse` | [发送普通邮件](https://developer.work.weixin.qq.com/document/path/97445) |
| `exmail.app.get_email_alias` | `POST /cgi-bin/exmail/app/get_email_alias` | 企业 | — | `exmail.app.AppAPI.get_email_alias` | `GetEmailAliasResponse` | [查询应用邮箱账号](https://developer.work.weixin.qq.com/document/path/97991) |
| `exmail.app.get_mail_list` | `POST /cgi-bin/exmail/app/get_mail_list` | 企业 | — | `exmail.app.AppAPI.get_mail_list` | `GetMailListResponse` | [获取收件箱邮件列表](https://developer.work.weixin.qq.com/document/path/97369) |
| `exmail.app.read_mail` | `POST /cgi-bin/exmail/app/read_mail` | 企业 | — | `exmail.app.AppAPI.read_mail` | `ReadMailResponse` | [获取邮件内容](https://developer.work.weixin.qq.com/document/path/97979) |
| `exmail.app.update_email_alias` | `POST /cgi-bin/exmail/app/update_email_alias` | 企业 | — | `exmail.app.AppAPI.update_email_alias` | `StatusResponse` | [更新应用邮箱账号](https://developer.work.weixin.qq.com/document/path/97373) |
| `exmail.group.create` | `POST /cgi-bin/exmail/group/create` | 企业 | — | `exmail.group.GroupAPI.create` | `StatusResponse` | [创建邮件群组](https://developer.work.weixin.qq.com/document/path/95510) |
| `exmail.group.delete` | `POST /cgi-bin/exmail/group/delete` | 企业 | — | `exmail.group.GroupAPI.delete` | `StatusResponse` | [删除邮件群组](https://developer.work.weixin.qq.com/document/path/97996) |
| `exmail.group.get` | `GET /cgi-bin/exmail/group/get` | 企业 | — | `exmail.group.GroupAPI.get` | `GetResponse` | [获取邮件群组详情](https://developer.work.weixin.qq.com/document/path/97997) |
| `exmail.group.search` | `GET /cgi-bin/exmail/group/search` | 企业 | — | `exmail.group.GroupAPI.search` | `SearchResponse` | [模糊搜索邮件群组](https://developer.work.weixin.qq.com/document/path/97998) |
| `exmail.group.update` | `POST /cgi-bin/exmail/group/update` | 企业 | — | `exmail.group.GroupAPI.update` | `StatusResponse` | [更新邮件群组](https://developer.work.weixin.qq.com/document/path/97995) |
| `exmail.mail.get_new_count` | `POST /cgi-bin/exmail/mail/get_newcount` | 企业 | — | `exmail.mail.MailAPI.get_new_count` | `GetNewCountResponse` | [获取邮件未读数](https://developer.work.weixin.qq.com/document/path/95514) |
| `exmail.public_mail.create` | `POST /cgi-bin/exmail/publicmail/create` | 企业 | — | `exmail.public_mail.PublicMailAPI.create` | `CreateResponse` | [创建公共邮箱](https://developer.work.weixin.qq.com/document/path/95511) |
| `exmail.public_mail.delete` | `POST /cgi-bin/exmail/publicmail/delete` | 企业 | — | `exmail.public_mail.PublicMailAPI.delete` | `StatusResponse` | [删除公共邮箱](https://developer.work.weixin.qq.com/document/path/98001) |
| `exmail.public_mail.delete_auth_code` | `POST /cgi-bin/exmail/publicmail/delete_auth_code` | 企业 | — | `exmail.public_mail.PublicMailAPI.delete_auth_code` | `StatusResponse` | [删除客户端专用密码](https://developer.work.weixin.qq.com/document/path/100184) |
| `exmail.public_mail.get` | `POST /cgi-bin/exmail/publicmail/get` | 企业 | — | `exmail.public_mail.PublicMailAPI.get` | `GetResponse` | [获取公共邮箱详情](https://developer.work.weixin.qq.com/document/path/98002) |
| `exmail.public_mail.get_auth_code_list` | `POST /cgi-bin/exmail/publicmail/get_auth_code_list` | 企业 | — | `exmail.public_mail.PublicMailAPI.get_auth_code_list` | `GetAuthCodeListResponse` | [获取客户端专用密码列表](https://developer.work.weixin.qq.com/document/path/100183) |
| `exmail.public_mail.search` | `GET /cgi-bin/exmail/publicmail/search` | 企业 | — | `exmail.public_mail.PublicMailAPI.search` | `SearchResponse` | [模糊搜索公共邮箱](https://developer.work.weixin.qq.com/document/path/98003) |
| `exmail.public_mail.update` | `POST /cgi-bin/exmail/publicmail/update` | 企业 | — | `exmail.public_mail.PublicMailAPI.update` | `UpdateResponse` | [更新公共邮箱](https://developer.work.weixin.qq.com/document/path/98000) |
| `exmail.user_option.get` | `POST /cgi-bin/exmail/useroption/get` | 企业 | — | `exmail.user_option.UserOptionAPI.get` | `GetResponse` | [获取用户功能属性](https://developer.work.weixin.qq.com/document/path/95513) |
| `exmail.user_option.update` | `POST /cgi-bin/exmail/useroption/update` | 企业 | — | `exmail.user_option.UserOptionAPI.update` | `StatusResponse` | [更改用户功能属性](https://developer.work.weixin.qq.com/document/path/98008) |
| `exmail.vip.batch_add` | `POST /cgi-bin/exmail/vip/batch_add` | 企业 | — | `exmail.vip.VipAPI.batch_add` | `BatchAddResponse` | [分配高级功能账号](https://developer.work.weixin.qq.com/document/path/99316) |
| `exmail.vip.batch_del` | `POST /cgi-bin/exmail/vip/batch_del` | 企业 | — | `exmail.vip.VipAPI.batch_del` | `BatchDelResponse` | [取消高级功能账号](https://developer.work.weixin.qq.com/document/path/99317) |
| `exmail.vip.list` | `POST /cgi-bin/exmail/vip/list` | 企业 | — | `exmail.vip.VipAPI.list` | `ListResponse` | [获取高级功能账号列表](https://developer.work.weixin.qq.com/document/path/99318) |

### todo

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `todo.get` | `POST /cgi-bin/todo/get` | 企业 | — | `todo.TodoAPI.get` | `GetResponse` | [获取待办详情](https://developer.work.weixin.qq.com/document/path/101524) |
| `todo.update` | `POST /cgi-bin/todo/update` | 企业 | — | `todo.TodoAPI.update` | `StatusResponse` | [更新待办状态](https://developer.work.weixin.qq.com/document/path/101534) |

### we_doc

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `we_doc.create_doc` | `POST /cgi-bin/wedoc/create_doc` | 企业 | — | `we_doc.we_doc.WeDocAPI.create_doc` | `CreateDocResponse` | [新建文档](https://developer.work.weixin.qq.com/document/path/97460) |
| `we_doc.create_form` | `POST /cgi-bin/wedoc/create_form` | 企业 | — | `we_doc.we_doc.WeDocAPI.create_form` | `CreateFormResponse` | [创建收集表](https://developer.work.weixin.qq.com/document/path/97462) |
| `we_doc.del_doc` | `POST /cgi-bin/wedoc/del_doc` | 企业 | — | `we_doc.we_doc.WeDocAPI.del_doc` | `StatusResponse` | [删除文档](https://developer.work.weixin.qq.com/document/path/97735) |
| `we_doc.doc_get_auth` | `POST /cgi-bin/wedoc/doc_get_auth` | 企业 | — | `we_doc.we_doc.WeDocAPI.doc_get_auth` | `DocGetAuthResponse` | [获取文档权限信息](https://developer.work.weixin.qq.com/document/path/97461) |
| `we_doc.doc_share` | `POST /cgi-bin/wedoc/doc_share` | 企业 | — | `we_doc.we_doc.WeDocAPI.doc_share` | `DocShareResponse` | [分享文档](https://developer.work.weixin.qq.com/document/path/97733) |
| `we_doc.document.batch_update` | `POST /cgi-bin/wedoc/document/batch_update` | 企业 | — | `we_doc.document.DocumentAPI.batch_update` | `StatusResponse` | [编辑文档内容](https://developer.work.weixin.qq.com/document/path/97626) |
| `we_doc.document.get` | `POST /cgi-bin/wedoc/document/get` | 企业 | — | `we_doc.document.DocumentAPI.get` | `GetResponse` | [获取文档数据](https://developer.work.weixin.qq.com/document/path/101161) |
| `we_doc.file_upload` | `POST /cgi-bin/wedoc/file_upload` | 企业 | — | `we_doc.we_doc.WeDocAPI.file_upload` | `FileUploadResponse` | [上传文档文件](https://developer.work.weixin.qq.com/document/path/101870) |
| `we_doc.file_upload_finish` | `POST /cgi-bin/wedoc/file_upload_finish` | 企业 | — | `we_doc.we_doc.WeDocAPI.file_upload_finish` | `FileUploadFinishResponse` | [分块上传完成](https://developer.work.weixin.qq.com/document/path/101871) |
| `we_doc.file_upload_init` | `POST /cgi-bin/wedoc/file_upload_init` | 企业 | — | `we_doc.we_doc.WeDocAPI.file_upload_init` | `FileUploadInitResponse` | [分块上传初始化](https://developer.work.weixin.qq.com/document/path/101871) |
| `we_doc.file_upload_part` | `POST /cgi-bin/wedoc/file_upload_part` | 企业 | — | `we_doc.we_doc.WeDocAPI.file_upload_part` | `StatusResponse` | [分块上传文件](https://developer.work.weixin.qq.com/document/path/101871) |
| `we_doc.get_doc_base_info` | `POST /cgi-bin/wedoc/get_doc_base_info` | 企业 | — | `we_doc.we_doc.WeDocAPI.get_doc_base_info` | `GetDocBaseInfoResponse` | [获取文档基础信息](https://developer.work.weixin.qq.com/document/path/97734) |
| `we_doc.get_form_answer` | `POST /cgi-bin/wedoc/get_form_answer` | 企业 | — | `we_doc.we_doc.WeDocAPI.get_form_answer` | `GetFormAnswerResponse` | [读取收集表答案](https://developer.work.weixin.qq.com/document/path/97819) |
| `we_doc.get_form_info` | `POST /cgi-bin/wedoc/get_form_info` | 企业 | — | `we_doc.we_doc.WeDocAPI.get_form_info` | `GetFormInfoResponse` | [获取收集表信息](https://developer.work.weixin.qq.com/document/path/97817) |
| `we_doc.get_form_statistic` | `POST /cgi-bin/wedoc/get_form_statistic` | 企业 | — | `we_doc.we_doc.WeDocAPI.get_form_statistic` | `GetFormStatisticResponse` | [收集表的统计信息查询](https://developer.work.weixin.qq.com/document/path/97818) |
| `we_doc.image_upload` | `POST /cgi-bin/wedoc/image_upload` | 企业 | — | `we_doc.we_doc.WeDocAPI.image_upload` | `ImageUploadResponse` | [上传文档图片](https://developer.work.weixin.qq.com/document/path/99933) |
| `we_doc.mod_doc_join_rule` | `POST /cgi-bin/wedoc/mod_doc_join_rule` | 企业 | — | `we_doc.we_doc.WeDocAPI.mod_doc_join_rule` | `StatusResponse` | [修改文档加入规则](https://developer.work.weixin.qq.com/document/path/97778) |
| `we_doc.mod_doc_member` | `POST /cgi-bin/wedoc/mod_doc_member` | 企业 | — | `we_doc.we_doc.WeDocAPI.mod_doc_member` | `StatusResponse` | [修改文档成员与权限](https://developer.work.weixin.qq.com/document/path/97781) |
| `we_doc.mod_doc_safty_setting` | `POST /cgi-bin/wedoc/mod_doc_safty_setting` | 企业 | — | `we_doc.we_doc.WeDocAPI.mod_doc_safty_setting` | `StatusResponse` | [修改文档安全设置](https://developer.work.weixin.qq.com/document/path/97782) |
| `we_doc.modify_form` | `POST /cgi-bin/wedoc/modify_form` | 企业 | — | `we_doc.we_doc.WeDocAPI.modify_form` | `StatusResponse` | [编辑收集表](https://developer.work.weixin.qq.com/document/path/97816) |
| `we_doc.rename_doc` | `POST /cgi-bin/wedoc/rename_doc` | 企业 | — | `we_doc.we_doc.WeDocAPI.rename_doc` | `StatusResponse` | [重命名文档](https://developer.work.weixin.qq.com/document/path/97736) |
| `we_doc.smart_doc.add_blocks` | `POST /cgi-bin/wedoc/smartdoc/add_blocks` | 企业 | — | `we_doc.smart_doc.SmartDocAPI.add_blocks` | `AddBlocksResponse` | [添加内容块](https://developer.work.weixin.qq.com/document/path/101623) |
| `we_doc.smart_doc.add_page` | `POST /cgi-bin/wedoc/smartdoc/add_page` | 企业 | — | `we_doc.smart_doc.SmartDocAPI.add_page` | `AddPageResponse` | [添加页面](https://developer.work.weixin.qq.com/document/path/101620) |
| `we_doc.smart_doc.add_smart_sheet` | `POST /cgi-bin/wedoc/smartdoc/add_smartsheet` | 企业 | — | `we_doc.smart_doc.SmartDocAPI.add_smart_sheet` | `AddSmartSheetResponse` | [添加数据表](https://developer.work.weixin.qq.com/document/path/101629) |
| `we_doc.smart_doc.cancel_publish` | `POST /cgi-bin/wedoc/smartdoc/cancel_publish` | 企业 | — | `we_doc.smart_doc.SmartDocAPI.cancel_publish` | `StatusResponse` | [取消发布智能文档](https://developer.work.weixin.qq.com/document/path/101617) |
| `we_doc.smart_doc.delete_blocks` | `POST /cgi-bin/wedoc/smartdoc/delete_blocks` | 企业 | — | `we_doc.smart_doc.SmartDocAPI.delete_blocks` | `StatusResponse` | [删除内容块](https://developer.work.weixin.qq.com/document/path/101625) |
| `we_doc.smart_doc.delete_page` | `POST /cgi-bin/wedoc/smartdoc/delete_page` | 企业 | — | `we_doc.smart_doc.SmartDocAPI.delete_page` | `StatusResponse` | [删除页面](https://developer.work.weixin.qq.com/document/path/101622) |
| `we_doc.smart_doc.delete_smart_sheet` | `POST /cgi-bin/wedoc/smartdoc/delete_smartsheet` | 企业 | — | `we_doc.smart_doc.SmartDocAPI.delete_smart_sheet` | `StatusResponse` | [删除数据表](https://developer.work.weixin.qq.com/document/path/101630) |
| `we_doc.smart_doc.export_task` | `POST /cgi-bin/wedoc/smartdoc/export_task` | 企业 | — | `we_doc.smart_doc.SmartDocAPI.export_task` | `ExportTaskResponse` | [提交导出任务](https://developer.work.weixin.qq.com/document/path/101627) |
| `we_doc.smart_doc.get_block_list` | `POST /cgi-bin/wedoc/smartdoc/get_block_list` | 企业 | — | `we_doc.smart_doc.SmartDocAPI.get_block_list` | `GetBlockListResponse` | [获取内容块列表](https://developer.work.weixin.qq.com/document/path/101626) |
| `we_doc.smart_doc.get_export_result` | `POST /cgi-bin/wedoc/smartdoc/get_export_result` | 企业 | — | `we_doc.smart_doc.SmartDocAPI.get_export_result` | `GetExportResultResponse` | [查询任务结果](https://developer.work.weixin.qq.com/document/path/101627) |
| `we_doc.smart_doc.get_page_hierarchy` | `POST /cgi-bin/wedoc/smartdoc/get_page_hierarchy` | 企业 | — | `we_doc.smart_doc.SmartDocAPI.get_page_hierarchy` | `GetPageHierarchyResponse` | [获取页面结构](https://developer.work.weixin.qq.com/document/path/101619) |
| `we_doc.smart_doc.get_smart_sheet_info` | `POST /cgi-bin/wedoc/smartdoc/get_smartsheet_info` | 企业 | — | `we_doc.smart_doc.SmartDocAPI.get_smart_sheet_info` | `GetSmartSheetInfoResponse` | [获取数据源](https://developer.work.weixin.qq.com/document/path/101628) |
| `we_doc.smart_doc.publish` | `POST /cgi-bin/wedoc/smartdoc/publish` | 企业 | — | `we_doc.smart_doc.SmartDocAPI.publish` | `PublishResponse` | [发布智能文档](https://developer.work.weixin.qq.com/document/path/101616) |
| `we_doc.smart_doc.publish_setting` | `POST /cgi-bin/wedoc/smartdoc/publish_setting` | 企业 | — | `we_doc.smart_doc.SmartDocAPI.publish_setting` | `StatusResponse` | [修改发布页可查看范围](https://developer.work.weixin.qq.com/document/path/101618) |
| `we_doc.smart_doc.update_blocks` | `POST /cgi-bin/wedoc/smartdoc/update_blocks` | 企业 | — | `we_doc.smart_doc.SmartDocAPI.update_blocks` | `UpdateBlocksResponse` | [更新内容块](https://developer.work.weixin.qq.com/document/path/101624) |
| `we_doc.smart_doc.update_page` | `POST /cgi-bin/wedoc/smartdoc/update_page` | 企业 | — | `we_doc.smart_doc.SmartDocAPI.update_page` | `UpdatePageResponse` | [更新页面](https://developer.work.weixin.qq.com/document/path/101621) |
| `we_doc.smart_doc.update_smart_sheet` | `POST /cgi-bin/wedoc/smartdoc/update_smartsheet` | 企业 | — | `we_doc.smart_doc.SmartDocAPI.update_smart_sheet` | `UpdateSmartSheetResponse` | [更新数据表](https://developer.work.weixin.qq.com/document/path/101631) |
| `we_doc.smart_sheet.add_field_group` | `POST /cgi-bin/wedoc/smartsheet/add_field_group` | 企业 | — | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.add_field_group` | `AddFieldGroupResponse` | [添加编组](https://developer.work.weixin.qq.com/document/path/101100) |
| `we_doc.smart_sheet.add_fields` | `POST /cgi-bin/wedoc/smartsheet/add_fields` | 企业 | — | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.add_fields` | `AddFieldsResponse` | [添加字段](https://developer.work.weixin.qq.com/document/path/99904) |
| `we_doc.smart_sheet.add_records` | `POST /cgi-bin/wedoc/smartsheet/add_records` | 企业 | — | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.add_records` | `AddRecordsResponse` | [添加记录](https://developer.work.weixin.qq.com/document/path/99907) |
| `we_doc.smart_sheet.add_sheet` | `POST /cgi-bin/wedoc/smartsheet/add_sheet` | 企业 | — | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.add_sheet` | `AddSheetResponse` | [添加子表](https://developer.work.weixin.qq.com/document/path/99896) |
| `we_doc.smart_sheet.add_view` | `POST /cgi-bin/wedoc/smartsheet/add_view` | 企业 | — | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.add_view` | `AddViewResponse` | [添加视图](https://developer.work.weixin.qq.com/document/path/99900) |
| `we_doc.smart_sheet.content_priv.create_rule` | `POST /cgi-bin/wedoc/smartsheet/content_priv/create_rule` | 企业 | — | `we_doc.smart_sheet.content_priv.ContentPrivAPI.create_rule` | `CreateRuleResponse` | [新增智能表格指定成员额外权限](https://developer.work.weixin.qq.com/document/path/99935) |
| `we_doc.smart_sheet.content_priv.delete_rule` | `POST /cgi-bin/wedoc/smartsheet/content_priv/delete_rule` | 企业 | — | `we_doc.smart_sheet.content_priv.ContentPrivAPI.delete_rule` | `StatusResponse` | [删除智能表格指定成员额外权限](https://developer.work.weixin.qq.com/document/path/99935) |
| `we_doc.smart_sheet.content_priv.get_sheet_priv` | `POST /cgi-bin/wedoc/smartsheet/content_priv/get_sheet_priv` | 企业 | — | `we_doc.smart_sheet.content_priv.ContentPrivAPI.get_sheet_priv` | `GetSheetPrivResponse` | [查询智能表格子表权限](https://developer.work.weixin.qq.com/document/path/99935) |
| `we_doc.smart_sheet.content_priv.mod_rule_member` | `POST /cgi-bin/wedoc/smartsheet/content_priv/mod_rule_member` | 企业 | — | `we_doc.smart_sheet.content_priv.ContentPrivAPI.mod_rule_member` | `StatusResponse` | [更新智能表格指定成员额外权限](https://developer.work.weixin.qq.com/document/path/99935) |
| `we_doc.smart_sheet.content_priv.update_sheet_priv` | `POST /cgi-bin/wedoc/smartsheet/content_priv/update_sheet_priv` | 企业 | — | `we_doc.smart_sheet.content_priv.ContentPrivAPI.update_sheet_priv` | `StatusResponse` | [更新智能表格子表权限](https://developer.work.weixin.qq.com/document/path/99935) |
| `we_doc.smart_sheet.delete_field_groups` | `POST /cgi-bin/wedoc/smartsheet/delete_field_groups` | 企业 | — | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.delete_field_groups` | `StatusResponse` | [删除编组](https://developer.work.weixin.qq.com/document/path/101102) |
| `we_doc.smart_sheet.delete_fields` | `POST /cgi-bin/wedoc/smartsheet/delete_fields` | 企业 | — | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.delete_fields` | `StatusResponse` | [删除字段](https://developer.work.weixin.qq.com/document/path/99905) |
| `we_doc.smart_sheet.delete_records` | `POST /cgi-bin/wedoc/smartsheet/delete_records` | 企业 | — | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.delete_records` | `StatusResponse` | [删除记录](https://developer.work.weixin.qq.com/document/path/99908) |
| `we_doc.smart_sheet.delete_sheet` | `POST /cgi-bin/wedoc/smartsheet/delete_sheet` | 企业 | — | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.delete_sheet` | `StatusResponse` | [删除子表](https://developer.work.weixin.qq.com/document/path/99899) |
| `we_doc.smart_sheet.delete_views` | `POST /cgi-bin/wedoc/smartsheet/delete_views` | 企业 | — | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.delete_views` | `StatusResponse` | [删除视图](https://developer.work.weixin.qq.com/document/path/99901) |
| `we_doc.smart_sheet.get_field_groups` | `POST /cgi-bin/wedoc/smartsheet/get_field_groups` | 企业 | — | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.get_field_groups` | `GetFieldGroupsResponse` | [获取编组](https://developer.work.weixin.qq.com/document/path/101103) |
| `we_doc.smart_sheet.get_fields` | `POST /cgi-bin/wedoc/smartsheet/get_fields` | 企业 | — | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.get_fields` | `GetFieldsResponse` | [查询字段](https://developer.work.weixin.qq.com/document/path/101157) |
| `we_doc.smart_sheet.get_records` | `POST /cgi-bin/wedoc/smartsheet/get_records` | 企业 | — | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.get_records` | `GetRecordsResponse` | [查询记录](https://developer.work.weixin.qq.com/document/path/101158) |
| `we_doc.smart_sheet.get_sheet` | `POST /cgi-bin/wedoc/smartsheet/get_sheet` | 企业 | — | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.get_sheet` | `GetSheetResponse` | [查询子表](https://developer.work.weixin.qq.com/document/path/101154) |
| `we_doc.smart_sheet.get_views` | `POST /cgi-bin/wedoc/smartsheet/get_views` | 企业 | — | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.get_views` | `GetViewsResponse` | [查询视图](https://developer.work.weixin.qq.com/document/path/101155) |
| `we_doc.smart_sheet.group_chat.get` | `POST /cgi-bin/wedoc/smartsheet/groupchat/get` | 企业 | 代开发、第三方 | `we_doc.smart_sheet.group_chat.GroupChatAPI.get` | `GetResponse` | [获取群聊会话](https://developer.work.weixin.qq.com/document/path/101028) |
| `we_doc.smart_sheet.group_chat.list` | `POST /cgi-bin/wedoc/smartsheet/groupchat/list` | 企业 | 代开发、第三方 | `we_doc.smart_sheet.group_chat.GroupChatAPI.list` | `ListResponse` | [获取群聊列表](https://developer.work.weixin.qq.com/document/path/100989) |
| `we_doc.smart_sheet.group_chat.update` | `POST /cgi-bin/wedoc/smartsheet/groupchat/update` | 企业 | 代开发、第三方 | `we_doc.smart_sheet.group_chat.GroupChatAPI.update` | `StatusResponse` | [修改群聊会话](https://developer.work.weixin.qq.com/document/path/101029) |
| `we_doc.smart_sheet.update_field_group` | `POST /cgi-bin/wedoc/smartsheet/update_field_group` | 企业 | — | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.update_field_group` | `UpdateFieldGroupResponse` | [更新编组](https://developer.work.weixin.qq.com/document/path/101101) |
| `we_doc.smart_sheet.update_fields` | `POST /cgi-bin/wedoc/smartsheet/update_fields` | 企业 | — | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.update_fields` | `UpdateFieldsResponse` | [更新字段](https://developer.work.weixin.qq.com/document/path/99906) |
| `we_doc.smart_sheet.update_records` | `POST /cgi-bin/wedoc/smartsheet/update_records` | 企业 | — | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.update_records` | `UpdateRecordsResponse` | [更新记录](https://developer.work.weixin.qq.com/document/path/99909) |
| `we_doc.smart_sheet.update_sheet` | `POST /cgi-bin/wedoc/smartsheet/update_sheet` | 企业 | — | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.update_sheet` | `StatusResponse` | [更新子表](https://developer.work.weixin.qq.com/document/path/99898) |
| `we_doc.smart_sheet.update_view` | `POST /cgi-bin/wedoc/smartsheet/update_view` | 企业 | — | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.update_view` | `UpdateViewResponse` | [更新视图](https://developer.work.weixin.qq.com/document/path/99902) |
| `we_doc.smart_sheet.webhook` | `POST /cgi-bin/wedoc/smartsheet/webhook` | Webhook key | — | `we_doc.smart_sheet.smart_sheet.SmartSheetAPI.webhook` | `WebhookResponse` | [通过 Webhook 添加或更新智能表格记录](https://developer.work.weixin.qq.com/document/path/101240) |
| `we_doc.spreadsheet.batch_update` | `POST /cgi-bin/wedoc/spreadsheet/batch_update` | 企业 | — | `we_doc.spreadsheet.SpreadsheetAPI.batch_update` | `BatchUpdateResponse` | [编辑表格内容](https://developer.work.weixin.qq.com/document/path/101168) |
| `we_doc.spreadsheet.get_sheet_properties` | `POST /cgi-bin/wedoc/spreadsheet/get_sheet_properties` | 企业 | — | `we_doc.spreadsheet.SpreadsheetAPI.get_sheet_properties` | `GetSheetPropertiesResponse` | [获取表格行列信息](https://developer.work.weixin.qq.com/document/path/97711) |
| `we_doc.spreadsheet.get_sheet_range_data` | `POST /cgi-bin/wedoc/spreadsheet/get_sheet_range_data` | 企业 | — | `we_doc.spreadsheet.SpreadsheetAPI.get_sheet_range_data` | `GetSheetRangeDataResponse` | [获取表格数据](https://developer.work.weixin.qq.com/document/path/97661) |
| `we_doc.vip.batch_add` | `POST /cgi-bin/wedoc/vip/batch_add` | 企业 | 代开发、第三方 | `we_doc.vip.VipAPI.batch_add` | `BatchAddResponse` | [分配高级功能账号](https://developer.work.weixin.qq.com/document/path/99516) |
| `we_doc.vip.batch_del` | `POST /cgi-bin/wedoc/vip/batch_del` | 企业 | 代开发、第三方 | `we_doc.vip.VipAPI.batch_del` | `BatchDelResponse` | [取消高级功能账号](https://developer.work.weixin.qq.com/document/path/99517) |
| `we_doc.vip.list` | `POST /cgi-bin/wedoc/vip/list` | 企业 | 代开发、第三方 | `we_doc.vip.VipAPI.list` | `ListResponse` | [获取高级功能账号列表](https://developer.work.weixin.qq.com/document/path/99518) |

### we_drive

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `we_drive.file_acl_add` | `POST /cgi-bin/wedrive/file_acl_add` | 企业 | — | `we_drive.we_drive.WeDriveAPI.file_acl_add` | `StatusResponse` | [新增指定人](https://developer.work.weixin.qq.com/document/path/93039) |
| `we_drive.file_acl_del` | `POST /cgi-bin/wedrive/file_acl_del` | 企业 | — | `we_drive.we_drive.WeDriveAPI.file_acl_del` | `StatusResponse` | [删除指定人](https://developer.work.weixin.qq.com/document/path/93040) |
| `we_drive.file_create` | `POST /cgi-bin/wedrive/file_create` | 企业 | — | `we_drive.we_drive.WeDriveAPI.file_create` | `FileCreateResponse` | [新建文件/微文档](https://developer.work.weixin.qq.com/document/path/93034) |
| `we_drive.file_delete` | `POST /cgi-bin/wedrive/file_delete` | 企业 | — | `we_drive.we_drive.WeDriveAPI.file_delete` | `StatusResponse` | [删除文件](https://developer.work.weixin.qq.com/document/path/93037) |
| `we_drive.file_download` | `POST /cgi-bin/wedrive/file_download` | 企业 | — | `we_drive.we_drive.WeDriveAPI.file_download` | `FileDownloadResponse` | [下载文件](https://developer.work.weixin.qq.com/document/path/93033) |
| `we_drive.file_info` | `POST /cgi-bin/wedrive/file_info` | 企业 | — | `we_drive.we_drive.WeDriveAPI.file_info` | `FileInfoResponse` | [获取微盘文件信息](https://developer.work.weixin.qq.com/document/path/93038) |
| `we_drive.file_list` | `POST /cgi-bin/wedrive/file_list` | 企业 | — | `we_drive.we_drive.WeDriveAPI.file_list` | `FileListResponse` | [获取文件列表](https://developer.work.weixin.qq.com/document/path/93031) |
| `we_drive.file_move` | `POST /cgi-bin/wedrive/file_move` | 企业 | — | `we_drive.we_drive.WeDriveAPI.file_move` | `FileMoveResponse` | [移动文件](https://developer.work.weixin.qq.com/document/path/93036) |
| `we_drive.file_rename` | `POST /cgi-bin/wedrive/file_rename` | 企业 | — | `we_drive.we_drive.WeDriveAPI.file_rename` | `FileRenameResponse` | [重命名文件](https://developer.work.weixin.qq.com/document/path/93035) |
| `we_drive.file_secure_setting` | `POST /cgi-bin/wedrive/file_secure_setting` | 企业 | — | `we_drive.we_drive.WeDriveAPI.file_secure_setting` | `StatusResponse` | [修改文件安全设置](https://developer.work.weixin.qq.com/document/path/97892) |
| `we_drive.file_setting` | `POST /cgi-bin/wedrive/file_setting` | 企业 | — | `we_drive.we_drive.WeDriveAPI.file_setting` | `StatusResponse` | [设置微盘文件的分享权限](https://developer.work.weixin.qq.com/document/path/93041) |
| `we_drive.file_share` | `POST /cgi-bin/wedrive/file_share` | 企业 | — | `we_drive.we_drive.WeDriveAPI.file_share` | `FileShareResponse` | [获取分享链接](https://developer.work.weixin.qq.com/document/path/93042) |
| `we_drive.file_upload` | `POST /cgi-bin/wedrive/file_upload` | 企业 | — | `we_drive.we_drive.WeDriveAPI.file_upload` | `FileUploadResponse` | [上传文件](https://developer.work.weixin.qq.com/document/path/93032) |
| `we_drive.file_upload_finish` | `POST /cgi-bin/wedrive/file_upload_finish` | 企业 | — | `we_drive.we_drive.WeDriveAPI.file_upload_finish` | `FileUploadFinishResponse` | [分块上传完成](https://developer.work.weixin.qq.com/document/path/98004) |
| `we_drive.file_upload_init` | `POST /cgi-bin/wedrive/file_upload_init` | 企业 | — | `we_drive.we_drive.WeDriveAPI.file_upload_init` | `FileUploadInitResponse` | [分块上传初始化](https://developer.work.weixin.qq.com/document/path/98004) |
| `we_drive.file_upload_part` | `POST /cgi-bin/wedrive/file_upload_part` | 企业 | — | `we_drive.we_drive.WeDriveAPI.file_upload_part` | `StatusResponse` | [分块上传文件](https://developer.work.weixin.qq.com/document/path/98004) |
| `we_drive.get_file_permission` | `POST /cgi-bin/wedrive/get_file_permission` | 企业 | — | `we_drive.we_drive.WeDriveAPI.get_file_permission` | `GetFilePermissionResponse` | [获取文件权限信息](https://developer.work.weixin.qq.com/document/path/97891) |
| `we_drive.mng_capacity` | `POST /cgi-bin/wedrive/mng_capacity` | 企业 | — | `we_drive.we_drive.WeDriveAPI.mng_capacity` | `MngCapacityResponse` | [获取盘容量信息](https://developer.work.weixin.qq.com/document/path/95856) |
| `we_drive.mng_pro_info` | `POST /cgi-bin/wedrive/mng_pro_info` | 企业 | — | `we_drive.we_drive.WeDriveAPI.mng_pro_info` | `MngProInfoResponse` | [获取盘专业版信息](https://developer.work.weixin.qq.com/document/path/95856) |
| `we_drive.new_space_info` | `POST /cgi-bin/wedrive/new_space_info` | 企业 | — | `we_drive.we_drive.WeDriveAPI.new_space_info` | `NewSpaceInfoResponse` | [获取空间信息](https://developer.work.weixin.qq.com/document/path/97878) |
| `we_drive.space_acl_add` | `POST /cgi-bin/wedrive/space_acl_add` | 企业 | — | `we_drive.we_drive.WeDriveAPI.space_acl_add` | `StatusResponse` | [添加成员/部门](https://developer.work.weixin.qq.com/document/path/93027) |
| `we_drive.space_acl_del` | `POST /cgi-bin/wedrive/space_acl_del` | 企业 | — | `we_drive.we_drive.WeDriveAPI.space_acl_del` | `StatusResponse` | [移除成员/部门](https://developer.work.weixin.qq.com/document/path/93028) |
| `we_drive.space_create` | `POST /cgi-bin/wedrive/space_create` | 企业 | — | `we_drive.we_drive.WeDriveAPI.space_create` | `SpaceCreateResponse` | [新建空间](https://developer.work.weixin.qq.com/document/path/93023) |
| `we_drive.space_dismiss` | `POST /cgi-bin/wedrive/space_dismiss` | 企业 | — | `we_drive.we_drive.WeDriveAPI.space_dismiss` | `StatusResponse` | [解散空间](https://developer.work.weixin.qq.com/document/path/93025) |
| `we_drive.space_info` | `POST /cgi-bin/wedrive/space_info` | 企业 | — | `we_drive.we_drive.WeDriveAPI.space_info` | `SpaceInfoResponse` | [获取空间信息](https://developer.work.weixin.qq.com/document/path/93026) |
| `we_drive.space_rename` | `POST /cgi-bin/wedrive/space_rename` | 企业 | — | `we_drive.we_drive.WeDriveAPI.space_rename` | `StatusResponse` | [重命名空间](https://developer.work.weixin.qq.com/document/path/93024) |
| `we_drive.space_setting` | `POST /cgi-bin/wedrive/space_setting` | 企业 | — | `we_drive.we_drive.WeDriveAPI.space_setting` | `StatusResponse` | [修改微盘空间权限](https://developer.work.weixin.qq.com/document/path/93029) |
| `we_drive.space_share` | `POST /cgi-bin/wedrive/space_share` | 企业 | — | `we_drive.we_drive.WeDriveAPI.space_share` | `SpaceShareResponse` | [获取邀请链接](https://developer.work.weixin.qq.com/document/path/93030) |
| `we_drive.vip.batch_add` | `POST /cgi-bin/wedrive/vip/batch_add` | 企业 | 代开发、第三方 | `we_drive.vip.VipAPI.batch_add` | `BatchAddResponse` | [分配高级功能账号](https://developer.work.weixin.qq.com/document/path/99512) |
| `we_drive.vip.batch_del` | `POST /cgi-bin/wedrive/vip/batch_del` | 企业 | 代开发、第三方 | `we_drive.vip.VipAPI.batch_del` | `BatchDelResponse` | [取消高级功能账号](https://developer.work.weixin.qq.com/document/path/99513) |
| `we_drive.vip.list` | `POST /cgi-bin/wedrive/vip/list` | 企业 | 代开发、第三方 | `we_drive.vip.VipAPI.list` | `ListResponse` | [获取高级功能账号列表](https://developer.work.weixin.qq.com/document/path/99514) |

### doc_data

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `doc_data.get_auth_info` | `POST /cgi-bin/docdata/get_auth_info` | 企业 | 自建、代开发 | `doc_data.DocDataAPI.get_auth_info` | `GetAuthInfoResponse` | [获取文件内容存档授权信息](https://developer.work.weixin.qq.com/document/path/101488) |
| `doc_data.get_auth_user_list` | `POST /cgi-bin/docdata/get_auth_user_list` | 企业 | — | `doc_data.DocDataAPI.get_auth_user_list` | `GetAuthUserListResponse` | [获取文件内容存档授权成员列表](https://developer.work.weixin.qq.com/document/path/101873) |

### meeting

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `meeting.advanced_layout.add` | `POST /cgi-bin/meeting/advanced_layout/add` | 企业 | — | `meeting.advanced_layout.AdvancedLayoutAPI.add` | `AddResponse` | [添加会议高级布局](https://developer.work.weixin.qq.com/document/path/98861) |
| `meeting.advanced_layout.apply` | `POST /cgi-bin/meeting/advanced_layout/apply` | 企业 | — | `meeting.advanced_layout.AdvancedLayoutAPI.apply` | `StatusResponse` | [设置高级布局](https://developer.work.weixin.qq.com/document/path/98869) |
| `meeting.advanced_layout.batch_delete` | `POST /cgi-bin/meeting/advanced_layout/batch_delete` | 企业 | — | `meeting.advanced_layout.AdvancedLayoutAPI.batch_delete` | `StatusResponse` | [批量删除布局](https://developer.work.weixin.qq.com/document/path/98866) |
| `meeting.advanced_layout.get_user_layout` | `POST /cgi-bin/meeting/advanced_layout/get_user_layout` | 企业 | — | `meeting.advanced_layout.AdvancedLayoutAPI.get_user_layout` | `GetUserLayoutResponse` | [获取用户布局](https://developer.work.weixin.qq.com/document/path/98865) |
| `meeting.advanced_layout.list` | `POST /cgi-bin/meeting/advanced_layout/list` | 企业 | — | `meeting.advanced_layout.AdvancedLayoutAPI.list` | `ListResponse` | [获取会议布局列表](https://developer.work.weixin.qq.com/document/path/98862) |
| `meeting.advanced_layout.update` | `POST /cgi-bin/meeting/advanced_layout/update` | 企业 | — | `meeting.advanced_layout.AdvancedLayoutAPI.update` | `StatusResponse` | [修改会议高级布局](https://developer.work.weixin.qq.com/document/path/98868) |
| `meeting.cancel` | `POST /cgi-bin/meeting/cancel` | 企业 | — | `meeting.meeting.MeetingAPI.cancel` | `StatusResponse` | [取消预约会议](https://developer.work.weixin.qq.com/document/path/99048) |
| `meeting.check_device_in_meeting` | `POST /cgi-bin/meeting/check_device_in_meeting` | 企业 | 代开发、第三方 | `meeting.meeting.MeetingAPI.check_device_in_meeting` | `CheckDeviceInMeetingResponse` | [获取成员设备是否入会](https://developer.work.weixin.qq.com/document/path/98165) |
| `meeting.create` | `POST /cgi-bin/meeting/create` | 企业 | — | `meeting.meeting.MeetingAPI.create` | `CreateResponse` | [创建预约会议](https://developer.work.weixin.qq.com/document/path/99104) |
| `meeting.create_customer_short_url` | `POST /cgi-bin/meeting/create_customer_short_url` | 企业 | 代开发、第三方 | `meeting.meeting.MeetingAPI.create_customer_short_url` | `CreateCustomerShortUrlResponse` | [创建用户专属参会链接](https://developer.work.weixin.qq.com/document/path/98818) |
| `meeting.enroll.approve` | `POST /cgi-bin/meeting/enroll/approve` | 企业 | 代开发、第三方 | `meeting.enroll.EnrollAPI.approve` | `ApproveResponse` | [审批会议报名信息](https://developer.work.weixin.qq.com/document/path/98807) |
| `meeting.enroll.delete` | `POST /cgi-bin/meeting/enroll/delete` | 企业 | 代开发、第三方 | `meeting.enroll.EnrollAPI.delete` | `DeleteResponse` | [删除会议报名信息](https://developer.work.weixin.qq.com/document/path/98817) |
| `meeting.enroll.get_config` | `POST /cgi-bin/meeting/enroll/get_config` | 企业 | 代开发、第三方 | `meeting.enroll.EnrollAPI.get_config` | `GetConfigResponse` | [获取会议报名配置](https://developer.work.weixin.qq.com/document/path/98800) |
| `meeting.enroll.import_` | `POST /cgi-bin/meeting/enroll/import` | 企业 | 代开发、第三方 | `meeting.enroll.EnrollAPI.import_` | `ImportResponse` | [导入会议报名信息](https://developer.work.weixin.qq.com/document/path/98816) |
| `meeting.enroll.list` | `POST /cgi-bin/meeting/enroll/list` | 企业 | 代开发、第三方 | `meeting.enroll.EnrollAPI.list` | `ListResponse` | [获取会议报名信息](https://developer.work.weixin.qq.com/document/path/98810) |
| `meeting.enroll.query_by_tmp_open_id` | `POST /cgi-bin/meeting/enroll/query_by_tmp_openid` | 企业 | 代开发、第三方 | `meeting.enroll.EnrollAPI.query_by_tmp_open_id` | `QueryByTmpOpenIdResponse` | [获取会议成员报名 ID](https://developer.work.weixin.qq.com/document/path/98794) |
| `meeting.enroll.set_config` | `POST /cgi-bin/meeting/enroll/set_config` | 企业 | 代开发、第三方 | `meeting.enroll.EnrollAPI.set_config` | `SetConfigResponse` | [修改会议报名配置](https://developer.work.weixin.qq.com/document/path/98797) |
| `meeting.get_attendee_list` | `POST /cgi-bin/meeting/get_attendee_list` | 企业 | 代开发、第三方 | `meeting.meeting.MeetingAPI.get_attendee_list` | `GetAttendeeListResponse` | [获取已参会成员列表](https://developer.work.weixin.qq.com/document/path/98156) |
| `meeting.get_customer_short_url` | `POST /cgi-bin/meeting/get_customer_short_url` | 企业 | 代开发、第三方 | `meeting.meeting.MeetingAPI.get_customer_short_url` | `GetCustomerShortUrlResponse` | [获取用户专属参会链接](https://developer.work.weixin.qq.com/document/path/98819) |
| `meeting.get_guests` | `POST /cgi-bin/meeting/get_guests` | 企业 | 代开发、第三方 | `meeting.meeting.MeetingAPI.get_guests` | `GetGuestsResponse` | [获取会议嘉宾列表](https://developer.work.weixin.qq.com/document/path/99039) |
| `meeting.get_info` | `POST /cgi-bin/meeting/get_info` | 企业 | — | `meeting.meeting.MeetingAPI.get_info` | `GetInfoResponse` | [获取会议详情](https://developer.work.weixin.qq.com/document/path/99049) |
| `meeting.get_invitees` | `POST /cgi-bin/meeting/get_invitees` | 企业 | 代开发、第三方 | `meeting.meeting.MeetingAPI.get_invitees` | `GetInviteesResponse` | [获取会议受邀成员列表](https://developer.work.weixin.qq.com/document/path/98160) |
| `meeting.get_quality` | `POST /cgi-bin/meeting/get_quality` | 企业 | 代开发、第三方 | `meeting.meeting.MeetingAPI.get_quality` | `GetQualityResponse` | [获取会议健康度](https://developer.work.weixin.qq.com/document/path/98821) |
| `meeting.get_real_time_attendee_list` | `POST /cgi-bin/meeting/get_realtime_attendee_list` | 企业 | 代开发、第三方 | `meeting.meeting.MeetingAPI.get_real_time_attendee_list` | `GetRealTimeAttendeeListResponse` | [获取实时会中成员列表](https://developer.work.weixin.qq.com/document/path/98157) |
| `meeting.get_user_meeting_id` | `POST /cgi-bin/meeting/get_user_meetingid` | 企业 | — | `meeting.meeting.MeetingAPI.get_user_meeting_id` | `GetUserMeetingIdResponse` | [获取成员会议ID列表](https://developer.work.weixin.qq.com/document/path/99050) |
| `meeting.layout.add` | `POST /cgi-bin/meeting/layout/add` | 企业 | — | `meeting.layout.LayoutAPI.add` | `AddResponse` | [添加会议基础布局](https://developer.work.weixin.qq.com/document/path/98845) |
| `meeting.layout.add_background` | `POST /cgi-bin/meeting/layout/add_background` | 企业 | — | `meeting.layout.LayoutAPI.add_background` | `AddBackgroundResponse` | [添加会议背景](https://developer.work.weixin.qq.com/document/path/98851) |
| `meeting.layout.batch_delete_background` | `POST /cgi-bin/meeting/layout/batch_delete_background` | 企业 | — | `meeting.layout.LayoutAPI.batch_delete_background` | `StatusResponse` | [批量删除会议背景](https://developer.work.weixin.qq.com/document/path/98854) |
| `meeting.layout.delete_background` | `POST /cgi-bin/meeting/layout/delete_background` | 企业 | — | `meeting.layout.LayoutAPI.delete_background` | `StatusResponse` | [删除会议背景](https://developer.work.weixin.qq.com/document/path/98853) |
| `meeting.layout.list_background` | `POST /cgi-bin/meeting/layout/list_background` | 企业 | — | `meeting.layout.LayoutAPI.list_background` | `ListBackgroundResponse` | [获取会议背景列表](https://developer.work.weixin.qq.com/document/path/98856) |
| `meeting.layout.list_template` | `GET /cgi-bin/meeting/layout/list_template` | 企业 | — | `meeting.layout.LayoutAPI.list_template` | `ListTemplateResponse` | [获取布局模板列表](https://developer.work.weixin.qq.com/document/path/98844) |
| `meeting.layout.set_default` | `POST /cgi-bin/meeting/layout/set_default` | 企业 | — | `meeting.layout.LayoutAPI.set_default` | `StatusResponse` | [设置会议默认布局](https://developer.work.weixin.qq.com/document/path/98847) |
| `meeting.layout.set_default_background` | `POST /cgi-bin/meeting/layout/set_default_background` | 企业 | — | `meeting.layout.LayoutAPI.set_default_background` | `StatusResponse` | [设置会议默认背景](https://developer.work.weixin.qq.com/document/path/98852) |
| `meeting.layout.update` | `POST /cgi-bin/meeting/layout/update` | 企业 | — | `meeting.layout.LayoutAPI.update` | `StatusResponse` | [修改会议基础布局](https://developer.work.weixin.qq.com/document/path/98846) |
| `meeting.mra.hang_up` | `POST /cgi-bin/meeting/mra/hangup` | 企业 | 代开发、第三方 | `meeting.mra.MraAPI.hang_up` | `StatusResponse` | [挂断 MRA 呼叫](https://developer.work.weixin.qq.com/document/path/98789) |
| `meeting.mra.query_status` | `POST /cgi-bin/meeting/mra/query_status` | 企业 | 代开发、第三方 | `meeting.mra.MraAPI.query_status` | `QueryStatusResponse` | [获取 MRA 状态信息](https://developer.work.weixin.qq.com/document/path/98786) |
| `meeting.mra.set_default_layout` | `POST /cgi-bin/meeting/mra/set_default_layout` | 企业 | 代开发、第三方 | `meeting.mra.MraAPI.set_default_layout` | `StatusResponse` | [切换 MRA 默认布局](https://developer.work.weixin.qq.com/document/path/98787) |
| `meeting.mra.set_raise_hand` | `POST /cgi-bin/meeting/mra/set_raise_hand` | 企业 | 代开发、第三方 | `meeting.mra.MraAPI.set_raise_hand` | `StatusResponse` | [设置 MRA 举手或手放下](https://developer.work.weixin.qq.com/document/path/98788) |
| `meeting.phone.call_out` | `POST /cgi-bin/meeting/phone/callout` | 企业 | 代开发、第三方 | `meeting.phone.PhoneAPI.call_out` | `CallOutResponse` | [批量外呼](https://developer.work.weixin.qq.com/document/path/98823) |
| `meeting.phone.get_call_out_status` | `POST /cgi-bin/meeting/phone/get_callout_status` | 企业 | 代开发、第三方 | `meeting.phone.PhoneAPI.get_call_out_status` | `GetCallOutStatusResponse` | [获取会议的外呼状态](https://developer.work.weixin.qq.com/document/path/98824) |
| `meeting.phone.get_tmp_open_id` | `POST /cgi-bin/meeting/phone/get_tmp_openid` | 企业 | 代开发、第三方 | `meeting.phone.PhoneAPI.get_tmp_open_id` | `GetTmpOpenIdResponse` | [获取电话入会的成员ID](https://developer.work.weixin.qq.com/document/path/98825) |
| `meeting.poll.create_theme` | `POST /cgi-bin/meeting/poll/create_theme` | 企业 | — | `meeting.poll.PollAPI.create_theme` | `CreateThemeResponse` | [创建会议投票主题](https://developer.work.weixin.qq.com/document/path/98834) |
| `meeting.poll.delete` | `POST /cgi-bin/meeting/poll/delete` | 企业 | — | `meeting.poll.PollAPI.delete` | `StatusResponse` | [删除会议投票](https://developer.work.weixin.qq.com/document/path/98839) |
| `meeting.poll.finish` | `POST /cgi-bin/meeting/poll/finish` | 企业 | — | `meeting.poll.PollAPI.finish` | `StatusResponse` | [结束会议投票](https://developer.work.weixin.qq.com/document/path/98841) |
| `meeting.poll.get_poll_detail` | `POST /cgi-bin/meeting/poll/get_poll_detail` | 企业 | — | `meeting.poll.PollAPI.get_poll_detail` | `GetPollDetailResponse` | [获取会议投票详情](https://developer.work.weixin.qq.com/document/path/98838) |
| `meeting.poll.get_poll_list` | `POST /cgi-bin/meeting/poll/get_poll_list` | 企业 | — | `meeting.poll.PollAPI.get_poll_list` | `GetPollListResponse` | [获取会议投票列表](https://developer.work.weixin.qq.com/document/path/98836) |
| `meeting.poll.get_theme_info` | `POST /cgi-bin/meeting/poll/get_theme_info` | 企业 | — | `meeting.poll.PollAPI.get_theme_info` | `GetThemeInfoResponse` | [获取会议投票主题信息](https://developer.work.weixin.qq.com/document/path/98837) |
| `meeting.poll.start` | `POST /cgi-bin/meeting/poll/start` | 企业 | — | `meeting.poll.PollAPI.start` | `StartResponse` | [发起会议投票](https://developer.work.weixin.qq.com/document/path/98840) |
| `meeting.poll.update_theme` | `POST /cgi-bin/meeting/poll/update_theme` | 企业 | — | `meeting.poll.PollAPI.update_theme` | `StatusResponse` | [修改会议投票主题](https://developer.work.weixin.qq.com/document/path/98835) |
| `meeting.real_control.close_screen_share` | `POST /cgi-bin/meeting/realcontrol/close_screen_share` | 企业 | 代开发、第三方 | `meeting.real_control.RealControlAPI.close_screen_share` | `StatusResponse` | [关闭成员屏幕共享](https://developer.work.weixin.qq.com/document/path/98185) |
| `meeting.real_control.dismiss` | `POST /cgi-bin/meeting/realcontrol/dismiss` | 企业 | 代开发、第三方 | `meeting.real_control.RealControlAPI.dismiss` | `StatusResponse` | [结束会议](https://developer.work.weixin.qq.com/document/path/98187) |
| `meeting.real_control.kick_out_users` | `POST /cgi-bin/meeting/realcontrol/kickout_users` | 企业 | 代开发、第三方 | `meeting.real_control.RealControlAPI.kick_out_users` | `StatusResponse` | [移出成员](https://developer.work.weixin.qq.com/document/path/98181) |
| `meeting.real_control.manage_waiting_room_users` | `POST /cgi-bin/meeting/realcontrol/manage_waiting_room_users` | 企业 | 代开发、第三方 | `meeting.real_control.RealControlAPI.manage_waiting_room_users` | `StatusResponse` | [管理等候室成员](https://developer.work.weixin.qq.com/document/path/98186) |
| `meeting.real_control.mute_user` | `POST /cgi-bin/meeting/realcontrol/mute_user` | 企业 | 代开发、第三方 | `meeting.real_control.RealControlAPI.mute_user` | `StatusResponse` | [静音成员](https://developer.work.weixin.qq.com/document/path/98184) |
| `meeting.real_control.set` | `POST /cgi-bin/meeting/realcontrol/set` | 企业 | 代开发、第三方 | `meeting.real_control.RealControlAPI.set` | `StatusResponse` | [管理会中设置](https://developer.work.weixin.qq.com/document/path/98175) |
| `meeting.real_control.set_co_host` | `POST /cgi-bin/meeting/realcontrol/set_cohost` | 企业 | 代开发、第三方 | `meeting.real_control.RealControlAPI.set_co_host` | `StatusResponse` | [管理联席主持人](https://developer.work.weixin.qq.com/document/path/98180) |
| `meeting.real_control.set_nicknames` | `POST /cgi-bin/meeting/realcontrol/set_nicknames` | 企业 | 代开发、第三方 | `meeting.real_control.RealControlAPI.set_nicknames` | `StatusResponse` | [修改成员在会中显示的昵称](https://developer.work.weixin.qq.com/document/path/98188) |
| `meeting.real_control.switch_user_video` | `POST /cgi-bin/meeting/realcontrol/switch_user_video` | 企业 | 代开发、第三方 | `meeting.real_control.RealControlAPI.switch_user_video` | `StatusResponse` | [关闭或开启成员视频](https://developer.work.weixin.qq.com/document/path/98189) |
| `meeting.record.delete` | `POST /cgi-bin/meeting/record/delete` | 企业 | 代开发、第三方 | `meeting.record.record.RecordAPI.delete` | `StatusResponse` | [删除会议录制](https://developer.work.weixin.qq.com/document/path/98206) |
| `meeting.record.delete_file` | `POST /cgi-bin/meeting/record/delete_file` | 企业 | 代开发、第三方 | `meeting.record.record.RecordAPI.delete_file` | `StatusResponse` | [删除单个录制文件](https://developer.work.weixin.qq.com/document/path/98207) |
| `meeting.record.get_file` | `POST /cgi-bin/meeting/record/get_file` | 企业 | 代开发、第三方 | `meeting.record.record.RecordAPI.get_file` | `GetFileResponse` | [获取单个录制文件详情](https://developer.work.weixin.qq.com/document/path/98205) |
| `meeting.record.get_file_list` | `POST /cgi-bin/meeting/record/get_file_list` | 企业 | 代开发、第三方 | `meeting.record.record.RecordAPI.get_file_list` | `GetFileListResponse` | [获取会议录制地址](https://developer.work.weixin.qq.com/document/path/98196) |
| `meeting.record.get_statistics` | `POST /cgi-bin/meeting/record/get_statistics` | 企业 | 代开发、第三方 | `meeting.record.record.RecordAPI.get_statistics` | `GetStatisticsResponse` | [获取录制文件访问统计](https://developer.work.weixin.qq.com/document/path/98209) |
| `meeting.record.list` | `POST /cgi-bin/meeting/record/list` | 企业 | 代开发、第三方 | `meeting.record.record.RecordAPI.list` | `ListResponse` | [获取会议录制列表](https://developer.work.weixin.qq.com/document/path/98192) |
| `meeting.record.transcript.get_detail` | `POST /cgi-bin/meeting/record/transcript/get_detail` | 企业 | 代开发、第三方 | `meeting.record.transcript.TranscriptAPI.get_detail` | `GetDetailResponse` | [获取录制转写详情](https://developer.work.weixin.qq.com/document/path/98211) |
| `meeting.record.transcript.get_paragraph_list` | `POST /cgi-bin/meeting/record/transcript/get_paragraph_list` | 企业 | 代开发、第三方 | `meeting.record.transcript.TranscriptAPI.get_paragraph_list` | `GetParagraphListResponse` | [获取录制转写段落信息](https://developer.work.weixin.qq.com/document/path/98212) |
| `meeting.record.transcript.search` | `POST /cgi-bin/meeting/record/transcript/search` | 企业 | 代开发、第三方 | `meeting.record.transcript.TranscriptAPI.search` | `SearchResponse` | [获取录制转写搜索结果](https://developer.work.weixin.qq.com/document/path/98213) |
| `meeting.record.update_sharing_config` | `POST /cgi-bin/meeting/record/update_sharing_config` | 企业 | 代开发、第三方 | `meeting.record.record.RecordAPI.update_sharing_config` | `StatusResponse` | [修改会议录制共享设置](https://developer.work.weixin.qq.com/document/path/98208) |
| `meeting.rooms.book` | `POST /cgi-bin/meeting/rooms/book` | 企业 | 代开发、第三方 | `meeting.rooms.RoomsAPI.book` | `BookResponse` | [预定Rooms会议室](https://developer.work.weixin.qq.com/document/path/98791) |
| `meeting.rooms.call` | `POST /cgi-bin/meeting/rooms/call` | 企业 | 代开发、第三方 | `meeting.rooms.RoomsAPI.call` | `CallResponse` | [呼叫Rooms会议室](https://developer.work.weixin.qq.com/document/path/98804) |
| `meeting.rooms.cancel_call` | `POST /cgi-bin/meeting/rooms/cancel_call` | 企业 | — | `meeting.rooms.RoomsAPI.cancel_call` | `StatusResponse` | [取消呼叫Rooms会议室](https://developer.work.weixin.qq.com/document/path/98805) |
| `meeting.rooms.get_config` | `POST /cgi-bin/meeting/rooms/get_config` | 企业 | — | `meeting.rooms.RoomsAPI.get_config` | `GetConfigResponse` | [获取Rooms会议室配置项](https://developer.work.weixin.qq.com/document/path/98802) |
| `meeting.rooms.get_info` | `POST /cgi-bin/meeting/rooms/get_info` | 企业 | 代开发、第三方 | `meeting.rooms.RoomsAPI.get_info` | `GetInfoResponse` | [获取Rooms会议室详情](https://developer.work.weixin.qq.com/document/path/98793) |
| `meeting.rooms.get_inventory` | `POST /cgi-bin/meeting/rooms/get_inventory` | 企业 | — | `meeting.rooms.RoomsAPI.get_inventory` | `GetInventoryResponse` | [获取Rooms会议室资源](https://developer.work.weixin.qq.com/document/path/98809) |
| `meeting.rooms.get_response_status` | `POST /cgi-bin/meeting/rooms/get_response_status` | 企业 | — | `meeting.rooms.RoomsAPI.get_response_status` | `GetResponseStatusResponse` | [获取Rooms会议室应答状态](https://developer.work.weixin.qq.com/document/path/98806) |
| `meeting.rooms.list` | `POST /cgi-bin/meeting/rooms/list` | 企业 | 代开发、第三方 | `meeting.rooms.RoomsAPI.list` | `ListResponse` | [获取Rooms会议室列表](https://developer.work.weixin.qq.com/document/path/98795) |
| `meeting.rooms.list_controllers` | `POST /cgi-bin/meeting/rooms/list_controllers` | 企业 | 代开发、第三方 | `meeting.rooms.RoomsAPI.list_controllers` | `ListControllersResponse` | [获取控制器列表](https://developer.work.weixin.qq.com/document/path/98799) |
| `meeting.rooms.list_devices` | `POST /cgi-bin/meeting/rooms/list_devices` | 企业 | 代开发、第三方 | `meeting.rooms.RoomsAPI.list_devices` | `ListDevicesResponse` | [获取设备列表](https://developer.work.weixin.qq.com/document/path/98798) |
| `meeting.rooms.list_meetings` | `POST /cgi-bin/meeting/rooms/list_meetings` | 企业 | 代开发、第三方 | `meeting.rooms.RoomsAPI.list_meetings` | `ListMeetingsResponse` | [获取Rooms会议室下的会议列表](https://developer.work.weixin.qq.com/document/path/98796) |
| `meeting.rooms.release` | `POST /cgi-bin/meeting/rooms/release` | 企业 | 代开发、第三方 | `meeting.rooms.RoomsAPI.release` | `StatusResponse` | [释放Rooms会议室](https://developer.work.weixin.qq.com/document/path/98792) |
| `meeting.set_guests` | `POST /cgi-bin/meeting/set_guests` | 企业 | 代开发、第三方 | `meeting.meeting.MeetingAPI.set_guests` | `StatusResponse` | [更新会议嘉宾列表](https://developer.work.weixin.qq.com/document/path/99040) |
| `meeting.set_invitees` | `POST /cgi-bin/meeting/set_invitees` | 企业 | 代开发、第三方 | `meeting.meeting.MeetingAPI.set_invitees` | `StatusResponse` | [更新会议受邀成员列表](https://developer.work.weixin.qq.com/document/path/98162) |
| `meeting.statistics.get_start_list` | `POST /cgi-bin/meeting/statistics/get_start_list` | 企业 | — | `meeting.statistics.StatisticsAPI.get_start_list` | `GetStartListResponse` | [获取会议发起记录](https://developer.work.weixin.qq.com/document/path/99651) |
| `meeting.update` | `POST /cgi-bin/meeting/update` | 企业 | — | `meeting.meeting.MeetingAPI.update` | `UpdateResponse` | [修改预约会议](https://developer.work.weixin.qq.com/document/path/99047) |
| `meeting.vip.batch_add_job_result` | `POST /cgi-bin/meeting/vip/batch_add_job_result` | 企业 | 代开发、第三方 | `meeting.vip.VipAPI.batch_add_job_result` | `BatchAddJobResultResponse` | [查询分配高级功能账号结果](https://developer.work.weixin.qq.com/document/path/99508) |
| `meeting.vip.batch_del_job_result` | `POST /cgi-bin/meeting/vip/batch_del_job_result` | 企业 | 代开发、第三方 | `meeting.vip.VipAPI.batch_del_job_result` | `BatchDelJobResultResponse` | [查询取消高级功能账号结果](https://developer.work.weixin.qq.com/document/path/99509) |
| `meeting.vip.list` | `POST /cgi-bin/meeting/vip/list` | 企业 | 代开发、第三方 | `meeting.vip.VipAPI.list` | `ListResponse` | [获取高级功能账号列表](https://developer.work.weixin.qq.com/document/path/99510) |
| `meeting.vip.submit_batch_add_job` | `POST /cgi-bin/meeting/vip/submit_batch_add_job` | 企业 | 代开发、第三方 | `meeting.vip.VipAPI.submit_batch_add_job` | `SubmitBatchAddJobResponse` | [分配高级功能账号](https://developer.work.weixin.qq.com/document/path/99508) |
| `meeting.vip.submit_batch_del_job` | `POST /cgi-bin/meeting/vip/submit_batch_del_job` | 企业 | 代开发、第三方 | `meeting.vip.VipAPI.submit_batch_del_job` | `SubmitBatchDelJobResponse` | [取消高级功能账号](https://developer.work.weixin.qq.com/document/path/99509) |
| `meeting.waiting_room.get_current_user_list` | `POST /cgi-bin/meeting/waitingroom/get_current_user_list` | 企业 | 代开发、第三方 | `meeting.waiting_room.WaitingRoomAPI.get_current_user_list` | `GetCurrentUserListResponse` | [获取实时等候室成员列表](https://developer.work.weixin.qq.com/document/path/98163) |
| `meeting.waiting_room.get_user_list` | `POST /cgi-bin/meeting/waitingroom/get_user_list` | 企业 | 代开发、第三方 | `meeting.waiting_room.WaitingRoomAPI.get_user_list` | `GetUserListResponse` | [获取等候室成员记录](https://developer.work.weixin.qq.com/document/path/98164) |
| `meeting.webinar.cancel` | `POST /cgi-bin/meeting/webinar/cancel` | 企业 | 代开发、第三方 | `meeting.webinar.webinar.WebinarAPI.cancel` | `StatusResponse` | [取消网络研讨会](https://developer.work.weixin.qq.com/document/path/98870) |
| `meeting.webinar.create` | `POST /cgi-bin/meeting/webinar/create` | 企业 | 代开发、第三方 | `meeting.webinar.webinar.WebinarAPI.create` | `CreateResponse` | [创建网络研讨会](https://developer.work.weixin.qq.com/document/path/98842) |
| `meeting.webinar.enroll.approve` | `POST /cgi-bin/meeting/webinar/enroll/approve` | 企业 | 代开发、第三方 | `meeting.webinar.enroll.EnrollAPI.approve` | `ApproveResponse` | [审批网络研讨会报名信息](https://developer.work.weixin.qq.com/document/path/98877) |
| `meeting.webinar.enroll.delete` | `POST /cgi-bin/meeting/webinar/enroll/delete` | 企业 | 代开发、第三方 | `meeting.webinar.enroll.EnrollAPI.delete` | `DeleteResponse` | [删除网络研讨会报名信息](https://developer.work.weixin.qq.com/document/path/98881) |
| `meeting.webinar.enroll.get_config` | `POST /cgi-bin/meeting/webinar/enroll/get_config` | 企业 | 代开发、第三方 | `meeting.webinar.enroll.EnrollAPI.get_config` | `GetConfigResponse` | [获取网络研讨会报名配置](https://developer.work.weixin.qq.com/document/path/98874) |
| `meeting.webinar.enroll.import_` | `POST /cgi-bin/meeting/webinar/enroll/import` | 企业 | 代开发、第三方 | `meeting.webinar.enroll.EnrollAPI.import_` | `ImportResponse` | [导入网络研讨会报名信息](https://developer.work.weixin.qq.com/document/path/98880) |
| `meeting.webinar.enroll.list` | `POST /cgi-bin/meeting/webinar/enroll/list` | 企业 | 代开发、第三方 | `meeting.webinar.enroll.EnrollAPI.list` | `ListResponse` | [获取网络研讨会报名信息](https://developer.work.weixin.qq.com/document/path/98876) |
| `meeting.webinar.enroll.query_by_tmp_open_id` | `POST /cgi-bin/meeting/webinar/enroll/query_by_tmp_openid` | 企业 | 代开发、第三方 | `meeting.webinar.enroll.EnrollAPI.query_by_tmp_open_id` | `QueryByTmpOpenIdResponse` | [获取网络研讨会成员报名 ID](https://developer.work.weixin.qq.com/document/path/98873) |
| `meeting.webinar.enroll.set_config` | `POST /cgi-bin/meeting/webinar/enroll/set_config` | 企业 | 代开发、第三方 | `meeting.webinar.enroll.EnrollAPI.set_config` | `SetConfigResponse` | [修改网络研讨会报名配置](https://developer.work.weixin.qq.com/document/path/98875) |
| `meeting.webinar.get` | `POST /cgi-bin/meeting/webinar/get` | 企业 | 代开发、第三方 | `meeting.webinar.webinar.WebinarAPI.get` | `GetResponse` | [获取网络研讨会详情](https://developer.work.weixin.qq.com/document/path/98860) |
| `meeting.webinar.list_guest` | `POST /cgi-bin/meeting/webinar/list_guest` | 企业 | 代开发、第三方 | `meeting.webinar.webinar.WebinarAPI.list_guest` | `ListGuestResponse` | [获取网络研讨会嘉宾列表](https://developer.work.weixin.qq.com/document/path/98871) |
| `meeting.webinar.update` | `POST /cgi-bin/meeting/webinar/update` | 企业 | 代开发、第三方 | `meeting.webinar.webinar.WebinarAPI.update` | `StatusResponse` | [修改网络研讨会](https://developer.work.weixin.qq.com/document/path/98843) |
| `meeting.webinar.update_guest_list` | `POST /cgi-bin/meeting/webinar/update_guest_list` | 企业 | 代开发、第三方 | `meeting.webinar.webinar.WebinarAPI.update_guest_list` | `StatusResponse` | [更新网络研讨会嘉宾列表](https://developer.work.weixin.qq.com/document/path/98872) |
| `meeting.webinar.update_warm_up` | `POST /cgi-bin/meeting/webinar/update_warm_up` | 企业 | 代开发、第三方 | `meeting.webinar.webinar.WebinarAPI.update_warm_up` | `StatusResponse` | [管理网络研讨会暖场配置](https://developer.work.weixin.qq.com/document/path/98882) |

### living

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `living.cancel` | `POST /cgi-bin/living/cancel` | 企业 | — | `living.LivingAPI.cancel` | `StatusResponse` | [取消预约直播](https://developer.work.weixin.qq.com/document/path/93638) |
| `living.create` | `POST /cgi-bin/living/create` | 企业 | — | `living.LivingAPI.create` | `CreateResponse` | [创建预约直播](https://developer.work.weixin.qq.com/document/path/93637) |
| `living.delete_replay_data` | `POST /cgi-bin/living/delete_replay_data` | 企业 | — | `living.LivingAPI.delete_replay_data` | `StatusResponse` | [删除直播回放](https://developer.work.weixin.qq.com/document/path/93743) |
| `living.get_living_code` | `POST /cgi-bin/living/get_living_code` | 企业 | — | `living.LivingAPI.get_living_code` | `GetLivingCodeResponse` | [获取在微信中观看直播及回放的凭证](https://developer.work.weixin.qq.com/document/path/93641) |
| `living.get_living_info` | `GET /cgi-bin/living/get_living_info` | 企业 | — | `living.LivingAPI.get_living_info` | `GetLivingInfoResponse` | [获取直播详情](https://developer.work.weixin.qq.com/document/path/93635) |
| `living.get_living_share_info` | `POST /cgi-bin/living/get_living_share_info` | 企业 | — | `living.LivingAPI.get_living_share_info` | `GetLivingShareInfoResponse` | [获取跳转小程序商城的直播观众信息](https://developer.work.weixin.qq.com/document/path/94442) |
| `living.get_user_all_living_id` | `POST /cgi-bin/living/get_user_all_livingid` | 企业 | — | `living.LivingAPI.get_user_all_living_id` | `GetUserAllLivingIdResponse` | [获取老师直播ID列表](https://developer.work.weixin.qq.com/document/path/93739) |
| `living.get_user_living_id` | `POST /cgi-bin/living/get_user_livingid` | 企业 | — | `living.LivingAPI.get_user_living_id` | `GetUserLivingIdResponse` | [获取成员直播ID列表](https://developer.work.weixin.qq.com/document/path/92735) |
| `living.get_watch_stat` | `POST /cgi-bin/living/get_watch_stat` | 企业 | — | `living.LivingAPI.get_watch_stat` | `GetWatchStatResponse` | [获取直播观看明细](https://developer.work.weixin.qq.com/document/path/93636) |
| `living.modify` | `POST /cgi-bin/living/modify` | 企业 | — | `living.LivingAPI.modify` | `StatusResponse` | [修改预约直播](https://developer.work.weixin.qq.com/document/path/93640) |

### dial

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `dial.get_dial_record` | `POST /cgi-bin/dial/get_dial_record` | 企业 | 代开发、第三方 | `dial.DialAPI.get_dial_record` | `GetDialRecordResponse` | [获取公费电话拨打记录](https://developer.work.weixin.qq.com/document/path/93662) |

### pstn_cc

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `pstn_cc.call` | `POST /cgi-bin/pstncc/call` | 企业 | 代开发、第三方 | `pstn_cc.PstnCcAPI.call` | `CallResponse` | [发起语音电话](https://developer.work.weixin.qq.com/document/path/91627) |
| `pstn_cc.get_states` | `POST /cgi-bin/pstncc/getstates` | 企业 | 代开发、第三方 | `pstn_cc.PstnCcAPI.get_states` | `GetStatesResponse` | [获取接听状态](https://developer.work.weixin.qq.com/document/path/91628) |

### advanced_api

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `advanced_api.cancel_order` | `POST /cgi-bin/advanced_api/cancel_order` | 服务商 | — | `advanced_api.AdvancedApiAPI.cancel_order` | `StatusResponse` | [取消订单](https://developer.work.weixin.qq.com/document/path/100298) |
| `advanced_api.create_order` | `POST /cgi-bin/advanced_api/create_order` | 服务商 | — | `advanced_api.AdvancedApiAPI.create_order` | `CreateOrderResponse` | [为企业下单购买高级接口](https://developer.work.weixin.qq.com/document/path/100297) |
| `advanced_api.get_corp_buy_info` | `POST /cgi-bin/advanced_api/get_corp_buy_info` | 服务商 | — | `advanced_api.AdvancedApiAPI.get_corp_buy_info` | `GetCorpBuyInfoResponse` | [获取企业已购信息](https://developer.work.weixin.qq.com/document/path/100302) |
| `advanced_api.get_order` | `POST /cgi-bin/advanced_api/get_order` | 服务商 | — | `advanced_api.AdvancedApiAPI.get_order` | `GetOrderResponse` | [获取订单详情](https://developer.work.weixin.qq.com/document/path/100301) |
| `advanced_api.list_order` | `POST /cgi-bin/advanced_api/list_order` | 服务商 | — | `advanced_api.AdvancedApiAPI.list_order` | `ListOrderResponse` | [获取订单列表](https://developer.work.weixin.qq.com/document/path/100300) |
| `advanced_api.submit_pay` | `POST /cgi-bin/advanced_api/submit_pay` | 服务商 | — | `advanced_api.AdvancedApiAPI.submit_pay` | `StatusResponse` | [使用余额支付订单](https://developer.work.weixin.qq.com/document/path/100299) |

### advanced_feature

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `advanced_feature.get_apply_id_list` | `POST /cgi-bin/advanced_feature/get_apply_id_list` | 企业 | 代开发、第三方 | `advanced_feature.AdvancedFeatureAPI.get_apply_id_list` | `GetApplyIdListResponse` | [批量获取申请单ID](https://developer.work.weixin.qq.com/document/path/99883) |
| `advanced_feature.get_approval_info` | `POST /cgi-bin/advanced_feature/get_approval_info` | 企业 | 代开发、第三方 | `advanced_feature.AdvancedFeatureAPI.get_approval_info` | `GetApprovalInfoResponse` | [获取申请单详细信息](https://developer.work.weixin.qq.com/document/path/99885) |
| `advanced_feature.set_approval_detail` | `POST /cgi-bin/advanced_feature/set_approval_detail` | 企业 | 代开发、第三方 | `advanced_feature.AdvancedFeatureAPI.set_approval_detail` | `StatusResponse` | [设置审批单审批信息](https://developer.work.weixin.qq.com/document/path/99880) |

### card

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `card.invoice.reimburse.get_invoice_info` | `POST /cgi-bin/card/invoice/reimburse/getinvoiceinfo` | 企业 | — | `card.invoice.reimburse.ReimburseAPI.get_invoice_info` | `GetInvoiceInfoResponse` | [查询电子发票](https://developer.work.weixin.qq.com/document/path/90284) |
| `card.invoice.reimburse.get_invoice_info_batch` | `POST /cgi-bin/card/invoice/reimburse/getinvoiceinfobatch` | 企业 | — | `card.invoice.reimburse.ReimburseAPI.get_invoice_info_batch` | `GetInvoiceInfoBatchResponse` | [批量查询电子发票](https://developer.work.weixin.qq.com/document/path/90287) |
| `card.invoice.reimburse.update_invoice_status` | `POST /cgi-bin/card/invoice/reimburse/updateinvoicestatus` | 企业 | — | `card.invoice.reimburse.ReimburseAPI.update_invoice_status` | `StatusResponse` | [更新发票状态](https://developer.work.weixin.qq.com/document/path/90285) |
| `card.invoice.reimburse.update_status_batch` | `POST /cgi-bin/card/invoice/reimburse/updatestatusbatch` | 企业 | — | `card.invoice.reimburse.ReimburseAPI.update_status_batch` | `StatusResponse` | [批量更新发票状态](https://developer.work.weixin.qq.com/document/path/90286) |

### license

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `license.active_account` | `POST /cgi-bin/license/active_account` | 服务商 | — | `license.LicenseAPI.active_account` | `StatusResponse` | [激活账号](https://developer.work.weixin.qq.com/document/path/95553) |
| `license.active_account_by_type` | `POST /cgi-bin/license/active_account_by_type` | 服务商 | — | `license.LicenseAPI.active_account_by_type` | `StatusResponse` | [指定账号类型激活](https://developer.work.weixin.qq.com/document/path/95553) |
| `license.batch_active_account` | `POST /cgi-bin/license/batch_active_account` | 服务商 | — | `license.LicenseAPI.batch_active_account` | `BatchActiveAccountResponse` | [批量激活账号](https://developer.work.weixin.qq.com/document/path/95553) |
| `license.batch_get_active_info_by_code` | `POST /cgi-bin/license/batch_get_active_info_by_code` | 服务商 | — | `license.LicenseAPI.batch_get_active_info_by_code` | `BatchGetActiveInfoByCodeResponse` | [批量获取激活码详情](https://developer.work.weixin.qq.com/document/path/95552) |
| `license.batch_share_active_code` | `POST /cgi-bin/license/batch_share_active_code` | 服务商 | — | `license.LicenseAPI.batch_share_active_code` | `BatchShareActiveCodeResponse` | [分配激活码给下游/下级企业](https://developer.work.weixin.qq.com/document/path/96059) |
| `license.batch_transfer_license` | `POST /cgi-bin/license/batch_transfer_license` | 服务商 | — | `license.LicenseAPI.batch_transfer_license` | `BatchTransferLicenseResponse` | [账号继承](https://developer.work.weixin.qq.com/document/path/95673) |
| `license.cancel_order` | `POST /cgi-bin/license/cancel_order` | 服务商 | — | `license.LicenseAPI.cancel_order` | `StatusResponse` | [取消订单](https://developer.work.weixin.qq.com/document/path/96106) |
| `license.create_new_order` | `POST /cgi-bin/license/create_new_order` | 服务商 | — | `license.LicenseAPI.create_new_order` | `CreateNewOrderResponse` | [下单购买账号](https://developer.work.weixin.qq.com/document/path/95644) |
| `license.create_new_order_job` | `POST /cgi-bin/license/create_new_order_job` | 服务商 | — | `license.LicenseAPI.create_new_order_job` | `CreateNewOrderJobResponse` | [创建多企业新购任务](https://developer.work.weixin.qq.com/document/path/98892) |
| `license.create_renew_order_job` | `POST /cgi-bin/license/create_renew_order_job` | 服务商 | — | `license.LicenseAPI.create_renew_order_job` | `CreateRenewOrderJobResponse` | [创建续期任务](https://developer.work.weixin.qq.com/document/path/95646) |
| `license.get_active_info_by_code` | `POST /cgi-bin/license/get_active_info_by_code` | 服务商 | — | `license.LicenseAPI.get_active_info_by_code` | `GetActiveInfoByCodeResponse` | [获取激活码详情](https://developer.work.weixin.qq.com/document/path/95552) |
| `license.get_active_info_by_user` | `POST /cgi-bin/license/get_active_info_by_user` | 服务商 | — | `license.LicenseAPI.get_active_info_by_user` | `GetActiveInfoByUserResponse` | [获取成员的激活详情](https://developer.work.weixin.qq.com/document/path/95555) |
| `license.get_app_license_info` | `POST /cgi-bin/license/get_app_license_info` | 服务商 | — | `license.LicenseAPI.get_app_license_info` | `GetAppLicenseInfoResponse` | [获取应用的接口许可状态](https://developer.work.weixin.qq.com/document/path/95844) |
| `license.get_auto_active_status` | `POST /cgi-bin/license/get_auto_active_status` | 服务商 | — | `license.LicenseAPI.get_auto_active_status` | `GetAutoActiveStatusResponse` | [查询企业的许可自动激活状态](https://developer.work.weixin.qq.com/document/path/95874) |
| `license.get_order` | `POST /cgi-bin/license/get_order` | 服务商 | — | `license.LicenseAPI.get_order` | `GetOrderResponse` | [获取订单详情](https://developer.work.weixin.qq.com/document/path/95648) |
| `license.get_union_order` | `POST /cgi-bin/license/get_union_order` | 服务商 | — | `license.LicenseAPI.get_union_order` | `GetUnionOrderResponse` | [获取多企业订单详情](https://developer.work.weixin.qq.com/document/path/98893) |
| `license.list_actived_account` | `POST /cgi-bin/license/list_actived_account` | 服务商 | — | `license.LicenseAPI.list_actived_account` | `ListActivedAccountResponse` | [获取企业的账号列表](https://developer.work.weixin.qq.com/document/path/95544) |
| `license.list_order` | `POST /cgi-bin/license/list_order` | 服务商 | — | `license.LicenseAPI.list_order` | `ListOrderResponse` | [获取订单列表](https://developer.work.weixin.qq.com/document/path/95647) |
| `license.list_order_account` | `POST /cgi-bin/license/list_order_account` | 服务商 | — | `license.LicenseAPI.list_order_account` | `ListOrderAccountResponse` | [获取订单中的账号列表](https://developer.work.weixin.qq.com/document/path/95649) |
| `license.new_order_job_result` | `POST /cgi-bin/license/new_order_job_result` | 服务商 | — | `license.LicenseAPI.new_order_job_result` | `NewOrderJobResultResponse` | [获取多企业新购订单提交结果](https://developer.work.weixin.qq.com/document/path/98892) |
| `license.pay_job_result` | `POST /cgi-bin/license/pay_job_result` | 服务商 | — | `license.LicenseAPI.pay_job_result` | `PayJobResultResponse` | [获取订单支付结果](https://developer.work.weixin.qq.com/document/path/99415) |
| `license.set_auto_active_status` | `POST /cgi-bin/license/set_auto_active_status` | 服务商 | — | `license.LicenseAPI.set_auto_active_status` | `StatusResponse` | [设置企业的许可自动激活状态](https://developer.work.weixin.qq.com/document/path/95873) |
| `license.submit_new_order_job` | `POST /cgi-bin/license/submit_new_order_job` | 服务商 | — | `license.LicenseAPI.submit_new_order_job` | `StatusResponse` | [提交多企业新购订单](https://developer.work.weixin.qq.com/document/path/98892) |
| `license.submit_order_job` | `POST /cgi-bin/license/submit_order_job` | 服务商 | — | `license.LicenseAPI.submit_order_job` | `SubmitOrderJobResponse` | [提交续期订单](https://developer.work.weixin.qq.com/document/path/95646) |
| `license.submit_pay_job` | `POST /cgi-bin/license/submit_pay_job` | 服务商 | — | `license.LicenseAPI.submit_pay_job` | `SubmitPayJobResponse` | [提交余额支付订单任务](https://developer.work.weixin.qq.com/document/path/99415) |
| `license.support_policy_query` | `POST /cgi-bin/license/support_policy_query` | 服务商 | — | `license.LicenseAPI.support_policy_query` | `SupportPolicyQueryResponse` | [民生优惠条件查询](https://developer.work.weixin.qq.com/document/path/96515) |

### external_pay

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `external_pay.get_bill_list` | `POST /cgi-bin/externalpay/get_bill_list` | 企业 | — | `external_pay.ExternalPayAPI.get_bill_list` | `GetBillListResponse` | [获取对外收款记录](https://developer.work.weixin.qq.com/document/path/93667) |
| `external_pay.get_fund_flow` | `POST /cgi-bin/externalpay/get_fund_flow` | 企业 | 代开发、第三方 | `external_pay.ExternalPayAPI.get_fund_flow` | `GetFundFlowResponse` | [获取资金流水](https://developer.work.weixin.qq.com/document/path/98100) |
| `external_pay.get_merchant` | `POST /cgi-bin/externalpay/getmerchant` | 企业 | 代开发、第三方 | `external_pay.ExternalPayAPI.get_merchant` | `GetMerchantResponse` | [查询商户号详情](https://developer.work.weixin.qq.com/document/path/93666) |
| `external_pay.get_payment_info` | `POST /cgi-bin/externalpay/get_payment_info` | 企业 | — | `external_pay.ExternalPayAPI.get_payment_info` | `GetPaymentInfoResponse` | [获取收款项目的商户单号](https://developer.work.weixin.qq.com/document/path/95944) |
| `external_pay.set_mch_use_scope` | `POST /cgi-bin/externalpay/set_mch_use_scope` | 企业 | 代开发、第三方 | `external_pay.ExternalPayAPI.set_mch_use_scope` | `StatusResponse` | [设置商户号使用范围](https://developer.work.weixin.qq.com/document/path/93666) |

### mini_app_pay

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `mini_app_pay.apply_mch` | `POST /cgi-bin/miniapppay/apply_mch` | 企业 | 代开发、第三方 | `mini_app_pay.MiniAppPayAPI.apply_mch` | `ApplyMchResponse` | [提交创建对外收款账户的申请单](https://developer.work.weixin.qq.com/document/path/98973) |
| `mini_app_pay.close_order` | `POST /cgi-bin/miniapppay/close_order` | 企业 | — | `mini_app_pay.MiniAppPayAPI.close_order` | `StatusResponse` | [关闭订单](https://developer.work.weixin.qq.com/document/path/97324) |
| `mini_app_pay.create_order` | `POST /cgi-bin/miniapppay/create_order` | 企业 | — | `mini_app_pay.MiniAppPayAPI.create_order` | `CreateOrderResponse` | [小程序下单](https://developer.work.weixin.qq.com/document/path/97322) |
| `mini_app_pay.get_applyment_status` | `POST /cgi-bin/miniapppay/get_applyment_status` | 企业 | 代开发、第三方 | `mini_app_pay.MiniAppPayAPI.get_applyment_status` | `GetApplymentStatusResponse` | [查询申请单状态](https://developer.work.weixin.qq.com/document/path/98974) |
| `mini_app_pay.get_bill` | `POST /cgi-bin/miniapppay/get_bill` | 企业 | — | `mini_app_pay.MiniAppPayAPI.get_bill` | `GetBillResponse` | [交易账单申请](https://developer.work.weixin.qq.com/document/path/98115) |
| `mini_app_pay.get_order` | `POST /cgi-bin/miniapppay/get_order` | 企业 | — | `mini_app_pay.MiniAppPayAPI.get_order` | `GetOrderResponse` | [查询订单](https://developer.work.weixin.qq.com/document/path/97323) |
| `mini_app_pay.get_refund_detail` | `POST /cgi-bin/miniapppay/get_refund_detail` | 企业 | — | `mini_app_pay.MiniAppPayAPI.get_refund_detail` | `GetRefundDetailResponse` | [查询退款](https://developer.work.weixin.qq.com/document/path/97352) |
| `mini_app_pay.get_sign` | `POST /cgi-bin/miniapppay/get_sign` | 企业 | — | `mini_app_pay.MiniAppPayAPI.get_sign` | `GetSignResponse` | [获取支付签名](https://developer.work.weixin.qq.com/document/path/98130) |
| `mini_app_pay.refund` | `POST /cgi-bin/miniapppay/refund` | 企业 | — | `mini_app_pay.MiniAppPayAPI.refund` | `RefundResponse` | [申请退款](https://developer.work.weixin.qq.com/document/path/97333) |
| `mini_app_pay.upload_image` | `POST /cgi-bin/miniapppay/upload_image` | 企业 | 代开发、第三方 | `mini_app_pay.MiniAppPayAPI.upload_image` | `UploadImageResponse` | [提交图片](https://developer.work.weixin.qq.com/document/path/98972) |

### pay_tool

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `pay_tool.close_order` | `POST /cgi-bin/paytool/close_order` | 服务商 | — | `pay_tool.PayToolAPI.close_order` | `StatusResponse` | [取消收款订单](https://developer.work.weixin.qq.com/document/path/98046) |
| `pay_tool.get_invoice_list` | `POST /cgi-bin/paytool/get_invoice_list` | 服务商 | — | `pay_tool.PayToolAPI.get_invoice_list` | `GetInvoiceListResponse` | [获取发票列表](https://developer.work.weixin.qq.com/document/path/99436) |
| `pay_tool.get_order_detail` | `POST /cgi-bin/paytool/get_order_detail` | 服务商 | — | `pay_tool.PayToolAPI.get_order_detail` | `GetOrderDetailResponse` | [获取收款订单详情](https://developer.work.weixin.qq.com/document/path/98054) |
| `pay_tool.get_order_list` | `POST /cgi-bin/paytool/get_order_list` | 服务商 | — | `pay_tool.PayToolAPI.get_order_list` | `GetOrderListResponse` | [获取收款订单列表](https://developer.work.weixin.qq.com/document/path/98053) |
| `pay_tool.mark_invoice_status` | `POST /cgi-bin/paytool/mark_invoice_status` | 服务商 | — | `pay_tool.PayToolAPI.mark_invoice_status` | `StatusResponse` | [标记开票状态](https://developer.work.weixin.qq.com/document/path/99437) |
| `pay_tool.open_order` | `POST /cgi-bin/paytool/open_order` | 服务商 | — | `pay_tool.PayToolAPI.open_order` | `OpenOrderResponse` | [创建收款订单](https://developer.work.weixin.qq.com/document/path/98045) |

### device_data

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `device_data.add_access_control_rule` | `POST /cgi-bin/devicedata/add_accesscontrol_rule` | 企业 | — | `device_data.DeviceDataAPI.add_access_control_rule` | `AddAccessControlRuleResponse` | [写入门禁通行规则](https://developer.work.weixin.qq.com/document/path/96031) |
| `device_data.del_access_control_rule` | `POST /cgi-bin/devicedata/del_accesscontrol_rule` | 企业 | — | `device_data.DeviceDataAPI.del_access_control_rule` | `StatusResponse` | [删除门禁通行规则](https://developer.work.weixin.qq.com/document/path/96227) |
| `device_data.get_access_control_data` | `POST /cgi-bin/devicedata/get_accesscontrol_data` | 企业 | — | `device_data.DeviceDataAPI.get_access_control_data` | `GetAccessControlDataResponse` | [获取门禁通行原始数据](https://developer.work.weixin.qq.com/document/path/96029) |
| `device_data.get_access_control_rule` | `POST /cgi-bin/devicedata/get_accesscontrol_rule` | 企业 | — | `device_data.DeviceDataAPI.get_access_control_rule` | `GetAccessControlRuleResponse` | [读取门禁通行规则](https://developer.work.weixin.qq.com/document/path/96030) |
| `device_data.get_auth_info` | `POST /cgi-bin/devicedata/get_auth_info` | 企业 | — | `device_data.DeviceDataAPI.get_auth_info` | `GetAuthInfoResponse` | [获取硬件授权结果](https://developer.work.weixin.qq.com/document/path/96097) |
| `device_data.get_check_in_data` | `POST /cgi-bin/devicedata/get_checkin_data` | 企业 | — | `device_data.DeviceDataAPI.get_check_in_data` | `GetCheckInDataResponse` | [获取考勤打卡原始数据](https://developer.work.weixin.qq.com/document/path/96027) |
| `device_data.get_temperature_data` | `POST /cgi-bin/devicedata/get_temperature_data` | 企业 | — | `device_data.DeviceDataAPI.get_temperature_data` | `GetTemperatureDataResponse` | [获取温度检测原始数据](https://developer.work.weixin.qq.com/document/path/96028) |
| `device_data.mod_access_control_rule` | `POST /cgi-bin/devicedata/mod_accesscontrol_rule` | 企业 | — | `device_data.DeviceDataAPI.mod_access_control_rule` | `ModAccessControlRuleResponse` | [修改门禁通行规则](https://developer.work.weixin.qq.com/document/path/96221) |

### hardware

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `hardware.get_device_feature` | `POST /cgi-bin/hardware/get_device_feature` | 服务商 | — | `hardware.HardwareAPI.get_device_feature` | `GetDeviceFeatureResponse` | [获取设备自定义参数](https://developer.work.weixin.qq.com/document/path/92739) |
| `hardware.get_hardware_check_in_data` | `POST /cgi-bin/hardware/get_hardware_checkin_data` | 企业 | 代开发 | `hardware.HardwareAPI.get_hardware_check_in_data` | `GetHardwareCheckInDataResponse` | [获取设备打卡数据](https://developer.work.weixin.qq.com/document/path/94126) |

### security

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `security.admin_oper_log.list` | `POST /cgi-bin/security/admin_oper_log/list` | 企业 | — | `security.admin_oper_log.AdminOperLogAPI.list` | `ListResponse` | [获取管理端操作日志](https://developer.work.weixin.qq.com/document/path/100179) |
| `security.get_file_oper_record` | `POST /cgi-bin/security/get_file_oper_record` | 企业 | 代开发、第三方 | `security.security.SecurityAPI.get_file_oper_record` | `GetFileOperRecordResponse` | [查询成员的文件操作记录](https://developer.work.weixin.qq.com/document/path/98079) |
| `security.get_screen_oper_record` | `POST /cgi-bin/security/get_screen_oper_record` | 企业 | 代开发、第三方 | `security.security.SecurityAPI.get_screen_oper_record` | `GetScreenOperRecordResponse` | [查询成员的截屏及录屏操作记录](https://developer.work.weixin.qq.com/document/path/100128) |
| `security.get_server_domain_ip` | `GET /cgi-bin/security/get_server_domain_ip` | 企业 | — | `security.security.SecurityAPI.get_server_domain_ip` | `GetServerDomainIpResponse` | [获取企业微信域名IP信息](https://developer.work.weixin.qq.com/document/path/100079) |
| `security.member_oper_log.list` | `POST /cgi-bin/security/member_oper_log/list` | 企业 | — | `security.member_oper_log.MemberOperLogAPI.list` | `ListResponse` | [获取成员操作记录](https://developer.work.weixin.qq.com/document/path/100178) |
| `security.trust_device.approve` | `POST /cgi-bin/security/trustdevice/approve` | 企业 | — | `security.trust_device.TrustDeviceAPI.approve` | `ApproveResponse` | [确认为可信设备](https://developer.work.weixin.qq.com/document/path/98920) |
| `security.trust_device.delete` | `POST /cgi-bin/security/trustdevice/delete` | 企业 | — | `security.trust_device.TrustDeviceAPI.delete` | `StatusResponse` | [删除设备信息](https://developer.work.weixin.qq.com/document/path/98920) |
| `security.trust_device.get_by_user` | `POST /cgi-bin/security/trustdevice/get_by_user` | 企业 | — | `security.trust_device.TrustDeviceAPI.get_by_user` | `GetByUserResponse` | [获取成员使用设备](https://developer.work.weixin.qq.com/document/path/98920) |
| `security.trust_device.import_` | `POST /cgi-bin/security/trustdevice/import` | 企业 | — | `security.trust_device.TrustDeviceAPI.import_` | `ImportResponse` | [导入可信企业设备](https://developer.work.weixin.qq.com/document/path/98920) |
| `security.trust_device.list` | `POST /cgi-bin/security/trustdevice/list` | 企业 | — | `security.trust_device.TrustDeviceAPI.list` | `ListResponse` | [获取设备信息](https://developer.work.weixin.qq.com/document/path/98920) |
| `security.trust_device.reject` | `POST /cgi-bin/security/trustdevice/reject` | 企业 | — | `security.trust_device.TrustDeviceAPI.reject` | `RejectResponse` | [驳回可信设备申请](https://developer.work.weixin.qq.com/document/path/98920) |
| `security.vip.batch_add_job_result` | `POST /cgi-bin/security/vip/batch_add_job_result` | 企业 | 代开发、第三方 | `security.vip.VipAPI.batch_add_job_result` | `BatchAddJobResultResponse` | [查询分配高级功能账号结果](https://developer.work.weixin.qq.com/document/path/99503) |
| `security.vip.batch_del_job_result` | `POST /cgi-bin/security/vip/batch_del_job_result` | 企业 | 代开发、第三方 | `security.vip.VipAPI.batch_del_job_result` | `BatchDelJobResultResponse` | [查询取消高级功能账号结果](https://developer.work.weixin.qq.com/document/path/99505) |
| `security.vip.list` | `POST /cgi-bin/security/vip/list` | 企业 | 代开发、第三方 | `security.vip.VipAPI.list` | `ListResponse` | [获取高级功能账号列表](https://developer.work.weixin.qq.com/document/path/99506) |
| `security.vip.submit_batch_add_job` | `POST /cgi-bin/security/vip/submit_batch_add_job` | 企业 | 代开发、第三方 | `security.vip.VipAPI.submit_batch_add_job` | `SubmitBatchAddJobResponse` | [分配高级功能账号](https://developer.work.weixin.qq.com/document/path/99503) |
| `security.vip.submit_batch_del_job` | `POST /cgi-bin/security/vip/submit_batch_del_job` | 企业 | 代开发、第三方 | `security.vip.VipAPI.submit_batch_del_job` | `SubmitBatchDelJobResponse` | [取消高级功能账号](https://developer.work.weixin.qq.com/document/path/99505) |

## 兼容入口

以下方法保留已有调用方式。对应路由只出现在历史快照的 HTML 注释中，其公开可用性尚待确认。

| SDK 方法 | 请求 | 凭据来源 | 明确不支持 | 资源方法 | 返回类型 | 官方文档 |
| --- | --- | --- | --- | --- | --- | --- |
| `agent.get_app_migrate_flag` | `POST /cgi-bin/agent/get_app_migrate_flag` | 企业 | 自建、第三方 | `agent.AgentAPI.get_app_migrate_flag` | `GetAppMigrateFlagResponse` | [读取历史已授权应用成员敏感信息迁移状态](https://developer.work.weixin.qq.com/document/path/96518) |
| `agent.set_app_migrate_flag` | `POST /cgi-bin/agent/set_app_migrate_flag` | 企业 | 自建、第三方 | `agent.AgentAPI.set_app_migrate_flag` | `StatusResponse` | [设置历史已授权应用成员敏感信息迁移完成](https://developer.work.weixin.qq.com/document/path/96518) |
| `corp.open_corp_id_to_corp_id` | `POST /cgi-bin/corp/opencorpid_to_corpid` | 企业 | 代开发、第三方 | `corp.CorpAPI.open_corp_id_to_corp_id` | `OpenCorpIdToCorpIdResponse` | [将服务商的加密企业 ID 转换为企业 ID](https://developer.work.weixin.qq.com/document/path/95884) |
| `service.external_contact.union_id_to_external_user_id_3rd` | `POST /cgi-bin/service/externalcontact/unionid_to_external_userid_3rd` | 套件 | — | `service.external_contact.ExternalContactAPI.union_id_to_external_user_id_3rd` | `UnionIdToExternalUserId3rdResponse` | [unionid查询external_userid](https://developer.work.weixin.qq.com/document/path/96516) |

## 商户证书接口

以下四个请求发往微信支付商户域名，绑定 `PayV2Client`。客户端使用商户 API 密钥和双向 TLS 证书。发红包和付款还需通过 `secret_id` 配置对应企业应用的 secret，客户端据此计算 `workwx_sign`。金额单位为分。向员工付款仅适用于已开通该能力的商户。

| SDK 方法 | 请求 | 官方文档 |
| --- | --- | --- |
| `mm_pay_mkt_transfers.send_work_wx_red_pack` | `POST /mmpaymkttransfers/sendworkwxredpack` | [发放企业红包](https://developer.work.weixin.qq.com/document/path/90275) |
| `mm_pay_mkt_transfers.query_work_wx_red_pack` | `POST /mmpaymkttransfers/queryworkwxredpack` | [查询红包记录](https://developer.work.weixin.qq.com/document/path/90276) |
| `mm_pay_mkt_transfers.promotion.pay_ww_sp_trans_to_pocket` | `POST /mmpaymkttransfers/promotion/paywwsptrans2pocket` | [向员工付款](https://developer.work.weixin.qq.com/document/path/90278) |
| `mm_pay_mkt_transfers.promotion.query_ww_sp_trans_to_pocket` | `POST /mmpaymkttransfers/promotion/querywwsptrans2pocket` | [查询付款记录](https://developer.work.weixin.qq.com/document/path/90279) |

## 接收回调

### callback

以下 226 个接收分支按协议标识列出，包含同一事件的不同子类型和文档中出现的不同拼写。回调不计入出站接口数。

从 `wechat_sdk_python.work.callback.models` 导入接收模型，使用 `callback.on(模型类)` 注册处理函数。应用消息按 `MsgType`、事件按 `Event`、套件指令按 `InfoType` 区分，末尾的子类型对应 `ChangeType`。未识别的应用事件使用 `UnknownEvent`。

企业与套件回调采用 XML，硬件仅接收 JSON 型号票据。套件指令成功时返回 `success`，应用数据无回复时返回空正文。票据由 SDK 内置处理。型号票据的固定成功状态码和正文尚待核实，默认返回 HTTP 200 和空正文，可用 `model_ack` 指定正文。

| 分支 | 接收模型 | 适用身份 | 允许的被动回复 | 官方文档 |
| --- | --- | --- | --- | --- |
| `event.LOCATION` | `LocationReportEvent` | 代开发、自建、第三方 | 普通回复 | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.active_restored` | `ActiveRestoredEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.app_email_change.receive_email` | `AppEmailChangeReceiveEmailEvent` | 代开发、自建、第三方 | — | [97495](https://developer.work.weixin.qq.com/document/path/97495)、[97517](https://developer.work.weixin.qq.com/document/path/97517)、[97506](https://developer.work.weixin.qq.com/document/path/97506) |
| `event.batch_job_result` | `BatchJobResultEvent` | 代开发、自建、第三方 | — | [94946](https://developer.work.weixin.qq.com/document/path/94946)、[96298](https://developer.work.weixin.qq.com/document/path/96298)、[90973](https://developer.work.weixin.qq.com/document/path/90973)、[91135](https://developer.work.weixin.qq.com/document/path/91135)、[96305](https://developer.work.weixin.qq.com/document/path/96305)、[95797](https://developer.work.weixin.qq.com/document/path/95797)、[90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.book_meeting_room` | `BookMeetingRoomEvent` | 自建 | — | [95333](https://developer.work.weixin.qq.com/document/path/95333) |
| `event.cancel_meeting_room` | `CancelMeetingRoomEvent` | 自建 | — | [95333](https://developer.work.weixin.qq.com/document/path/95333) |
| `event.change_app_admin` | `ChangeAppAdminEvent` | 第三方 | — | [95038](https://developer.work.weixin.qq.com/document/path/95038) |
| `event.change_chain.corp_join` | `ChangeChainCorpJoinEvent` | 自建 | — | [95796](https://developer.work.weixin.qq.com/document/path/95796) |
| `event.change_chain.create_chain` | `ChangeChainCreateChainEvent` | 自建 | — | [95796](https://developer.work.weixin.qq.com/document/path/95796) |
| `event.change_chain.create_group` | `ChangeChainCreateGroupEvent` | 自建 | — | [95796](https://developer.work.weixin.qq.com/document/path/95796) |
| `event.change_chain.delete_chain` | `ChangeChainDeleteChainEvent` | 自建 | — | [95796](https://developer.work.weixin.qq.com/document/path/95796) |
| `event.change_chain.delete_group` | `ChangeChainDeleteGroupEvent` | 自建 | — | [95796](https://developer.work.weixin.qq.com/document/path/95796) |
| `event.change_chain.remove_corp` | `ChangeChainRemoveCorpEvent` | 自建 | — | [95796](https://developer.work.weixin.qq.com/document/path/95796) |
| `event.change_chain.update_chain` | `ChangeChainUpdateChainEvent` | 自建 | — | [95796](https://developer.work.weixin.qq.com/document/path/95796) |
| `event.change_chain.update_corp` | `ChangeChainUpdateCorpEvent` | 自建 | — | [95796](https://developer.work.weixin.qq.com/document/path/95796) |
| `event.change_chain.update_group` | `ChangeChainUpdateGroupEvent` | 自建 | — | [95796](https://developer.work.weixin.qq.com/document/path/95796) |
| `event.change_contact.create_party` | `ChangeContactCreatePartyEvent` | 代开发、自建、第三方 | — | [90971](https://developer.work.weixin.qq.com/document/path/90971)、[96303](https://developer.work.weixin.qq.com/document/path/96303)、[90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.change_contact.create_user` | `ChangeContactCreateUserEvent` | 代开发、自建 | — | [90970](https://developer.work.weixin.qq.com/document/path/90970)、[96302](https://developer.work.weixin.qq.com/document/path/96302) |
| `event.change_contact.delete_party` | `ChangeContactDeletePartyEvent` | 代开发、自建、第三方 | — | [90971](https://developer.work.weixin.qq.com/document/path/90971)、[96303](https://developer.work.weixin.qq.com/document/path/96303)、[90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.change_contact.delete_user` | `ChangeContactDeleteUserEvent` | 代开发、自建 | — | [90970](https://developer.work.weixin.qq.com/document/path/90970)、[96302](https://developer.work.weixin.qq.com/document/path/96302) |
| `event.change_contact.update_party` | `ChangeContactUpdatePartyEvent` | 代开发、自建、第三方 | — | [90971](https://developer.work.weixin.qq.com/document/path/90971)、[96303](https://developer.work.weixin.qq.com/document/path/96303)、[90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.change_contact.update_tag` | `ChangeContactUpdateTagEvent` | 代开发、自建、第三方 | — | [90972](https://developer.work.weixin.qq.com/document/path/90972)、[96304](https://developer.work.weixin.qq.com/document/path/96304)、[90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.change_contact.update_user` | `ChangeContactUpdateUserEvent` | 代开发、自建 | — | [90970](https://developer.work.weixin.qq.com/document/path/90970)、[96302](https://developer.work.weixin.qq.com/document/path/96302) |
| `event.change_external_chat.create` | `ChangeExternalChatCreateEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_chat.dismiss` | `ChangeExternalChatDismissEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_chat.update` | `ChangeExternalChatUpdateEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_contact.add_external_contact` | `ChangeExternalContactAddExternalContactEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_contact.add_half_external_contact` | `ChangeExternalContactAddHalfExternalContactEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_contact.del_external_contact` | `ChangeExternalContactDelExternalContactEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_contact.del_follow_user` | `ChangeExternalContactDelFollowUserEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_contact.edit_external_contact` | `ChangeExternalContactEditExternalContactEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_contact.msg_audit_approved` | `ChangeExternalContactMsgAuditApprovedEvent` | 自建 | — | [92005](https://developer.work.weixin.qq.com/document/path/92005) |
| `event.change_external_contact.transfer_fail` | `ChangeExternalContactTransferFailEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_tag.create` | `ChangeExternalTagCreateEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_tag.delete` | `ChangeExternalTagDeleteEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_tag.shuffle` | `ChangeExternalTagShuffleEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_external_tag.update` | `ChangeExternalTagUpdateEvent` | 代开发、自建 | — | [92130](https://developer.work.weixin.qq.com/document/path/92130)、[96361](https://developer.work.weixin.qq.com/document/path/96361) |
| `event.change_school_contact.create_deparmtment` | `ChangeSchoolContactCreateDeparmtmentEvent` | 代开发、自建 | — | [92052](https://developer.work.weixin.qq.com/document/path/92052)、[96717](https://developer.work.weixin.qq.com/document/path/96717) |
| `event.change_school_contact.create_department` | `ChangeSchoolContactCreateDepartmentEvent` | 代开发、自建 | — | [92052](https://developer.work.weixin.qq.com/document/path/92052)、[96717](https://developer.work.weixin.qq.com/document/path/96717) |
| `event.change_school_contact.create_parent` | `ChangeSchoolContactCreateParentEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.change_school_contact.create_student` | `ChangeSchoolContactCreateStudentEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.change_school_contact.delete_deparmtment` | `ChangeSchoolContactDeleteDeparmtmentEvent` | 代开发、自建 | — | [92052](https://developer.work.weixin.qq.com/document/path/92052)、[96717](https://developer.work.weixin.qq.com/document/path/96717) |
| `event.change_school_contact.delete_department` | `ChangeSchoolContactDeleteDepartmentEvent` | 代开发、自建 | — | [92052](https://developer.work.weixin.qq.com/document/path/92052)、[96717](https://developer.work.weixin.qq.com/document/path/96717) |
| `event.change_school_contact.delete_parent` | `ChangeSchoolContactDeleteParentEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.change_school_contact.delete_student` | `ChangeSchoolContactDeleteStudentEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.change_school_contact.subscribe` | `ChangeSchoolContactSubscribeEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.change_school_contact.unsubscribe` | `ChangeSchoolContactUnsubscribeEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.change_school_contact.update_deparmtment` | `ChangeSchoolContactUpdateDeparmtmentEvent` | 代开发、自建 | — | [92052](https://developer.work.weixin.qq.com/document/path/92052)、[96717](https://developer.work.weixin.qq.com/document/path/96717) |
| `event.change_school_contact.update_department` | `ChangeSchoolContactUpdateDepartmentEvent` | 代开发、自建 | — | [92052](https://developer.work.weixin.qq.com/document/path/92052)、[96717](https://developer.work.weixin.qq.com/document/path/96717) |
| `event.change_school_contact.update_parent` | `ChangeSchoolContactUpdateParentEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.change_school_contact.update_student` | `ChangeSchoolContactUpdateStudentEvent` | 代开发、自建 | — | [92032](https://developer.work.weixin.qq.com/document/path/92032)、[96716](https://developer.work.weixin.qq.com/document/path/96716) |
| `event.click` | `ClickEvent` | 代开发、自建、第三方 | 普通回复 | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.close_inactive_agent` | `CloseInactiveAgentEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.customer_acquisition.balance_exhausted` | `CustomerAcquisitionBalanceExhaustedEvent` | 代开发、自建 | — | [97299](https://developer.work.weixin.qq.com/document/path/97299)、[98958](https://developer.work.weixin.qq.com/document/path/98958) |
| `event.customer_acquisition.balance_increased` | `CustomerAcquisitionBalanceIncreasedEvent` | 代开发、自建 | — | [97299](https://developer.work.weixin.qq.com/document/path/97299)、[98958](https://developer.work.weixin.qq.com/document/path/98958) |
| `event.customer_acquisition.balance_low` | `CustomerAcquisitionBalanceLowEvent` | 代开发、自建 | — | [97299](https://developer.work.weixin.qq.com/document/path/97299)、[98958](https://developer.work.weixin.qq.com/document/path/98958) |
| `event.customer_acquisition.customer_start_chat` | `CustomerAcquisitionCustomerStartChatEvent` | 代开发、自建 | — | [97299](https://developer.work.weixin.qq.com/document/path/97299)、[98958](https://developer.work.weixin.qq.com/document/path/98958) |
| `event.customer_acquisition.delete_link` | `CustomerAcquisitionDeleteLinkEvent` | 代开发、自建 | — | [97299](https://developer.work.weixin.qq.com/document/path/97299)、[98958](https://developer.work.weixin.qq.com/document/path/98958) |
| `event.customer_acquisition.friend_request` | `CustomerAcquisitionFriendRequestEvent` | 代开发、自建 | — | [97299](https://developer.work.weixin.qq.com/document/path/97299)、[98958](https://developer.work.weixin.qq.com/document/path/98958) |
| `event.customer_acquisition.link_unavailable` | `CustomerAcquisitionLinkUnavailableEvent` | 代开发、自建 | — | [97299](https://developer.work.weixin.qq.com/document/path/97299)、[98958](https://developer.work.weixin.qq.com/document/path/98958) |
| `event.customer_acquisition.message_from_customer` | `CustomerAcquisitionMessageFromCustomerEvent` | 代开发、自建 | — | [97299](https://developer.work.weixin.qq.com/document/path/97299)、[98958](https://developer.work.weixin.qq.com/document/path/98958) |
| `event.customer_acquisition.open_profile` | `CustomerAcquisitionOpenProfileEvent` | 代开发、自建 | — | [97299](https://developer.work.weixin.qq.com/document/path/97299)、[98958](https://developer.work.weixin.qq.com/document/path/98958) |
| `event.customer_acquisition.quota_expire_soon` | `CustomerAcquisitionQuotaExpireSoonEvent` | 代开发、自建 | — | [97299](https://developer.work.weixin.qq.com/document/path/97299)、[98958](https://developer.work.weixin.qq.com/document/path/98958) |
| `event.delete_calendar` | `DeleteCalendarEvent` | 代开发、自建、第三方 | — | [97728](https://developer.work.weixin.qq.com/document/path/97728)、[97806](https://developer.work.weixin.qq.com/document/path/97806)、[97771](https://developer.work.weixin.qq.com/document/path/97771) |
| `event.delete_schedule` | `DeleteScheduleEvent` | 代开发、自建、第三方 | — | [97732](https://developer.work.weixin.qq.com/document/path/97732)、[97810](https://developer.work.weixin.qq.com/document/path/97810)、[97774](https://developer.work.weixin.qq.com/document/path/97774) |
| `event.doc_change.delete_doc` | `DocChangeDeleteDocEvent` | 代开发、自建、第三方 | — | [97834](https://developer.work.weixin.qq.com/document/path/97834)、[97840](https://developer.work.weixin.qq.com/document/path/97840)、[97837](https://developer.work.weixin.qq.com/document/path/97837) |
| `event.doc_change.delete_form` | `DocChangeDeleteFormEvent` | 代开发、自建、第三方 | — | [98095](https://developer.work.weixin.qq.com/document/path/98095)、[98055](https://developer.work.weixin.qq.com/document/path/98055)、[98097](https://developer.work.weixin.qq.com/document/path/98097) |
| `event.doc_change.doc_member_change` | `DocChangeDocMemberChangeEvent` | 代开发、自建、第三方 | — | [97833](https://developer.work.weixin.qq.com/document/path/97833)、[97839](https://developer.work.weixin.qq.com/document/path/97839)、[97836](https://developer.work.weixin.qq.com/document/path/97836) |
| `event.doc_change.form_complete` | `DocChangeFormCompleteEvent` | 代开发、自建、第三方 | — | [97835](https://developer.work.weixin.qq.com/document/path/97835)、[97841](https://developer.work.weixin.qq.com/document/path/97841)、[97838](https://developer.work.weixin.qq.com/document/path/97838) |
| `event.doc_change.form_settings_change` | `DocChangeFormSettingsChangeEvent` | 代开发、自建、第三方 | — | [98096](https://developer.work.weixin.qq.com/document/path/98096)、[98056](https://developer.work.weixin.qq.com/document/path/98056)、[98098](https://developer.work.weixin.qq.com/document/path/98098) |
| `event.enter_agent` | `EnterAgentEvent` | 代开发、自建、第三方 | 普通回复 | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.finish_vip_account_approval` | `FinishVipAccountApprovalEvent` | 自建 | — | [99877](https://developer.work.weixin.qq.com/document/path/99877) |
| `event.inactive_alert` | `InactiveAlertEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.kf_account_auth_change` | `KfAccountAuthChangeEvent` | 代开发、自建、第三方 | — | [97712](https://developer.work.weixin.qq.com/document/path/97712)、[97302](https://developer.work.weixin.qq.com/document/path/97302)、[97713](https://developer.work.weixin.qq.com/document/path/97713) |
| `event.kf_msg_or_event` | `KfMsgOrEvent` | 代开发、自建、第三方 | — | [94670](https://developer.work.weixin.qq.com/document/path/94670)、[94699](https://developer.work.weixin.qq.com/document/path/94699)、[96426](https://developer.work.weixin.qq.com/document/path/96426) |
| `event.living_status_change` | `LivingStatusChangeEvent` | 代开发、自建、第三方 | — | [94145](https://developer.work.weixin.qq.com/document/path/94145)、[96842](https://developer.work.weixin.qq.com/document/path/96842)、[94308](https://developer.work.weixin.qq.com/document/path/94308) |
| `event.location_select` | `LocationSelectEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.low_active` | `LowActiveEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.low_active_alert` | `LowActiveAlertEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.meeting_change.cancel_enroll` | `MeetingChangeCancelEnrollEvent` | 自建 | — | [98782](https://developer.work.weixin.qq.com/document/path/98782) |
| `event.meeting_change.cancel_meeting` | `MeetingChangeCancelMeetingEvent` | 代开发、自建、第三方 | — | [99082](https://developer.work.weixin.qq.com/document/path/99082)、[97451](https://developer.work.weixin.qq.com/document/path/97451)、[97459](https://developer.work.weixin.qq.com/document/path/97459) |
| `event.meeting_change.close_screen_share` | `MeetingChangeCloseScreenShareEvent` | 自建 | — | [98396](https://developer.work.weixin.qq.com/document/path/98396) |
| `event.meeting_change.delete_recording` | `MeetingChangeDeleteRecordingEvent` | 自建 | — | [98404](https://developer.work.weixin.qq.com/document/path/98404) |
| `event.meeting_change.enroll` | `MeetingChangeEnrollEvent` | 自建 | — | [98781](https://developer.work.weixin.qq.com/document/path/98781) |
| `event.meeting_change.join_from_meeting_room` | `MeetingChangeJoinFromMeetingRoomEvent` | 自建 | — | [98393](https://developer.work.weixin.qq.com/document/path/98393) |
| `event.meeting_change.join_meeting` | `MeetingChangeJoinMeetingEvent` | 自建 | — | [98348](https://developer.work.weixin.qq.com/document/path/98348) |
| `event.meeting_change.join_meeting_before_host` | `MeetingChangeJoinMeetingBeforeHostEvent` | 自建 | — | [98353](https://developer.work.weixin.qq.com/document/path/98353) |
| `event.meeting_change.join_waiting_room` | `MeetingChangeJoinWaitingRoomEvent` | 自建 | — | [98354](https://developer.work.weixin.qq.com/document/path/98354) |
| `event.meeting_change.medium_upload` | `MeetingChangeMediumUploadEvent` | 自建 | — | [98775](https://developer.work.weixin.qq.com/document/path/98775) |
| `event.meeting_change.meeting_end` | `MeetingChangeMeetingEndEvent` | 自建 | — | [98337](https://developer.work.weixin.qq.com/document/path/98337) |
| `event.meeting_change.meeting_mute_all` | `MeetingChangeMeetingMuteAllEvent` | 自建 | — | [98341](https://developer.work.weixin.qq.com/document/path/98341) |
| `event.meeting_change.meeting_room_response` | `MeetingChangeMeetingRoomResponseEvent` | 自建 | — | [98783](https://developer.work.weixin.qq.com/document/path/98783) |
| `event.meeting_change.meeting_start` | `MeetingChangeMeetingStartEvent` | 自建 | — | [98333](https://developer.work.weixin.qq.com/document/path/98333) |
| `event.meeting_change.meeting_unmute_all` | `MeetingChangeMeetingUnmuteAllEvent` | 自建 | — | [98345](https://developer.work.weixin.qq.com/document/path/98345) |
| `event.meeting_change.modify_meeting` | `MeetingChangeModifyMeetingEvent` | 代开发、自建、第三方 | — | [99081](https://developer.work.weixin.qq.com/document/path/99081)、[97451](https://developer.work.weixin.qq.com/document/path/97451)、[97459](https://developer.work.weixin.qq.com/document/path/97459) |
| `event.meeting_change.move_to_waiting_room` | `MeetingChangeMoveToWaitingRoomEvent` | 自建 | — | [98394](https://developer.work.weixin.qq.com/document/path/98394) |
| `event.meeting_change.open_screen_share` | `MeetingChangeOpenScreenShareEvent` | 自建 | — | [98395](https://developer.work.weixin.qq.com/document/path/98395) |
| `event.meeting_change.pause_recording` | `MeetingChangePauseRecordingEvent` | 自建 | — | [98399](https://developer.work.weixin.qq.com/document/path/98399) |
| `event.meeting_change.pstn_status_update` | `MeetingChangePstnStatusUpdateEvent` | 自建 | — | [98774](https://developer.work.weixin.qq.com/document/path/98774) |
| `event.meeting_change.quit_meeting` | `MeetingChangeQuitMeetingEvent` | 自建 | — | [98352](https://developer.work.weixin.qq.com/document/path/98352) |
| `event.meeting_change.quit_waiting_room` | `MeetingChangeQuitWaitingRoomEvent` | 自建 | — | [98355](https://developer.work.weixin.qq.com/document/path/98355) |
| `event.meeting_change.recording_complete` | `MeetingChangeRecordingCompleteEvent` | 自建 | — | [98402](https://developer.work.weixin.qq.com/document/path/98402) |
| `event.meeting_change.resume_recording` | `MeetingChangeResumeRecordingEvent` | 自建 | — | [98400](https://developer.work.weixin.qq.com/document/path/98400) |
| `event.meeting_change.role_change` | `MeetingChangeRoleChangeEvent` | 自建 | — | [98397](https://developer.work.weixin.qq.com/document/path/98397) |
| `event.meeting_change.start_recording` | `MeetingChangeStartRecordingEvent` | 自建 | — | [98398](https://developer.work.weixin.qq.com/document/path/98398) |
| `event.meeting_change.stop_recording` | `MeetingChangeStopRecordingEvent` | 自建 | — | [98401](https://developer.work.weixin.qq.com/document/path/98401) |
| `event.meeting_change.webinar_role_change` | `MeetingChangeWebinarRoleChangeEvent` | 自建 | — | [98771](https://developer.work.weixin.qq.com/document/path/98771) |
| `event.meeting_change.webinar_warm_up_upload` | `MeetingChangeWebinarWarmUpUploadEvent` | 自建 | — | [98773](https://developer.work.weixin.qq.com/document/path/98773) |
| `event.meeting_statistics.start_meeting` | `MeetingStatisticsStartMeetingEvent` | 自建 | — | [99648](https://developer.work.weixin.qq.com/document/path/99648) |
| `event.modify_calendar` | `ModifyCalendarEvent` | 代开发、自建、第三方 | — | [97730](https://developer.work.weixin.qq.com/document/path/97730)、[97808](https://developer.work.weixin.qq.com/document/path/97808)、[97772](https://developer.work.weixin.qq.com/document/path/97772) |
| `event.modify_schedule` | `ModifyScheduleEvent` | 代开发、自建、第三方 | — | [97731](https://developer.work.weixin.qq.com/document/path/97731)、[97809](https://developer.work.weixin.qq.com/document/path/97809)、[97773](https://developer.work.weixin.qq.com/document/path/97773) |
| `event.msgaudit_notify` | `MsgauditNotifyEvent` | 自建 | — | [95039](https://developer.work.weixin.qq.com/document/path/95039) |
| `event.open_approval_change` | `OpenApprovalChangeEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468)、[90269](https://developer.work.weixin.qq.com/document/path/90269)、[97114](https://developer.work.weixin.qq.com/document/path/97114)、[93798](https://developer.work.weixin.qq.com/document/path/93798) |
| `event.pic_photo_or_album` | `PicPhotoOrAlbumEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.pic_sysphoto` | `PicSysphotoEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.pic_weixin` | `PicWeixinEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.program_notify` | `ProgramNotifyEvent` | 代开发、自建、第三方 | — | [99998](https://developer.work.weixin.qq.com/document/path/99998)、[99843](https://developer.work.weixin.qq.com/document/path/99843)、[100048](https://developer.work.weixin.qq.com/document/path/100048) |
| `event.public_email_change.receive_email` | `PublicEmailChangeReceiveEmailEvent` | 自建 | — | [100180](https://developer.work.weixin.qq.com/document/path/100180) |
| `event.reopen_inactive_agent` | `ReopenInactiveAgentEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.respond_schedule` | `RespondScheduleEvent` | 代开发、自建、第三方 | — | [98111](https://developer.work.weixin.qq.com/document/path/98111)、[98099](https://developer.work.weixin.qq.com/document/path/98099)、[98110](https://developer.work.weixin.qq.com/document/path/98110) |
| `event.scancode_push` | `ScancodePushEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.scancode_waitmsg` | `ScancodeWaitmsgEvent` | 代开发、自建、第三方 | 普通回复 | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.security.change_domain_ip` | `SecurityChangeDomainIpEvent` | 自建 | — | [100080](https://developer.work.weixin.qq.com/document/path/100080) |
| `event.share_agent_change` | `ShareAgentChangeEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.share_chain_change` | `ShareChainChangeEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.smart_sheet_change.add_filed` | `SmartSheetChangeAddFiledEvent` | 代开发、自建、第三方 | — | [100987](https://developer.work.weixin.qq.com/document/path/100987)、[101016](https://developer.work.weixin.qq.com/document/path/101016)、[101018](https://developer.work.weixin.qq.com/document/path/101018) |
| `event.smart_sheet_change.add_record` | `SmartSheetChangeAddRecordEvent` | 代开发、自建、第三方 | — | [100986](https://developer.work.weixin.qq.com/document/path/100986)、[101017](https://developer.work.weixin.qq.com/document/path/101017)、[101019](https://developer.work.weixin.qq.com/document/path/101019) |
| `event.smart_sheet_change.delete_filed` | `SmartSheetChangeDeleteFiledEvent` | 代开发、自建、第三方 | — | [100987](https://developer.work.weixin.qq.com/document/path/100987)、[101016](https://developer.work.weixin.qq.com/document/path/101016)、[101018](https://developer.work.weixin.qq.com/document/path/101018) |
| `event.smart_sheet_change.delete_record` | `SmartSheetChangeDeleteRecordEvent` | 代开发、自建、第三方 | — | [100986](https://developer.work.weixin.qq.com/document/path/100986)、[101017](https://developer.work.weixin.qq.com/document/path/101017)、[101019](https://developer.work.weixin.qq.com/document/path/101019) |
| `event.smart_sheet_change.update_filed` | `SmartSheetChangeUpdateFiledEvent` | 代开发、自建、第三方 | — | [100987](https://developer.work.weixin.qq.com/document/path/100987)、[101016](https://developer.work.weixin.qq.com/document/path/101016)、[101018](https://developer.work.weixin.qq.com/document/path/101018) |
| `event.smart_sheet_change.update_record` | `SmartSheetChangeUpdateRecordEvent` | 代开发、自建、第三方 | — | [100986](https://developer.work.weixin.qq.com/document/path/100986)、[101017](https://developer.work.weixin.qq.com/document/path/101017)、[101019](https://developer.work.weixin.qq.com/document/path/101019) |
| `event.submit_vip_account_approval` | `SubmitVipAccountApprovalEvent` | 自建 | — | [99876](https://developer.work.weixin.qq.com/document/path/99876) |
| `event.subscribe` | `SubscribeEvent` | 代开发、自建、第三方 | 普通回复 | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.switch_workbench_mode` | `SwitchWorkbenchModeEvent` | 代开发、自建、第三方 | — | [92535](https://developer.work.weixin.qq.com/document/path/92535)、[94620](https://developer.work.weixin.qq.com/document/path/94620)、[96454](https://developer.work.weixin.qq.com/document/path/96454) |
| `event.sys_approval_change` | `SysApprovalChangeEvent` | 代开发、自建、第三方 | — | [91815](https://developer.work.weixin.qq.com/document/path/91815)、[96508](https://developer.work.weixin.qq.com/document/path/96508)、[92633](https://developer.work.weixin.qq.com/document/path/92633) |
| `event.template_card_event` | `TemplateCardEvent` | 代开发、自建、第三方 | 卡片更新 | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.template_card_menu_event` | `TemplateCardMenuEvent` | 代开发、自建、第三方 | 普通回复 | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.unlicensed_notify` | `UnlicensedNotifyEvent` | 代开发、第三方 | — | [95716](https://developer.work.weixin.qq.com/document/path/95716)、[97195](https://developer.work.weixin.qq.com/document/path/97195) |
| `event.unsubscribe` | `UnsubscribeEvent` | 代开发、自建、第三方 | — | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.upload_media_job_finish` | `UploadMediaJobFinishEvent` | 代开发、自建、第三方 | — | [96219](https://developer.work.weixin.qq.com/document/path/96219)、[97126](https://developer.work.weixin.qq.com/document/path/97126)、[96488](https://developer.work.weixin.qq.com/document/path/96488) |
| `event.view` | `ViewEvent` | 代开发、自建、第三方 | 普通回复 | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.view_miniprogram` | `ViewMiniprogramEvent` | 代开发、自建、第三方 | 普通回复 | [90240](https://developer.work.weixin.qq.com/document/path/90240)、[90376](https://developer.work.weixin.qq.com/document/path/90376)、[96468](https://developer.work.weixin.qq.com/document/path/96468) |
| `event.wedrive_file_change.create_file` | `WedriveFileChangeCreateFileEvent` | 代开发、自建、第三方 | — | [97900](https://developer.work.weixin.qq.com/document/path/97900)、[97975](https://developer.work.weixin.qq.com/document/path/97975)、[97934](https://developer.work.weixin.qq.com/document/path/97934) |
| `event.wedrive_file_change.delete_file` | `WedriveFileChangeDeleteFileEvent` | 代开发、自建、第三方 | — | [97900](https://developer.work.weixin.qq.com/document/path/97900)、[97975](https://developer.work.weixin.qq.com/document/path/97975)、[97934](https://developer.work.weixin.qq.com/document/path/97934) |
| `event.wedrive_file_change.move_file` | `WedriveFileChangeMoveFileEvent` | 代开发、自建、第三方 | — | [97900](https://developer.work.weixin.qq.com/document/path/97900)、[97975](https://developer.work.weixin.qq.com/document/path/97975)、[97934](https://developer.work.weixin.qq.com/document/path/97934) |
| `event.wedrive_file_change.rename_file` | `WedriveFileChangeRenameFileEvent` | 代开发、自建、第三方 | — | [97900](https://developer.work.weixin.qq.com/document/path/97900)、[97975](https://developer.work.weixin.qq.com/document/path/97975)、[97934](https://developer.work.weixin.qq.com/document/path/97934) |
| `event.wedrive_file_change.update_file` | `WedriveFileChangeUpdateFileEvent` | 代开发、自建、第三方 | — | [97900](https://developer.work.weixin.qq.com/document/path/97900)、[97975](https://developer.work.weixin.qq.com/document/path/97975)、[97934](https://developer.work.weixin.qq.com/document/path/97934) |
| `event.wedrive_insufficient_capacity` | `WedriveInsufficientCapacityEvent` | 代开发、自建、第三方 | — | [97898](https://developer.work.weixin.qq.com/document/path/97898)、[97972](https://developer.work.weixin.qq.com/document/path/97972)、[97932](https://developer.work.weixin.qq.com/document/path/97932) |
| `event.wedrive_space_change.dismiss_space` | `WedriveSpaceChangeDismissSpaceEvent` | 代开发、自建、第三方 | — | [97899](https://developer.work.weixin.qq.com/document/path/97899)、[97973](https://developer.work.weixin.qq.com/document/path/97973)、[97933](https://developer.work.weixin.qq.com/document/path/97933)、[97901](https://developer.work.weixin.qq.com/document/path/97901)、[97976](https://developer.work.weixin.qq.com/document/path/97976)、[97935](https://developer.work.weixin.qq.com/document/path/97935) |
| `event.wedrive_space_change.space_member_change` | `WedriveSpaceChangeSpaceMemberChangeEvent` | 代开发、自建、第三方 | — | [97902](https://developer.work.weixin.qq.com/document/path/97902)、[97977](https://developer.work.weixin.qq.com/document/path/97977)、[97936](https://developer.work.weixin.qq.com/document/path/97936) |
| `event.wedrive_space_change.space_security_settings_change` | `WedriveSpaceChangeSpaceSecuritySettingsChangeEvent` | 代开发、自建、第三方 | — | [97903](https://developer.work.weixin.qq.com/document/path/97903)、[97978](https://developer.work.weixin.qq.com/document/path/97978)、[97937](https://developer.work.weixin.qq.com/document/path/97937) |
| `message.image` | `ImageMessage` | 代开发、自建、第三方 | 普通回复 | [90239](https://developer.work.weixin.qq.com/document/path/90239)、[90375](https://developer.work.weixin.qq.com/document/path/90375)、[96467](https://developer.work.weixin.qq.com/document/path/96467) |
| `message.link` | `LinkMessage` | 代开发、自建、第三方 | 普通回复 | [90239](https://developer.work.weixin.qq.com/document/path/90239)、[90375](https://developer.work.weixin.qq.com/document/path/90375)、[96467](https://developer.work.weixin.qq.com/document/path/96467) |
| `message.location` | `LocationMessage` | 代开发、自建、第三方 | 普通回复 | [90239](https://developer.work.weixin.qq.com/document/path/90239)、[90375](https://developer.work.weixin.qq.com/document/path/90375)、[96467](https://developer.work.weixin.qq.com/document/path/96467) |
| `message.text` | `TextMessage` | 代开发、自建、第三方 | 普通回复 | [90239](https://developer.work.weixin.qq.com/document/path/90239)、[90375](https://developer.work.weixin.qq.com/document/path/90375)、[96467](https://developer.work.weixin.qq.com/document/path/96467) |
| `message.video` | `VideoMessage` | 代开发、自建、第三方 | 普通回复 | [90239](https://developer.work.weixin.qq.com/document/path/90239)、[90375](https://developer.work.weixin.qq.com/document/path/90375)、[96467](https://developer.work.weixin.qq.com/document/path/96467) |
| `message.voice` | `VoiceMessage` | 代开发、自建、第三方 | 普通回复 | [90239](https://developer.work.weixin.qq.com/document/path/90239)、[90375](https://developer.work.weixin.qq.com/document/path/90375)、[96467](https://developer.work.weixin.qq.com/document/path/96467) |
| `suite.approve_special_auth` | `SuiteApproveSpecialAuthEvent` | 代开发、第三方 | — | [98959](https://developer.work.weixin.qq.com/document/path/98959)、[98962](https://developer.work.weixin.qq.com/document/path/98962) |
| `suite.batch_job_result` | `SuiteBatchJobResultEvent` | 第三方 | — | [94956](https://developer.work.weixin.qq.com/document/path/94956) |
| `suite.cancel_auth` | `SuiteCancelAuthEvent` | 代开发、第三方 | — | [100964](https://developer.work.weixin.qq.com/document/path/100964)、[100965](https://developer.work.weixin.qq.com/document/path/100965)、[97086](https://developer.work.weixin.qq.com/document/path/97086)、[99680](https://developer.work.weixin.qq.com/document/path/99680) |
| `suite.cancel_order` | `SuiteCancelOrderEvent` | 代开发、第三方 | — | [99353](https://developer.work.weixin.qq.com/document/path/99353)、[99392](https://developer.work.weixin.qq.com/document/path/99392) |
| `suite.cancel_special_auth` | `SuiteCancelSpecialAuthEvent` | 代开发、第三方 | — | [98959](https://developer.work.weixin.qq.com/document/path/98959)、[98962](https://developer.work.weixin.qq.com/document/path/98962) |
| `suite.change_auth` | `SuiteChangeAuthEvent` | 代开发、第三方 | — | [100964](https://developer.work.weixin.qq.com/document/path/100964)、[100965](https://developer.work.weixin.qq.com/document/path/100965)、[97086](https://developer.work.weixin.qq.com/document/path/97086)、[99680](https://developer.work.weixin.qq.com/document/path/99680)、[99487](https://developer.work.weixin.qq.com/document/path/99487)、[99401](https://developer.work.weixin.qq.com/document/path/99401) |
| `suite.change_contact.create_party` | `SuiteChangeContactCreatePartyEvent` | 第三方 | — | [90640](https://developer.work.weixin.qq.com/document/path/90640)、[92655](https://developer.work.weixin.qq.com/document/path/92655) |
| `suite.change_contact.create_user` | `SuiteChangeContactCreateUserEvent` | 第三方 | — | [90639](https://developer.work.weixin.qq.com/document/path/90639)、[92654](https://developer.work.weixin.qq.com/document/path/92654) |
| `suite.change_contact.delete_party` | `SuiteChangeContactDeletePartyEvent` | 第三方 | — | [90640](https://developer.work.weixin.qq.com/document/path/90640)、[92655](https://developer.work.weixin.qq.com/document/path/92655) |
| `suite.change_contact.delete_user` | `SuiteChangeContactDeleteUserEvent` | 第三方 | — | [90639](https://developer.work.weixin.qq.com/document/path/90639)、[92654](https://developer.work.weixin.qq.com/document/path/92654) |
| `suite.change_contact.update_party` | `SuiteChangeContactUpdatePartyEvent` | 第三方 | — | [90640](https://developer.work.weixin.qq.com/document/path/90640)、[92655](https://developer.work.weixin.qq.com/document/path/92655) |
| `suite.change_contact.update_tag` | `SuiteChangeContactUpdateTagEvent` | 第三方 | — | [90641](https://developer.work.weixin.qq.com/document/path/90641)、[92656](https://developer.work.weixin.qq.com/document/path/92656) |
| `suite.change_contact.update_user` | `SuiteChangeContactUpdateUserEvent` | 第三方 | — | [90639](https://developer.work.weixin.qq.com/document/path/90639)、[92654](https://developer.work.weixin.qq.com/document/path/92654) |
| `suite.change_editon` | `SuiteChangeEditonEvent` | 第三方 | — | [91933](https://developer.work.weixin.qq.com/document/path/91933) |
| `suite.change_external_chat.create` | `SuiteChangeExternalChatCreateEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_chat.dismiss` | `SuiteChangeExternalChatDismissEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_chat.update` | `SuiteChangeExternalChatUpdateEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_contact.add_external_contact` | `SuiteChangeExternalContactAddExternalContactEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277)、[99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.change_external_contact.add_half_external_contact` | `SuiteChangeExternalContactAddHalfExternalContactEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_contact.del_external_contact` | `SuiteChangeExternalContactDelExternalContactEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_contact.del_follow_user` | `SuiteChangeExternalContactDelFollowUserEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_contact.edit_external_contact` | `SuiteChangeExternalContactEditExternalContactEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_contact.transfer_fail` | `SuiteChangeExternalContactTransferFailEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_tag.create` | `SuiteChangeExternalTagCreateEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_tag.delete` | `SuiteChangeExternalTagDeleteEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_tag.shuffle` | `SuiteChangeExternalTagShuffleEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_external_tag.update` | `SuiteChangeExternalTagUpdateEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.change_order` | `SuiteChangeOrderEvent` | 代开发、第三方 | — | [91930](https://developer.work.weixin.qq.com/document/path/91930)、[99388](https://developer.work.weixin.qq.com/document/path/99388) |
| `suite.change_school_contact.create_department` | `SuiteChangeSchoolContactCreateDepartmentEvent` | 第三方 | — | [92050](https://developer.work.weixin.qq.com/document/path/92050) |
| `suite.change_school_contact.create_parent` | `SuiteChangeSchoolContactCreateParentEvent` | 第三方 | — | [92051](https://developer.work.weixin.qq.com/document/path/92051) |
| `suite.change_school_contact.create_student` | `SuiteChangeSchoolContactCreateStudentEvent` | 第三方 | — | [92051](https://developer.work.weixin.qq.com/document/path/92051) |
| `suite.change_school_contact.delete_department` | `SuiteChangeSchoolContactDeleteDepartmentEvent` | 第三方 | — | [92050](https://developer.work.weixin.qq.com/document/path/92050) |
| `suite.change_school_contact.delete_parent` | `SuiteChangeSchoolContactDeleteParentEvent` | 第三方 | — | [92051](https://developer.work.weixin.qq.com/document/path/92051) |
| `suite.change_school_contact.delete_student` | `SuiteChangeSchoolContactDeleteStudentEvent` | 第三方 | — | [92051](https://developer.work.weixin.qq.com/document/path/92051) |
| `suite.change_school_contact.subscribe` | `SuiteChangeSchoolContactSubscribeEvent` | 第三方 | — | [92051](https://developer.work.weixin.qq.com/document/path/92051) |
| `suite.change_school_contact.unsubscribe` | `SuiteChangeSchoolContactUnsubscribeEvent` | 第三方 | — | [92051](https://developer.work.weixin.qq.com/document/path/92051) |
| `suite.change_school_contact.update_department` | `SuiteChangeSchoolContactUpdateDepartmentEvent` | 第三方 | — | [92050](https://developer.work.weixin.qq.com/document/path/92050) |
| `suite.change_school_contact.update_parent` | `SuiteChangeSchoolContactUpdateParentEvent` | 第三方 | — | [92051](https://developer.work.weixin.qq.com/document/path/92051) |
| `suite.change_school_contact.update_student` | `SuiteChangeSchoolContactUpdateStudentEvent` | 第三方 | — | [92051](https://developer.work.weixin.qq.com/document/path/92051) |
| `suite.change_school_contact_batch` | `SuiteChangeSchoolContactBatchEvent` | 第三方 | — | [97281](https://developer.work.weixin.qq.com/document/path/97281) |
| `suite.chat_archive_audit_approved_single` | `SuiteChatArchiveAuditApprovedSingleEvent` | 代开发、第三方 | — | [99532](https://developer.work.weixin.qq.com/document/path/99532)、[99681](https://developer.work.weixin.qq.com/document/path/99681) |
| `suite.chat_archive_export_finished` | `SuiteChatArchiveExportFinishedEvent` | 代开发、第三方 | — | [99620](https://developer.work.weixin.qq.com/document/path/99620)、[99679](https://developer.work.weixin.qq.com/document/path/99679) |
| `suite.conversation_new_message` | `SuiteConversationNewMessageEvent` | 代开发、第三方 | — | [97085](https://developer.work.weixin.qq.com/document/path/97085)、[99682](https://developer.work.weixin.qq.com/document/path/99682) |
| `suite.corp_arch_auth` | `SuiteCorpArchAuthEvent` | 第三方 | — | [97378](https://developer.work.weixin.qq.com/document/path/97378) |
| `suite.create_auth` | `SuiteCreateAuthEvent` | 代开发、第三方 | — | [100964](https://developer.work.weixin.qq.com/document/path/100964)、[100965](https://developer.work.weixin.qq.com/document/path/100965)、[97086](https://developer.work.weixin.qq.com/document/path/97086)、[99680](https://developer.work.weixin.qq.com/document/path/99680)、[99401](https://developer.work.weixin.qq.com/document/path/99401) |
| `suite.customer_acquisition.balance_exhausted` | `SuiteCustomerAcquisitionBalanceExhaustedEvent` | 第三方 | — | [97402](https://developer.work.weixin.qq.com/document/path/97402)、[99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.balance_increased` | `SuiteCustomerAcquisitionBalanceIncreasedEvent` | 第三方 | — | [97402](https://developer.work.weixin.qq.com/document/path/97402)、[99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.balance_low` | `SuiteCustomerAcquisitionBalanceLowEvent` | 第三方 | — | [97402](https://developer.work.weixin.qq.com/document/path/97402)、[99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.change_price` | `SuiteCustomerAcquisitionChangePriceEvent` | 第三方 | — | [99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.customer_start_chat` | `SuiteCustomerAcquisitionCustomerStartChatEvent` | 第三方 | — | [97402](https://developer.work.weixin.qq.com/document/path/97402)、[99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.delete_link` | `SuiteCustomerAcquisitionDeleteLinkEvent` | 第三方 | — | [97402](https://developer.work.weixin.qq.com/document/path/97402)、[99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.friend_request` | `SuiteCustomerAcquisitionFriendRequestEvent` | 第三方 | — | [97402](https://developer.work.weixin.qq.com/document/path/97402)、[99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.link_unavailable` | `SuiteCustomerAcquisitionLinkUnavailableEvent` | 第三方 | — | [97402](https://developer.work.weixin.qq.com/document/path/97402)、[99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.message_from_customer` | `SuiteCustomerAcquisitionMessageFromCustomerEvent` | 第三方 | — | [97402](https://developer.work.weixin.qq.com/document/path/97402)、[99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.open_profile` | `SuiteCustomerAcquisitionOpenProfileEvent` | 第三方 | — | [97402](https://developer.work.weixin.qq.com/document/path/97402)、[99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.quota_expire_soon` | `SuiteCustomerAcquisitionQuotaExpireSoonEvent` | 第三方 | — | [97402](https://developer.work.weixin.qq.com/document/path/97402) |
| `suite.customer_acquisition.service_balance_consumed` | `SuiteCustomerAcquisitionServiceBalanceConsumedEvent` | 第三方 | — | [99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.service_balance_exhausted` | `SuiteCustomerAcquisitionServiceBalanceExhaustedEvent` | 第三方 | — | [99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition.service_balance_low` | `SuiteCustomerAcquisitionServiceBalanceLowEvent` | 第三方 | — | [99485](https://developer.work.weixin.qq.com/document/path/99485) |
| `suite.customer_acquisition_permit_change` | `SuiteCustomerAcquisitionPermitChangeEvent` | 第三方 | — | [92277](https://developer.work.weixin.qq.com/document/path/92277) |
| `suite.hit_keyword` | `SuiteHitKeywordEvent` | 代开发、第三方 | — | [97244](https://developer.work.weixin.qq.com/document/path/97244)、[99683](https://developer.work.weixin.qq.com/document/path/99683) |
| `suite.open_order` | `SuiteOpenOrderEvent` | 代开发、第三方 | — | [91929](https://developer.work.weixin.qq.com/document/path/91929)、[99387](https://developer.work.weixin.qq.com/document/path/99387) |
| `suite.pay_for_app_success` | `SuitePayForAppSuccessEvent` | 代开发、第三方 | — | [91931](https://developer.work.weixin.qq.com/document/path/91931)、[99389](https://developer.work.weixin.qq.com/document/path/99389) |
| `suite.refund` | `SuiteRefundEvent` | 代开发、第三方 | — | [91932](https://developer.work.weixin.qq.com/document/path/91932)、[99390](https://developer.work.weixin.qq.com/document/path/99390) |
| `suite.reset_permanent_code` | `SuiteResetPermanentCodeEvent` | 代开发、第三方 | — | [94758](https://developer.work.weixin.qq.com/document/path/94758)、[97175](https://developer.work.weixin.qq.com/document/path/97175) |
| `suite.share_agent_change` | `SuiteShareAgentChangeEvent` | 第三方 | — | [93373](https://developer.work.weixin.qq.com/document/path/93373) |
| `suite.share_chain_change` | `SuiteShareChainChangeEvent` | 第三方 | — | [93373](https://developer.work.weixin.qq.com/document/path/93373) |
| `suite.suite_ticket` | `SuiteTicket` | 代开发、第三方 | — | [90628](https://developer.work.weixin.qq.com/document/path/90628)、[97173](https://developer.work.weixin.qq.com/document/path/97173) |
| `model.model_ticket` | `ModelTicket` | 型号 | — | [96053](https://developer.work.weixin.qq.com/document/path/96053)、[96062](https://developer.work.weixin.qq.com/document/path/96062) |

#### 被动回复

从 `wechat_sdk_python.work.callback.replies` 导入回复类。整卡更新使用 `UpdateTemplateCardReply(template_card=卡片对象)`，按钮更新仅限按钮交互、投票选择和多项选择型卡片。

| 消息类型或卡片子类型 | 回复或卡片模型 | 类别 | 官方文档 |
| --- | --- | --- | --- |
| `text` | `TextReply` | 普通回复 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
| `image` | `ImageReply` | 普通回复 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
| `voice` | `VoiceReply` | 普通回复 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
| `video` | `VideoReply` | 普通回复 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
| `news` | `NewsReply` | 普通回复 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
| `update_button` | `UpdateButtonReply` | 卡片更新 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
| `update_template_card.text_notice` | `TextNoticeCard` | 卡片更新 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
| `update_template_card.news_notice` | `NewsNoticeCard` | 卡片更新 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
| `update_template_card.button_interaction` | `ButtonCard` | 卡片更新 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
| `update_template_card.vote_interaction` | `VoteCard` | 卡片更新 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
| `update_template_card.multiple_interaction` | `MultipleCard` | 卡片更新 | [90241](https://developer.work.weixin.qq.com/document/path/90241)、[90377](https://developer.work.weixin.qq.com/document/path/90377)、[96469](https://developer.work.weixin.qq.com/document/path/96469) |
