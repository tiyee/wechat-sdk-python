# 微信公众号服务端 API 文档索引

核对日期：2026-11-25。收录官方导航中的 135 个接口页面，按官方导航分类；名称中括号内为二级分类。

来源：[公众号服务端 API 首页](https://developers.weixin.qq.com/doc/subscription/api/)及[官方导航目录](https://developers.weixin.qq.com/doc/subscription/api/SUMMARY.md)。已逐页核对 HTML 页面提供的 Markdown 地址，并检查页面中指向该目录的链接。

## 目录页面

| 页面 | HTML | Markdown |
| --- | --- | --- |
| API 首页 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/index.md) |
| 导航目录 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/SUMMARY.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/SUMMARY.md) |

## 基础接口

| 接口 | HTML | Markdown |
| --- | --- | --- |
| 获取接口调用凭据 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/base/api_getaccesstoken.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/base/api_getaccesstoken.md) |
| 获取稳定版接口调用凭据 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/base/api_getstableaccesstoken.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/base/api_getstableaccesstoken.md) |
| 网络通信检测 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/base/api_callbackcheck.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/base/api_callbackcheck.md) |
| 获取微信API服务器IP | [HTML](https://developers.weixin.qq.com/doc/subscription/api/base/api_getapidomainip.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/base/api_getapidomainip.md) |
| 获取微信推送服务器IP | [HTML](https://developers.weixin.qq.com/doc/subscription/api/base/api_getcallbackip.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/base/api_getcallbackip.md) |

## openApi管理

| 接口 | HTML | Markdown |
| --- | --- | --- |
| 重置API调用次数 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_clearquota.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_clearquota.md) |
| 查询API调用额度 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_getapiquota.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_getapiquota.md) |
| 查询rid信息 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_getridinfo.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_getridinfo.md) |
| 使用AppSecret重置API调用次数 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_clearquotabyappsecret.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_clearquotabyappsecret.md) |
| 重置指定API调用次数 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_clearapiquota.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/apimanage/api_clearapiquota.md) |

## 自定义菜单

| 接口 | HTML | Markdown |
| --- | --- | --- |
| 创建自定义菜单 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_createcustommenu.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_createcustommenu.md) |
| 查询自定义菜单信息 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_getcurrentselfmenuinfo.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_getcurrentselfmenuinfo.md) |
| 获取自定义菜单配置 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_getmenu.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_getmenu.md) |
| 删除自定义菜单 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_deletemenu.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_deletemenu.md) |
| 创建个性化菜单 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_addconditionalmenu.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_addconditionalmenu.md) |
| 删除个性化菜单 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_deleteconditionalmenu.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_deleteconditionalmenu.md) |
| 测试个性化菜单匹配结果 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_trymatchmenu.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/custommenu/api_trymatchmenu.md) |

## 基础消息

| 接口 | HTML | Markdown |
| --- | --- | --- |
| 上传发表内容中的图片（群发消息） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_uploadimage.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_uploadimage.md) |
| 删除群发消息（群发消息） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_deletemassmsg.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_deletemassmsg.md) |
| 获取群发速度（群发消息） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_getspeed.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_getspeed.md) |
| 查询群发消息发送状态（群发消息） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_massmsgget.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_massmsgget.md) |
| 预览消息（群发消息） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_preview.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_preview.md) |
| 根据标签群发消息（群发消息） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_sendall.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_sendall.md) |
| 设置群发速度（群发消息） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_setspeed.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_setspeed.md) |
| 上传图文消息素材（群发消息） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_uploadnewsmsg.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/notify/message/api_uploadnewsmsg.md) |
| 发送一次性订阅消息（一次性订阅消息） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/notify/subscribe/api_templatesubscribe.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/notify/subscribe/api_templatesubscribe.md) |
| 获取自动回复规则（自动回复） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/notify/autoreplies/api_getcurrentautoreplyinfo.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/notify/autoreplies/api_getcurrentautoreplyinfo.md) |

## 素材管理

| 接口 | HTML | Markdown |
| --- | --- | --- |
| 获取永久素材（永久素材） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_getmaterial.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_getmaterial.md) |
| 获取永久素材总数（永久素材） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_getmaterialcount.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_getmaterialcount.md) |
| 获取永久素材列表（永久素材） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_batchgetmaterial.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_batchgetmaterial.md) |
| 上传发表内容中的图片（永久素材） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_uploadimage.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_uploadimage.md) |
| 上传永久素材（永久素材） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_addmaterial.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_addmaterial.md) |
| 删除永久素材（永久素材） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_delmaterial.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/material/permanent/api_delmaterial.md) |
| 获取临时素材（临时素材） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/material/temporary/api_getmedia.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/material/temporary/api_getmedia.md) |
| 新增临时素材（临时素材） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/material/temporary/api_uploadtempmedia.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/material/temporary/api_uploadtempmedia.md) |
| 获取高清语音素材（临时素材） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/material/temporary/api_gethdvoice.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/material/temporary/api_gethdvoice.md) |

## 草稿管理与商品卡片

| 接口 | HTML | Markdown |
| --- | --- | --- |
| 草稿箱开关设置（草稿管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_switch.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_switch.md) |
| 更新草稿（草稿管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_update.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_update.md) |
| 获取草稿列表（草稿管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_batchget.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_batchget.md) |
| 新增草稿（草稿管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_add.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_add.md) |
| 获取草稿的总数（草稿管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_count.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_count.md) |
| 删除草稿（草稿管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_delete.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_draft_delete.md) |
| 获取草稿详情（草稿管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_getdraft.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/draftbox/draftmanage/api_getdraft.md) |
| 获取商品卡片的DOM结构（商品卡片） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/draftbox/shop/api_ecsgetproductcardinfo.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/draftbox/shop/api_ecsgetproductcardinfo.md) |

## 留言管理

| 接口 | HTML | Markdown |
| --- | --- | --- |
| 打开已群发文章评论 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/leaving/api_openarticlecomment.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/leaving/api_openarticlecomment.md) |
| 查看指定文章的评论数据 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/leaving/api_listcomment.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/leaving/api_listcomment.md) |
| 关闭已群发文章评论 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/leaving/api_closecomment.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/leaving/api_closecomment.md) |
| 评论标记精选 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/leaving/api_electcomment.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/leaving/api_electcomment.md) |
| 评论取消精选 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/leaving/api_unelectcomment.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/leaving/api_unelectcomment.md) |
| 删除评论 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/leaving/api_delcomment.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/leaving/api_delcomment.md) |
| 回复评论 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/leaving/api_replycomment.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/leaving/api_replycomment.md) |
| 删除回复 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/leaving/api_delreplycomment.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/leaving/api_delreplycomment.md) |

## 发布能力

| 接口 | HTML | Markdown |
| --- | --- | --- |
| 获取已发布的消息列表 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_batchget.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_batchget.md) |
| 删除发布文章 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublishdelete.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublishdelete.md) |
| 发布状态查询 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_get.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_get.md) |
| 获取已发布图文信息 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublishgetarticle.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublishgetarticle.md) |
| 发布草稿 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_submit.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/public/api_freepublish_submit.md) |

## 用户管理

| 接口 | HTML | Markdown |
| --- | --- | --- |
| 获取标签下粉丝列表（标签管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_gettagfans.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_gettagfans.md) |
| 获取标签（标签管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_gettags.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_gettags.md) |
| 创建标签（标签管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_createtag.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_createtag.md) |
| 编辑标签（标签管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_updatetag.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_updatetag.md) |
| 删除标签（标签管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_deletetag.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_deletetag.md) |
| 批量为用户取消标签（标签管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_batchuntagging.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_batchuntagging.md) |
| 批量为用户打标签（标签管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_batchtagging.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_batchtagging.md) |
| 获取用户的标签列表（标签管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_gettagidlist.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/usermanage/tag/api_gettagidlist.md) |
| 取消拉黑用户（用户信息） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_batchunblacklist.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_batchunblacklist.md) |
| 获取公众号的黑名单列表（用户信息） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_getblacklist.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_getblacklist.md) |
| 获取用户基本信息（用户信息） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_userinfo.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_userinfo.md) |
| 批量获取用户基本信息（用户信息） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_batchuserinfo.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_batchuserinfo.md) |
| 获取关注用户列表（用户信息） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_getfans.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_getfans.md) |
| 拉黑用户（用户信息） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_batchblacklist.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_batchblacklist.md) |
| 设置用户备注名（用户信息） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_updateremark.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/usermanage/userinfo/api_updateremark.md) |
| 转换openid（转换openid） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/usermanage/changeopenid/api_changeopenid.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/usermanage/changeopenid/api_changeopenid.md) |

## 客服消息

| 接口 | HTML | Markdown |
| --- | --- | --- |
| 设置客服头像（客服管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_uploadkfheadimg.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_uploadkfheadimg.md) |
| 删除客服账号（客服管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_delkfaccount.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_delkfaccount.md) |
| 邀请绑定客服账号（客服管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_invitekfworker.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_invitekfworker.md) |
| 获取所有客服账号（客服管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_getkflist.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_getkflist.md) |
| 添加客服账号（客服管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_addkfaccount.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_addkfaccount.md) |
| 获取在线客服列表（客服管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_getonlinekflist.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_getonlinekflist.md) |
| 修改客服账号（客服管理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_updatekfaccount.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/customer/servicermanage/api_updatekfaccount.md) |
| 获取客服会话列表（会话控制） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_getkfsessionlist.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_getkfsessionlist.md) |
| 关闭会话（会话控制） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_closesession.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_closesession.md) |
| 创建会话（会话控制） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_createkfsession.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_createkfsession.md) |
| 获取客户会话状态（会话控制） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_getkfsession.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_getkfsession.md) |
| 获取未接入会话列表（会话控制） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_getwaitcase.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/customer/messctrl/api_getwaitcase.md) |
| 获取聊天记录（客服消息） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/customer/message/api_getmsglist.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/customer/message/api_getmsglist.md) |
| 客服输入状态（客服消息） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/customer/message/api_typing.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/customer/message/api_typing.md) |
| 发送客服消息（客服消息） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/customer/message/api_sendcustommessage.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/customer/message/api_sendcustommessage.md) |

## 数据统计

| 接口 | HTML | Markdown |
| --- | --- | --- |
| 获取用户增减数据（用户数据） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/wedata/user/api_getusersummary.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/wedata/user/api_getusersummary.md) |
| 获取累计用户数据（用户数据） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/wedata/user/api_getusercumulate.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/wedata/user/api_getusercumulate.md) |
| 获取图文群发每日数据（图文数据） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticlesummary.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticlesummary.md) |
| 获取图文阅读分时数据（图文数据） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getuserreadhour.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getuserreadhour.md) |
| 获取图文转发分时数据（图文数据） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getusersharehour.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getusersharehour.md) |
| 获取图文阅读概况数据（图文数据） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getuserread.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getuserread.md) |
| 获取图文群发总数据（图文数据） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticletotal.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticletotal.md) |
| 获取图文转发概况数据（图文数据） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getusershare.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getusershare.md) |
| 获取发表内容每日阅读数据（图文数据） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticleread.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticleread.md) |
| 获取发表内容每日分享数据（图文数据） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticleshare.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticleshare.md) |
| 获取发表内容概况总数据（图文数据） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getbizsummary.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getbizsummary.md) |
| 获取发表内容发表详细数据（图文数据） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticletotaldetail.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/wedata/news/api_getarticletotaldetail.md) |
| 获取消息发送概况数据（消息数据） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsg.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsg.md) |
| 获取消息发送月数据（消息数据） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgmonth.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgmonth.md) |
| 获取消息发送分布周数据（消息数据） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgdistweek.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgdistweek.md) |
| 获取消息发送分布月数据（消息数据） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgdistmonth.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgdistmonth.md) |
| 获取消息发送分时数据（消息数据） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsghour.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsghour.md) |
| 获取消息发送周数据（消息数据） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgweek.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgweek.md) |
| 获取消息发送分布数据（消息数据） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgdist.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/wedata/mess/api_getupstreammsgdist.md) |
| 获取被动回复概要数据（接口数据） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/wedata/api/api_getinterfacesummary.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/wedata/api/api_getinterfacesummary.md) |
| 获取被动回复分布数据（接口数据） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/wedata/api/api_getinterfacesummaryhour.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/wedata/api/api_getinterfacesummaryhour.md) |

## 网页开发

| 接口 | HTML | Markdown |
| --- | --- | --- |
| 获取sdk临时票据（JS-SDK） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/webdev/js/api_getticket.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/webdev/js/api_getticket.md) |

## 智能接口

| 接口 | HTML | Markdown |
| --- | --- | --- |
| 微信翻译（开放接口） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ai/api_translatecontent.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ai/api_translatecontent.md) |
| 上传语音文件（开放接口） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ai/api_addvoicetorecofortext.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ai/api_addvoicetorecofortext.md) |
| 获取语音识别结果（开放接口） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ai/api_queryrecoresultfortext.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ai/api_queryrecoresultfortext.md) |
| 菜单识别（OCR识别） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_menuocr.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_menuocr.md) |
| 通用印刷体识别（OCR识别） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_commocr.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_commocr.md) |
| 行驶证识别（OCR识别） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_drivingocr.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_drivingocr.md) |
| 银行卡识别（OCR识别） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_bankcardocr.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_bankcardocr.md) |
| 营业执照识别（OCR识别） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_bizlicenseocr.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_bizlicenseocr.md) |
| 驾驶证识别（OCR识别） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_drivinglicenseocr.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_drivinglicenseocr.md) |
| 身份证识别（OCR识别） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_idcardocr.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/openpoc/ocr/api_idcardocr.md) |
| 图片智能裁剪（图像处理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/openpoc/image/api_imgaicrop.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/openpoc/image/api_imgaicrop.md) |
| 二维码/条码识别（图像处理） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/openpoc/image/api_imgqrcode.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/openpoc/image/api_imgqrcode.md) |

## 微信门店

| 接口 | HTML | Markdown |
| --- | --- | --- |
| 拉取门店小程序类目（门店小程序） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_getwxastorecatelist.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_getwxastorecatelist.md) |
| 创建门店小程序（门店小程序） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_applywxastore.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_applywxastore.md) |
| 获取门店小程序审核结果（门店小程序） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_getwxastoreauditinfo.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_getwxastoreauditinfo.md) |
| 修改门店小程序信息（门店小程序） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_modifywxastore.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_modifywxastore.md) |
| 获取省市区信息（门店小程序） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_getdistrictlist.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_getdistrictlist.md) |
| 搜索门店地图信息（门店小程序） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_poilistsearch.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_poilistsearch.md) |
| 新增门店（门店小程序） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_addentityshop.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_addentityshop.md) |
| 获取门店详情（门店小程序） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newgetpoi.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newgetpoi.md) |
| 获取门店列表（门店小程序） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newgetpoilist.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newgetpoilist.md) |
| 删除门店（门店小程序） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newdelpoi.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newdelpoi.md) |
| 更新门店信息（门店小程序） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newupdatepoi.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_newupdatepoi.md) |
| 在地图中创建门店（门店小程序） | [HTML](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_createnewpoid.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/stores/miniapp/api_createnewpoid.md) |

## 微信就医助手

| 接口 | HTML | Markdown |
| --- | --- | --- |
| 消息推送接口 | [HTML](https://developers.weixin.qq.com/doc/subscription/api/medicalassistant/api_cityservice_sendchannelmsg.html) | [Markdown](https://developers.weixin.qq.com/doc/subscription/api/medicalassistant/api_cityservice_sendchannelmsg.md) |
