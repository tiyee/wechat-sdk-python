# 视频号接口映射

每节标题给出 API 模块在 `wechat_sdk_python.channels.api` 下的路径。例如，查询直播大屏列表可调用 `LiveDashboardAPI(client).get_live_list(...)`。可按 Python 方法名、官方英文名或请求路径查找接口。橱窗商品列表的 `products` 按列表读取，兼容微信返回单个商品对象。

四个罗盘接口的官方页面同时写有“查询参数无”和支持授权方凭据。SDK 继续在查询字符串中传递 `access_token`，其线上行为仍需有罗盘权限的账号核验。[罗盘接口说明](https://developers.weixin.qq.com/doc/channels/api/channels/compass/api_getfinderoverall.md)

### `basic`（`basic.py`，10 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `get_access_token` | `getAccessToken` | `GET /cgi-bin/token` | [获取接口调用凭据](https://developers.weixin.qq.com/doc/channels/api/basic/api_getaccesstoken.md) |
| `get_stable_access_token` | `getStableAccessToken` | `POST /cgi-bin/stable_token` | [获取稳定版接口调用凭据](https://developers.weixin.qq.com/doc/channels/api/basic/api_getstableaccesstoken.md) |
| `get_api_quota` | `getApiQuota` | `POST /cgi-bin/openapi/quota/get` | [查询API调用额度](https://developers.weixin.qq.com/doc/channels/api/basic/api_getapiquota.md) |
| `clear_api_quota` | `clearApiQuota` | `POST /cgi-bin/openapi/quota/clear` | [重置指定API调用次数](https://developers.weixin.qq.com/doc/channels/api/basic/api_clearapiquota.md) |
| `clear_quota` | `clearQuota` | `POST /cgi-bin/clear_quota` | [重置API调用次数](https://developers.weixin.qq.com/doc/channels/api/basic/api_clearquota.md) |
| `clear_quota_by_app_secret` | `clearQuotaByAppSecret` | `POST /cgi-bin/clear_quota/v2` | [使用AppSecret重置API调用次数](https://developers.weixin.qq.com/doc/channels/api/basic/api_clearquotabyappsecret.md) |
| `get_rid_info` | `getRidInfo` | `POST /cgi-bin/openapi/rid/get` | [查询rid信息](https://developers.weixin.qq.com/doc/channels/api/basic/api_getridinfo.md) |
| `callback_check` | `callbackCheck` | `POST /cgi-bin/callback/check` | [网络通信检测](https://developers.weixin.qq.com/doc/channels/api/basic/api_callbackcheck.md) |
| `get_api_domain_ip` | `getApiDomainIp` | `GET /cgi-bin/get_api_domain_ip` | [获取微信API服务器IP](https://developers.weixin.qq.com/doc/channels/api/basic/api_getapidomainip.md) |
| `get_callback_ip` | `getCallbackIp` | `GET /cgi-bin/getcallbackip` | [获取微信推送服务器IP](https://developers.weixin.qq.com/doc/channels/api/basic/api_getcallbackip.md) |

### `live`（`live.py`，2 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `get_finder_live_record_list` | `getfinderliverecordlist` | `POST /channels/ec/finderlive/getfinderliverecordlist` | [视频号获取当前的直播记录](https://developers.weixin.qq.com/doc/channels/api/channels/live/api_getfinderliverecordlist.md) |
| `get_finder_live_notice_record_list` | `getfinderlivenoticerecordlist` | `POST /channels/ec/finderlive/getfinderlivenoticerecordlist` | [视频号获取当前的直播预约记录](https://developers.weixin.qq.com/doc/channels/api/channels/live/api_getfinderlivenoticerecordlist.md) |

### `window_product`（`window_product.py`，4 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `add_window_product` | `addwindowproduct` | `POST /channels/ec/window/product/add` | [上架商品到橱窗](https://developers.weixin.qq.com/doc/channels/api/channels/windowproduct/api_addwindowproduct.md) |
| `get_window_product` | `getwindowproduct` | `POST /channels/ec/window/product/get` | [获取橱窗商品详情](https://developers.weixin.qq.com/doc/channels/api/channels/windowproduct/api_getwindowproduct.md) |
| `get_window_product_list` | `getwindowproductlist` | `POST /channels/ec/window/product/list/get` | [获取已添加到橱窗的商品列表](https://developers.weixin.qq.com/doc/channels/api/channels/windowproduct/api_getwindowproductlist.md) |
| `off_window_product` | `offwindowproduct` | `POST /channels/ec/window/product/off` | [下架橱窗商品](https://developers.weixin.qq.com/doc/channels/api/channels/windowproduct/api_offwindowproduct.md) |

### `leads`（`leads.py`，5 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `get_leads_info_by_request_id` | `getleadsinfobyrequestid` | `POST /channels/leads/get_leads_info_by_request_id` | [按直播场次获取留资信息详情](https://developers.weixin.qq.com/doc/channels/api/channels/leads/api_getleadsinfobyrequestid.md) |
| `get_leads_info_by_component_id` | `getleadsinfobycomponentid` | `POST /channels/leads/get_leads_info_by_component_id` | [按时间获取留资信息详情](https://developers.weixin.qq.com/doc/channels/api/channels/leads/api_getleadsinfobycomponentid.md) |
| `get_leads_request_id` | `getleadsrequestid` | `POST /channels/leads/get_leads_request_id` | [获取留资request_id列表详情](https://developers.weixin.qq.com/doc/channels/api/channels/leads/api_getleadsrequestid.md) |
| `get_leads_component_promote_record` | `getleadscomponentpromoterecord` | `POST /channels/leads/get_leads_component_promote_record` | [获取留资组件直播推广记录信息详情](https://developers.weixin.qq.com/doc/channels/api/channels/leads/api_getleadscomponentpromoterecord.md) |
| `get_leads_component_id` | `getleadscomponentid` | `POST /channels/leads/get_leads_component_id` | [获取留资组件Id列表详情](https://developers.weixin.qq.com/doc/channels/api/channels/leads/api_getleadscomponentid.md) |

### `leads_live`（`leads_live.py`，3 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `get_finder_attr_by_app_id` | `getfinderattrbyappid` | `POST /channels/finderlive/get_finder_attr_by_appid` | [获取视频号账号信息](https://developers.weixin.qq.com/doc/channels/api/channels/leadslive/api_getfinderattrbyappid.md) |
| `get_finder_live_data_list` | `getfinderlivedatalist` | `POST /channels/finderlive/get_finder_live_data_list` | [获取留资直播数据详情](https://developers.weixin.qq.com/doc/channels/api/channels/leadslive/api_getfinderlivedatalist.md) |
| `get_finder_live_leads_data` | `getfinderliveleadsdata` | `POST /channels/finderlive/get_finder_live_leads_data` | [获取账号收集的留资数量](https://developers.weixin.qq.com/doc/channels/api/channels/leadslive/api_getfinderliveleadsdata.md) |

### `live_dashboard`（`live_dashboard.py`，2 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `get_live_list` | `getlivelist` | `POST /channels/livedashboard/getlivelist` | [获取直播大屏直播列表](https://developers.weixin.qq.com/doc/channels/api/channels/livedashboard/api_getlivelist.md) |
| `get_live_data` | `getlivedata` | `POST /channels/livedashboard/getlivedata` | [获取直播大屏数据](https://developers.weixin.qq.com/doc/channels/api/channels/livedashboard/api_getlivedata.md) |

### `compass`（`compass.py`，4 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `get_finder_overall` | `getfinderoverall` | `POST /channels/ec/compass/finder/overall/get` | [获取电商概览数据](https://developers.weixin.qq.com/doc/channels/api/channels/compass/api_getfinderoverall.md) |
| `get_finder_product_data` | `getfinderproductdata` | `POST /channels/ec/compass/finder/product/data/get` | [获取带货商品数据](https://developers.weixin.qq.com/doc/channels/api/channels/compass/api_getfinderproductdata.md) |
| `get_finder_product_list` | `getfinderproductlist` | `POST /channels/ec/compass/finder/product/list/get` | [获取带货商品列表](https://developers.weixin.qq.com/doc/channels/api/channels/compass/api_getfinderproductlist.md) |
| `get_finder_sale_profile_data` | `getfindersaleprofiledata` | `POST /channels/ec/compass/finder/sale/profile/data/get` | [获取带货人群数据](https://developers.weixin.qq.com/doc/channels/api/channels/compass/api_getfindersaleprofiledata.md) |

### `local_life.shop`（`local_life/shop.py`，9 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `add_local_product` | `addlocalproduct` | `POST /channels/ec/product/locallife/add` | [添加团购优惠](https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_addlocalproduct.md) |
| `listing_product` | `listingproduct` | `POST /channels/ec/product/listing` | [上架商品](https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_listingproduct.md) |
| `cancel_audit_product` | `cancelauditproduct` | `POST /channels/ec/product/audit/cancel` | [撤回商品审核](https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_cancelauditproduct.md) |
| `get_local_product_list` | `getlocalproductlist` | `POST /channels/ec/product/locallife/list/get` | [查询团购优惠列表](https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_getlocalproductlist.md) |
| `get_local_product` | `getlocalproduct` | `POST /channels/ec/product/locallife/get` | [查询团购优惠详情](https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_getlocalproduct.md) |
| `update_local_audit_free` | `updatelocalauditfree` | `POST /channels/ec/product/locallife/auditfree` | [免审更新团购优惠](https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_updatelocalauditfree.md) |
| `update_local_product` | `updatelocalproduct` | `POST /channels/ec/product/locallife/update` | [更新团购优惠](https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_updatelocalproduct.md) |
| `delisting_product` | `delistingproduct` | `POST /channels/ec/product/delisting` | [下架商品](https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_delistingproduct.md) |
| `delete_product` | `deleteproduct` | `POST /channels/ec/product/delete` | [删除商品](https://developers.weixin.qq.com/doc/channels/api/locallife/shop/api_deleteproduct.md) |

### `local_life.voucher`（`local_life/voucher.py`，2 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `upload_voucher_code` | `uploadvouchercode` | `POST /channels/ec/voucher/codes/upload` | [上传团购优惠code](https://developers.weixin.qq.com/doc/channels/api/locallife/voucher/api_uploadvouchercode.md) |
| `update_stock` | `updatestock` | `POST /channels/ec/product/stock/update` | [快速更新库存](https://developers.weixin.qq.com/doc/channels/api/locallife/voucher/api_updatestock.md) |

### `local_life.purchasing`（`local_life/purchasing.py`，1 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `get_order` | `getorder` | `POST /channels/ec/order/get` | [获取订单详情](https://developers.weixin.qq.com/doc/channels/api/locallife/purchasing/api_getorder.md) |

### `local_life.useing`（`local_life/useing.py`，3 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `get_voucher` | `getvoucher` | `POST /channels/ec/voucher/get` | [查询用户的团购优惠详情](https://developers.weixin.qq.com/doc/channels/api/locallife/useing/api_getvoucher.md) |
| `find_voucher` | `findvoucher` | `POST /channels/ec/voucher/get_list` | [查询用户的团购优惠列表](https://developers.weixin.qq.com/doc/channels/api/locallife/useing/api_findvoucher.md) |
| `consume_voucher` | `consumevoucher` | `POST /channels/ec/voucher/consume` | [核销用户的团购优惠](https://developers.weixin.qq.com/doc/channels/api/locallife/useing/api_consumevoucher.md) |

### `local_life.cancel`（`local_life/cancel.py`，1 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `withdraw_consume` | `withdrawconsume` | `POST /channels/ec/voucher/revoke` | [撤销用户已核销团购优惠](https://developers.weixin.qq.com/doc/channels/api/locallife/cancel/api_withdrawconsume.md) |

### `local_life.funds`（`local_life/funds.py`，2 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `get_funds_flow_list` | `getfundsflowlist` | `POST /channels/ec/funds/getfundsflowlist` | [获取资金流水列表](https://developers.weixin.qq.com/doc/channels/api/locallife/funds/api_getfundsflowlist.md) |
| `get_voucher_bill_list` | `getvoucherbilllist` | `POST /channels/ec/voucher/get_bill_list` | [查询券账单](https://developers.weixin.qq.com/doc/channels/api/locallife/funds/api_getvoucherbilllist.md) |

### `local_life.automatically`（`local_life/automatically.py`，1 项）

| Python 方法 | 官方英文名 | HTTPS 请求 | 官方文档 |
| --- | --- | --- | --- |
| `get_after_sale_order` | `getaftersaleorder` | `POST /channels/ec/aftersale/getaftersaleorder` | [获取售后单](https://developers.weixin.qq.com/doc/channels/api/locallife/automatically/api_getaftersaleorder.md) |
