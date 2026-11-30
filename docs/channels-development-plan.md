# 微信视频号 SDK 开发计划

`ChannelsClient` 已接入 **49 个服务端接口，分布在 14 个资源模块**。截至 2026 年 11 月 25 日，官方索引列出基础接口 10 个、视频号助手接口 20 个、本地生活接口 19 个。运行 `uv run pytest tests/test_channels.py` 可离线验证下列入口。罗盘接口暂沿用客户端的 token 注入方式，仍待有权限的账号验证鉴权。[微信视频号官方索引](https://developers.weixin.qq.com/doc/channels/api/index.md) · [ChannelsClient](../src/wechat_sdk/channels/client.py)

## 文档路径与公开入口

以 `src/wechat_sdk/channels/api/` 为代码根目录。文档地址先匹配较长的前缀 `/doc/channels/api/channels/`，其余地址去掉 `/doc/channels/api/`。剩余路径的末段去掉扩展名及 `api_` 前缀，作为 Python 接口方法名。倒数第二段作为文件名，更前的目录保留为子包。客户端属性按同一层级挂载。

| 官方文档路径（相对于 `/doc/channels/`） | 目标文件 | 计划调用方式 |
| --- | --- | --- |
| `api/basic/api_getaccesstoken.md` | `basic.py` | `client.basic.getaccesstoken()` |
| `api/channels/livedashboard/api_getlivedata.md` | `livedashboard.py` | `client.livedashboard.getlivedata(export_id=...)` |
| `api/locallife/useing/api_consumevoucher.md` | `locallife/useing.py` | `client.locallife.useing.consumevoucher(...)` |

本地生活的 `useing` 和 `automatically` 保留官方目录拼写。HTTP 路径独立取自详情页，例如核销方法归入 `locallife/useing.py`，实际发送到 `/channels/ec/voucher/consume`。[核销用户的团购优惠](https://developers.weixin.qq.com/doc/channels/api/locallife/useing/api_consumevoucher.md)

## 开发顺序与验收场景

| 阶段 | 目标模块 | 接口数 | 使用模拟微信响应的验收场景 |
| --- | --- | ---: | --- |
| 1 · 凭据与诊断 | `basic` | 10 | 分别取得普通和稳定版 token，核对普通版的查询串与稳定版的 JSON 请求体。分别验证按接口与按账号重置额度，以及使用 AppSecret 重置的凭据来源。 |
| 2 · 直播与橱窗 | `live`、`livedashboard`、`windowproduct` | 8 | 查询直播与预约记录。按日期取大屏直播列表，用返回的 `live_items[].export_id` 查询大屏数据。使用不同于调用账号的店铺 `appid` 完成橱窗上架、列表、详情与下架。 |
| 3 · 留资与罗盘 | `leads`、`leadslive`、`compass` | 12 | 用组件 ID 查询直播场次的 `request_id`，再查留资详情，并回放 `last_buffer` 翻页。验证留资统计的时间范围，以及罗盘按 `ds` 查询指定日期数据的载荷。 |
| 4 · 团购商品与库存 | `locallife/shop`、`locallife/voucher` | 11 | 创建含 SKU 的团购优惠，查询审核及上下架后的商品信息。对商家预存券码模式验证 `product_id`、`sku_id` 和 `codes`，另测库存变更的方向与数量。 |
| 5 · 订单、核销与对账 | `locallife/purchasing`、`locallife/useing`、`locallife/cancel`、`locallife/funds`、`locallife/automatically` | 8 | 通过订单号查单，回放查券、核销、撤销核销。核销结果不明时先查券状态，如需重试则沿用原核销单号。分别验证券账单、资金流水的翻页字段，以及按售后单号查询详情。 |

## Client、资源与契约测试

- 当前调用账号的 `app_id`、`secret_id` 和适用的密钥、证书由 Client 持有。资源从 Client 取值并按协议组装 `appid`、`secret` 或 `appsecret`。橱窗商品的 `appid` 表示商品来源店铺，由调用方按业务传入。签名、验签和加解密统一交给 Client，资源按需声明加密字段。[获取调用凭据](https://developers.weixin.qq.com/doc/channels/api/basic/api_getaccesstoken.md) · [上架商品到橱窗](https://developers.weixin.qq.com/doc/channels/api/channels/windowproduct/api_addwindowproduct.md)
- 资源类声明或继承 `BASE_URL = "https://api.weixin.qq.com/"`。方法只指定 HTTP 动词、相对路径和参数。复用客户端的 token 注入和错误处理，凭据获取及 AppSecret 重置按各自协议关闭 token 注入。涉及微信返回的下载地址时，由资源类校验域名。[API 基类](../src/wechat_sdk/core/api.py) · [公共传输层](../src/wechat_sdk/core/client.py)
- 每个公开接口方法的 docstring 首行使用详情页给出的官方英文名，保留大小写及下划线。空一行后，以“该接口用于”说明操作及对象。例如 `client.basic.getaccesstoken()` 的 docstring 开头为

  ```text
  接口英文名：getAccessToken

  该接口用于获取当前视频号账号的接口调用凭据。
  ```

- 逐项使用 `httpx.MockTransport` 从公开入口断言 HTTP 动词、域名、路径、查询串和 JSON 字段，同时检查成功响应与微信业务错误。为写操作模拟传输失败，检查客户端不会自动重复发送。撤销核销的券列表字段按官方参数表及请求示例保留 `reovke_vouchers` 拼写。[撤销用户已核销团购优惠](https://developers.weixin.qq.com/doc/channels/api/locallife/cancel/api_withdrawconsume.md)
- 罗盘的四页文档均将查询参数列为“无”，同时说明第三方可以使用 `authorizer_access_token` 代调用。该组实施时需用有权限的账号核实凭据传递方式，再固定鉴权测试预期。[获取电商概览数据](https://developers.weixin.qq.com/doc/channels/api/channels/compass/api_getfinderoverall.md)

## 逐项接口清单

每组标题给出目标文件。表中方法名接在该文件对应的客户端属性之后，官方英文名用于 docstring，最后一列链接到接口详情页。每阶段按清单核对已挂载的方法、官方详情页和请求测试，最终验收以三者逐项对应并通过仓库测试为准。

### `basic.py`（10 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `getaccesstoken` | `getAccessToken` | `GET /cgi-bin/token` | [获取接口调用凭据](https://developers.weixin.qq.com/doc/channels/api/basic/api_getaccesstoken.md) |
| `getstableaccesstoken` | `getStableAccessToken` | `POST /cgi-bin/stable_token` | [获取稳定版接口调用凭据](https://developers.weixin.qq.com/doc/channels/api/basic/api_getstableaccesstoken.md) |
| `getapiquota` | `getApiQuota` | `POST /cgi-bin/openapi/quota/get` | [查询API调用额度](https://developers.weixin.qq.com/doc/channels/api/basic/api_getapiquota.md) |
| `clearapiquota` | `clearApiQuota` | `POST /cgi-bin/openapi/quota/clear` | [重置指定API调用次数](https://developers.weixin.qq.com/doc/channels/api/basic/api_clearapiquota.md) |
| `clearquota` | `clearQuota` | `POST /cgi-bin/clear_quota` | [重置API调用次数](https://developers.weixin.qq.com/doc/channels/api/basic/api_clearquota.md) |
| `clearquotabyappsecret` | `clearQuotaByAppSecret` | `POST /cgi-bin/clear_quota/v2` | [使用AppSecret重置API调用次数](https://developers.weixin.qq.com/doc/channels/api/basic/api_clearquotabyappsecret.md) |
| `getridinfo` | `getRidInfo` | `POST /cgi-bin/openapi/rid/get` | [查询rid信息](https://developers.weixin.qq.com/doc/channels/api/basic/api_getridinfo.md) |
| `callbackcheck` | `callbackCheck` | `POST /cgi-bin/callback/check` | [网络通信检测](https://developers.weixin.qq.com/doc/channels/api/basic/api_callbackcheck.md) |
| `getapidomainip` | `getApiDomainIp` | `GET /cgi-bin/get_api_domain_ip` | [获取微信API服务器IP](https://developers.weixin.qq.com/doc/channels/api/basic/api_getapidomainip.md) |
| `getcallbackip` | `getCallbackIp` | `GET /cgi-bin/getcallbackip` | [获取微信推送服务器IP](https://developers.weixin.qq.com/doc/channels/api/basic/api_getcallbackip.md) |

### `live.py`（2 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `getfinderliverecordlist` | `getfinderliverecordlist` | `POST /channels/ec/finderlive/getfinderliverecordlist` | [视频号获取当前的直播记录](https://developers.weixin.qq.com/doc/channels/api/channels/live/api_getfinderliverecordlist.md) |
| `getfinderlivenoticerecordlist` | `getfinderlivenoticerecordlist` | `POST /channels/ec/finderlive/getfinderlivenoticerecordlist` | [视频号获取当前的直播预约记录](https://developers.weixin.qq.com/doc/channels/api/channels/live/api_getfinderlivenoticerecordlist.md) |

### `windowproduct.py`（4 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `addwindowproduct` | `addwindowproduct` | `POST /channels/ec/window/product/add` | [上架商品到橱窗](https://developers.weixin.qq.com/doc/channels/api/channels/windowproduct/api_addwindowproduct.md) |
| `getwindowproduct` | `getwindowproduct` | `POST /channels/ec/window/product/get` | [获取橱窗商品详情](https://developers.weixin.qq.com/doc/channels/api/channels/windowproduct/api_getwindowproduct.md) |
| `getwindowproductlist` | `getwindowproductlist` | `POST /channels/ec/window/product/list/get` | [获取已添加到橱窗的商品列表](https://developers.weixin.qq.com/doc/channels/api/channels/windowproduct/api_getwindowproductlist.md) |
| `offwindowproduct` | `offwindowproduct` | `POST /channels/ec/window/product/off` | [下架橱窗商品](https://developers.weixin.qq.com/doc/channels/api/channels/windowproduct/api_offwindowproduct.md) |

### `leads.py`（5 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `getleadsinfobyrequestid` | `getleadsinfobyrequestid` | `POST /channels/leads/get_leads_info_by_request_id` | [按直播场次获取留资信息详情](https://developers.weixin.qq.com/doc/channels/api/channels/leads/api_getleadsinfobyrequestid.md) |
| `getleadsinfobycomponentid` | `getleadsinfobycomponentid` | `POST /channels/leads/get_leads_info_by_component_id` | [按时间获取留资信息详情](https://developers.weixin.qq.com/doc/channels/api/channels/leads/api_getleadsinfobycomponentid.md) |
| `getleadsrequestid` | `getleadsrequestid` | `POST /channels/leads/get_leads_request_id` | [获取留资request_id列表详情](https://developers.weixin.qq.com/doc/channels/api/channels/leads/api_getleadsrequestid.md) |
| `getleadscomponentpromoterecord` | `getleadscomponentpromoterecord` | `POST /channels/leads/get_leads_component_promote_record` | [获取留资组件直播推广记录信息详情](https://developers.weixin.qq.com/doc/channels/api/channels/leads/api_getleadscomponentpromoterecord.md) |
| `getleadscomponentid` | `getleadscomponentid` | `POST /channels/leads/get_leads_component_id` | [获取留资组件Id列表详情](https://developers.weixin.qq.com/doc/channels/api/channels/leads/api_getleadscomponentid.md) |

### `leadslive.py`（3 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `getfinderattrbyappid` | `getfinderattrbyappid` | `POST /channels/finderlive/get_finder_attr_by_appid` | [获取视频号账号信息](https://developers.weixin.qq.com/doc/channels/api/channels/leadslive/api_getfinderattrbyappid.md) |
| `getfinderlivedatalist` | `getfinderlivedatalist` | `POST /channels/finderlive/get_finder_live_data_list` | [获取留资直播数据详情](https://developers.weixin.qq.com/doc/channels/api/channels/leadslive/api_getfinderlivedatalist.md) |
| `getfinderliveleadsdata` | `getfinderliveleadsdata` | `POST /channels/finderlive/get_finder_live_leads_data` | [获取账号收集的留资数量](https://developers.weixin.qq.com/doc/channels/api/channels/leadslive/api_getfinderliveleadsdata.md) |

### `livedashboard.py`（2 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `getlivelist` | `getlivelist` | `POST /channels/livedashboard/getlivelist` | [获取直播大屏直播列表](https://developers.weixin.qq.com/doc/channels/api/channels/livedashboard/api_getlivelist.md) |
| `getlivedata` | `getlivedata` | `POST /channels/livedashboard/getlivedata` | [获取直播大屏数据](https://developers.weixin.qq.com/doc/channels/api/channels/livedashboard/api_getlivedata.md) |

### `compass.py`（4 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `getfinderoverall` | `getfinderoverall` | `POST /channels/ec/compass/finder/overall/get` | [获取电商概览数据](https://developers.weixin.qq.com/doc/channels/api/channels/compass/api_getfinderoverall.md) |
| `getfinderproductdata` | `getfinderproductdata` | `POST /channels/ec/compass/finder/product/data/get` | [获取带货商品数据](https://developers.weixin.qq.com/doc/channels/api/channels/compass/api_getfinderproductdata.md) |
| `getfinderproductlist` | `getfinderproductlist` | `POST /channels/ec/compass/finder/product/list/get` | [获取带货商品列表](https://developers.weixin.qq.com/doc/channels/api/channels/compass/api_getfinderproductlist.md) |
| `getfindersaleprofiledata` | `getfindersaleprofiledata` | `POST /channels/ec/compass/finder/sale/profile/data/get` | [获取带货人群数据](https://developers.weixin.qq.com/doc/channels/api/channels/compass/api_getfindersaleprofiledata.md) |

### `locallife/shop.py`（9 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `addlocalproduct` | `addlocalproduct` | `POST /channels/ec/product/locallife/add` | [添加团购优惠](https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_addlocalproduct.md) |
| `listingproduct` | `listingproduct` | `POST /channels/ec/product/listing` | [上架商品](https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_listingproduct.md) |
| `cancelauditproduct` | `cancelauditproduct` | `POST /channels/ec/product/audit/cancel` | [撤回商品审核](https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_cancelauditproduct.md) |
| `getlocalproductlist` | `getlocalproductlist` | `POST /channels/ec/product/locallife/list/get` | [查询团购优惠列表](https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_getlocalproductlist.md) |
| `getlocalproduct` | `getlocalproduct` | `POST /channels/ec/product/locallife/get` | [查询团购优惠详情](https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_getlocalproduct.md) |
| `updatelocalauditfree` | `updatelocalauditfree` | `POST /channels/ec/product/locallife/auditfree` | [免审更新团购优惠](https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_updatelocalauditfree.md) |
| `updatelocalproduct` | `updatelocalproduct` | `POST /channels/ec/product/locallife/update` | [更新团购优惠](https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_updatelocalproduct.md) |
| `delistingproduct` | `delistingproduct` | `POST /channels/ec/product/delisting` | [下架商品](https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_delistingproduct.md) |
| `deleteproduct` | `deleteproduct` | `POST /channels/ec/product/delete` | [删除商品](https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_deleteproduct.md) |

### `locallife/voucher.py`（2 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `uploadvouchercode` | `uploadvouchercode` | `POST /channels/ec/voucher/codes/upload` | [上传团购优惠code](https://developers.weixin.qq.com/doc/channels/api/locallife/voucher/api_uploadvouchercode.md) |
| `updatestock` | `updatestock` | `POST /channels/ec/product/stock/update` | [快速更新库存](https://developers.weixin.qq.com/doc/channels/api/locallife/voucher/api_updatestock.md) |

### `locallife/purchasing.py`（1 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `getorder` | `getorder` | `POST /channels/ec/order/get` | [获取订单详情](https://developers.weixin.qq.com/doc/channels/api/locallife/purchasing/api_getorder.md) |

### `locallife/useing.py`（3 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `getvoucher` | `getvoucher` | `POST /channels/ec/voucher/get` | [查询用户的团购优惠详情](https://developers.weixin.qq.com/doc/channels/api/locallife/useing/api_getvoucher.md) |
| `findvoucher` | `findvoucher` | `POST /channels/ec/voucher/get_list` | [查询用户的团购优惠列表](https://developers.weixin.qq.com/doc/channels/api/locallife/useing/api_findvoucher.md) |
| `consumevoucher` | `consumevoucher` | `POST /channels/ec/voucher/consume` | [核销用户的团购优惠](https://developers.weixin.qq.com/doc/channels/api/locallife/useing/api_consumevoucher.md) |

### `locallife/cancel.py`（1 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `withdrawconsume` | `withdrawconsume` | `POST /channels/ec/voucher/revoke` | [撤销用户已核销团购优惠](https://developers.weixin.qq.com/doc/channels/api/locallife/cancel/api_withdrawconsume.md) |

### `locallife/funds.py`（2 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `getfundsflowlist` | `getfundsflowlist` | `POST /channels/ec/funds/getfundsflowlist` | [获取资金流水列表](https://developers.weixin.qq.com/doc/channels/api/locallife/funds/api_getfundsflowlist.md) |
| `getvoucherbilllist` | `getvoucherbilllist` | `POST /channels/ec/voucher/get_bill_list` | [查询券账单](https://developers.weixin.qq.com/doc/channels/api/locallife/funds/api_getvoucherbilllist.md) |

### `locallife/automatically.py`（1 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `getaftersaleorder` | `getaftersaleorder` | `POST /channels/ec/aftersale/getaftersaleorder` | [获取售后单](https://developers.weixin.qq.com/doc/channels/api/locallife/automatically/api_getaftersaleorder.md) |
