# 微信小店接口映射

按角色和模块查找 SDK 方法，从对应模块导入资源类并传入 `StoreClient`。例如，达人账号通过 `OrderAPI(client).get_order_list(...)` 查询佣金单。各表的「官方接口」链接列出了请求参数和权限要求。

商家查询订单时至少传 `create_time_range` 或 `update_time_range` 之一，每个范围均须有整数秒级 `start_time` 和 `end_time`，起止相距不超过七天。列表返回的十进制字符串订单号可直接用于改价、改址和修改物流接口，SDK 按这些接口字段表将订单号作为 JSON 整数发送。

## shop

[微信官方接口目录](https://developers.weixin.qq.com/doc/store/shop/API/index.md)

### `shop.api_mgnt.common`（`shop/api_mgnt/common.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_access_token` | `/cgi-bin/token` | [获取接口调用凭据](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getaccesstoken.md) |
| `get_stable_access_token` | `/cgi-bin/stable_token` | [获取稳定版接口调用凭据](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getstableaccesstoken.md) |
| `get_api_quota` | `/cgi-bin/openapi/quota/get` | [查询API调用额度](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getapiquota.md) |
| `get_rid_info` | `/cgi-bin/openapi/rid/get` | [查询rid信息](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getridinfo.md) |
| `clear_quota` | `/cgi-bin/clear_quota` | [重置API调用次数](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_clearquota.md) |
| `clear_api_quota` | `/cgi-bin/openapi/quota/clear` | [重置指定API调用次数](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_clearapiquota.md) |
| `clear_quota_by_app_secret` | `/cgi-bin/clear_quota/v2` | [使用AppSecret重置API调用次数](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_clearquotabyappsecret.md) |
| `callback_check` | `/cgi-bin/callback/check` | [网络通信检测](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_callbackcheck.md) |
| `get_api_domain_ip` | `/cgi-bin/get_api_domain_ip` | [获取微信API服务器IP](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getapidomainip.md) |
| `get_callback_ip` | `/cgi-bin/getcallbackip` | [获取微信推送服务器IP](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getcallbackip.md) |

### `shop.api_mgnt.resource`（`shop/api_mgnt/resource.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `img_upload` | `/shop/ec/basics/img/upload` | [上传图片](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_img_upload.md) |
| `get_data_by_media_id` | `/channels/ec/basics/media/get` | [通过mediaid获取数据](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_getdatabymediaid.md) |
| `qualification_upload` | `/shop/ec/basics/qualification/upload` | [上传资质图片](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_qualificationupload.md) |
| `img_upload_v2` | `/shop/ec/basics/img/uploadv2` | [上传图片V2](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_img_uploadv2.md) |
| `video_init_upload` | `/shop/ec/basics/video/initupload` | [申请上传视频](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_video_initupload.md) |
| `video_upload_part` | `/shop/ec/basics/video/uploadpart` | [上传视频数据分块](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_video_uploadpart.md) |
| `video_finish_upload` | `/shop/ec/basics/video/finishupload` | [完成视频上传](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_video_finishupload.md) |
| `video_get_play_info` | `/shop/ec/basics/video/getplayinfo` | [获取上传后的视频临时URL](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_video_getplayinfo.md) |

### `shop.store_manage`（`shop/store_manage.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `mmec_api_basic_info` | `/channels/ec/basics/info/get` | [获取店铺基本信息](https://developers.weixin.qq.com/doc/store/shop/API/storemanage/api_mmecapi_basicinfo.md) |
| `get_shop_h5_url` | `/channels/ec/basics/shop/h5url/get` | [获取店铺H5链接](https://developers.weixin.qq.com/doc/store/shop/API/storemanage/api_getshoph5url.md) |
| `get_shop_qr_code` | `/channels/ec/basics/shop/qrcode/get` | [获取店铺二维码](https://developers.weixin.qq.com/doc/store/shop/API/storemanage/api_getshopqrcode.md) |
| `get_shop_tag_link` | `/channels/ec/basics/shop/taglink/get` | [获取店铺口令](https://developers.weixin.qq.com/doc/store/shop/API/storemanage/api_getshoptaglink.md) |

### `shop.homepage.store_window`（`shop/homepage/store_window.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_store_window_product_list` | `/channels/ec/store/window/product/list/get` | [获取主页展示商品列表](https://developers.weixin.qq.com/doc/store/shop/API/homepage/storewindow/api_getstorewindowproductlist.md) |
| `reorder_store_window_product` | `/channels/ec/store/window/product/reorder` | [重新排序主页展示商品](https://developers.weixin.qq.com/doc/store/shop/API/homepage/storewindow/api_reorderstorewindowproduct.md) |
| `hide_store_window_product` | `/channels/ec/store/window/product/hide` | [隐藏小店主页商品](https://developers.weixin.qq.com/doc/store/shop/API/homepage/storewindow/api_hidestorewindowproduct.md) |
| `set_top_store_window_product` | `/channels/ec/store/window/product/settop` | [置顶小店主页商品](https://developers.weixin.qq.com/doc/store/shop/API/homepage/storewindow/api_settopstorewindowproduct.md) |

### `shop.homepage.background`（`shop/homepage/background.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `submit_background_apply` | `/channels/ec/basics/homepage/background/apply/submit` | [提交背景图申请](https://developers.weixin.qq.com/doc/store/shop/API/homepage/background/api_submitbackgroundapply.md) |
| `get_background` | `/channels/ec/basics/homepage/background/get` | [查询背景图](https://developers.weixin.qq.com/doc/store/shop/API/homepage/background/api_getbackground.md) |
| `remove_background` | `/channels/ec/basics/homepage/background/remove` | [清空主页背景图并撤销流程中的申请](https://developers.weixin.qq.com/doc/store/shop/API/homepage/background/api_removebackground.md) |
| `cancel_background_apply` | `/channels/ec/basics/homepage/background/apply/cancel` | [撤销主页背景图申请](https://developers.weixin.qq.com/doc/store/shop/API/homepage/background/api_cancelbackgroundapply.md) |

### `shop.homepage.banner`（`shop/homepage/banner.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `submit_banner_apply` | `/channels/ec/basics/homepage/banner/apply/submit` | [提交精选展示位申请](https://developers.weixin.qq.com/doc/store/shop/API/homepage/banner/api_submitbannerapply.md) |
| `get_banner` | `/channels/ec/basics/homepage/banner/get` | [查询精选展示位](https://developers.weixin.qq.com/doc/store/shop/API/homepage/banner/api_getbanner.md) |
| `remove_banner` | `/channels/ec/basics/homepage/banner/remove` | [清空精选展示位并撤销流程中的申请](https://developers.weixin.qq.com/doc/store/shop/API/homepage/banner/api_removebanner.md) |
| `cancel_banner_apply` | `/channels/ec/basics/homepage/banner/apply/cancel` | [撤销精选展示位申请](https://developers.weixin.qq.com/doc/store/shop/API/homepage/banner/api_cancelbannerapply.md) |

### `shop.homepage.shop_type`（`shop/homepage/shop_type.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_classification_tree` | `/channels/ec/store/classification/tree/get` | [获取在店铺主页展示的商品分类](https://developers.weixin.qq.com/doc/store/shop/API/homepage/shoptype/api_getclassificationtree.md) |
| `get_classification_product_list` | `/channels/ec/store/classification/tree/product/get` | [获取分类关联的商品ID列表](https://developers.weixin.qq.com/doc/store/shop/API/homepage/shoptype/api_getclassificationproductlist.md) |

### `shop.channels_shop_product.shop`（`shop/channels_shop_product/shop.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `add_product` | `/channels/ec/product/add` | [添加商品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_addproduct.md) |
| `delete_product` | `/channels/ec/product/delete` | [删除商品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_deleteproduct.md) |
| `get_product` | `/channels/ec/product/get` | [获取商品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproduct.md) |
| `get_product_list` | `/channels/ec/product/list/get` | [获取商品列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproductlist.md) |
| `update_product` | `/channels/ec/product/update` | [更新商品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_updateproduct.md) |
| `update_product_audit_free` | `/channels/ec/product/auditfree` | [免审更新商品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_updateproductauditfree.md) |
| `listing_product` | `/channels/ec/product/listing` | [上架商品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_listingproduct.md) |
| `delisting_product` | `/channels/ec/product/delisting` | [下架商品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_delistingproduct.md) |
| `cancel_audit_product` | `/channels/ec/product/audit/cancel` | [撤回商品审核](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_cancelauditproduct.md) |
| `get_product_h5_url` | `/channels/ec/product/h5url/get` | [获取商品H5短链](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproducth5url.md) |
| `get_product_tag_link` | `/channels/ec/product/taglink/get` | [获取商品口令](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproducttaglink.md) |
| `get_product_qr_code` | `/channels/ec/product/qrcode/get` | [获取商品二维码](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproductqrcode.md) |
| `get_product_scheme` | `/channels/ec/product/scheme/get` | [获取商品Scheme码](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproductscheme.md) |
| `product_classify` | `/channels/ec/product/category/classify` | [类目推荐](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_product_classify.md) |
| `begin_timing_sale` | `/channels/ec/product/begintimingsale` | [商品立即开售](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_begintimingsale.md) |
| `cancel_timing_sale` | `/channels/ec/product/canceltimingsale` | [取消商品开售](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_canceltimingsale.md) |
| `external_product_mapping` | `/channels/ec/product/externalproductmapping` | [站内外商品属性映射](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_externalproductmapping.md) |
| `category_pre_check` | `/channels/ec/product/categoryprecheck` | [发品前校验](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_categoryprecheck.md) |
| `get_product_audit_strategy` | `/channels/ec/product/auditstrategy/get` | [获取商品上架策略](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproductauditstrategy.md) |
| `set_product_audit_strategy` | `/channels/ec/product/auditstrategy/set` | [设置商品上架策略](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_setproductauditstrategy.md) |
| `get_product_audit_quota` | `/channels/ec/product/getauditquota` | [获取商品提审限额](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproductauditquota.md) |
| `external_product_mapping_new` | `/channels/ec/product/externalproductmappingnew` | [商品属性映射及推荐](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_externalproductmappingnew.md) |
| `product_brand_recommend` | `/channels/ec/product/productbrandrecommend` | [商品品牌推荐](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_productbrandrecommend.md) |
| `add_product_third_party_source` | `/channels/ec/product/addproductthirdpartysource` | [新增第三方货源信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/mmecapi_addproductthirdpartysource.md) |
| `get_product_restricted_info` | `/channels/ec/product/getproductrestrictedinfo` | [获取商品受限场景信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproductrestrictedinfo.md) |

### `shop.channels_shop_product.stock`（`shop/channels_shop_product/stock.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_stock` | `/channels/ec/product/stock/get` | [获取库存](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/stock/api_getstock.md) |
| `batch_get_stock` | `/channels/ec/product/stock/batchget` | [批量获取库存信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/stock/api_batchgetstock.md) |
| `get_stock_flow` | `/channels/ec/product/stock/getflow` | [获取库存流水](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/stock/api_getstockflow.md) |
| `update_stock` | `/channels/ec/product/stock/update` | [快速更新库存](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/stock/api_updatestock.md) |

### `shop.channels_shop_product.gift`（`shop/channels_shop_product/gift.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `add_gift_product` | `/channels/ec/product/gift/add` | [添加非卖商品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/gift/api_addgiftproduct.md) |
| `update_gift_product` | `/channels/ec/product/gift/update` | [更新非卖商品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/gift/api_updategiftproduct.md) |
| `set_product_as_gift` | `/channels/ec/product/gift/onsale/set` | [在售商品转赠品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/gift/api_setproductasgift.md) |
| `get_gift_product` | `/channels/ec/product/gift/get` | [获取赠品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/gift/api_getgiftproduct.md) |
| `get_gift_product_list` | `/channels/ec/product/gift/list/get` | [获取赠品列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/gift/api_getgiftproductlist.md) |
| `update_gift_stock` | `/channels/ec/product/gift/stock/update` | [更新赠品库存](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/gift/api_updategiftstock.md) |

### `shop.channels_shop_product.gift_activity`（`shop/channels_shop_product/gift_activity.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `add_gift_activity` | `/channels/ec/product/activity/add` | [创建赠品活动](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/giftactivity/api_addgiftactivity.md) |
| `delete_gift_activity` | `/channels/ec/product/activity/del` | [删除赠品活动](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/giftactivity/api_deletegiftactivity.md) |
| `stop_gift_activity` | `/channels/ec/product/activity/stop` | [停止赠品活动](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/giftactivity/api_stopgiftactivity.md) |

### `shop.channels_shop_product.limited_discount_task`（`shop/channels_shop_product/limited_discount_task.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `add_limited_discount_task` | `/channels/ec/product/limiteddiscounttask/add` | [添加限时抢购任务](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/limiteddiscounttask/api_addlimiteddiscounttask.md) |
| `get_limited_discount_task_list` | `/channels/ec/product/limiteddiscounttask/list/get` | [获取限时抢购任务列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/limiteddiscounttask/api_getlimiteddiscounttasklist.md) |
| `stop_limited_discount_task` | `/channels/ec/product/limiteddiscounttask/stop` | [停止限时抢购任务](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/limiteddiscounttask/api_stoplimiteddiscounttask.md) |
| `delete_limited_discount_task` | `/channels/ec/product/limiteddiscounttask/delete` | [删除限时抢购任务](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/limiteddiscounttask/api_deletelimiteddiscounttask.md) |
| `update_limited_discount_task` | `/channels/ec/product/limiteddiscounttask/update` | [更新限时抢购任务](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/limiteddiscounttask/api_updatelimiteddiscounttask.md) |

### `shop.favorite.shop_favorite`（`shop/favorite/shop_favorite.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_favorites_count` | `/channels/ec/favorites/count/get` | [获取店铺收藏的人数](https://developers.weixin.qq.com/doc/store/shop/API/favorite/shopfavorite/api_getfavoritescount.md) |

### `shop.channels_shop_category`（`shop/channels_shop_category.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_all_category` | `/shop/ec/category/all` | [获取所有类目](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-category/api_getallcategory.md) |
| `get_category_detail` | `/shop/ec/category/detail` | [获取类目信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-category/api_getcategorydetail.md) |
| `add_category` | `/channels/ec/category/add` | [申请类目](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-category/api_addcategory.md) |
| `get_biz_cat_flow_list` | `/shop/ec/category/getbizcatflowlist` | [获取店铺的类目审核单列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-category/api_getbizcatflowlist.md) |
| `get_biz_cat_flow_detail` | `/shop/ec/category/getbizcatflowdetail` | [获取店铺的类目审核单详情](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-category/api_getbizcatflowdetail.md) |
| `get_category_relation_list` | `/shop/ec/category/get_category_relation_list` | [获取店铺的类目权限列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-category/api_getcategoryrelationlist.md) |
| `get_category_relation_detail` | `/shop/ec/category/get_category_relation_detail` | [获取店铺的类目权限详情](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-category/api_getcategoryrelationdetail.md) |
| `cancel_audit_category` | `/shop/ec/category/audit/cancel` | [撤销类目审核](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-category/api_cancelauditcategory.md) |

### `shop.category_rule`（`shop/category_rule.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_category_rule` | `/shop/ec/category/getcategoryrule` | [获取保证金类目规则](https://developers.weixin.qq.com/doc/store/shop/API/category-rule/api_get_category_rule.md) |
| `get_delivery_method_category_rule` | `/shop/ec/category/getcategoryrule` | [获取发货方式类目规则](https://developers.weixin.qq.com/doc/store/shop/API/category-rule/api_get_delivery_method_category_rule.md) |
| `get_category_product_rule` | `/shop/ec/category/getcategoryproductrule` | [获取类目下商品发布规则](https://developers.weixin.qq.com/doc/store/shop/API/category-rule/api_getcategoryproductrule.md) |

### `shop.channels_shop_order`（`shop/channels_shop_order.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_order_list` | `/channels/ec/order/list/get` | [获取订单列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_getorderlist.md) |
| `get_order` | `/channels/ec/order/get` | [获取订单详情](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_getorder.md) |
| `search_order` | `/channels/ec/order/search` | [订单搜索](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_searchorder.md) |
| `change_order_price` | `/channels/ec/order/price/update` | [修改订单价格](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_changeorderprice.md) |
| `change_merchant_notes` | `/channels/ec/order/merchantnotes/update` | [修改订单备注](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_changemerchantnotes.md) |
| `change_order_address` | `/channels/ec/order/address/update` | [修改订单地址](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_changeorderaddress.md) |
| `change_delivery_info` | `/channels/ec/order/deliveryinfo/update` | [修改物流信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_changedeliveryinfo.md) |
| `accept_order_address_modify_apply` | `/channels/ec/order/addressmodify/accept` | [同意用户修改收货地址申请](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_acceptorderaddressmodifyapply.md) |
| `reject_order_address_modify_apply` | `/channels/ec/order/addressmodify/reject` | [拒绝用户修改收货地址申请](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_rejectorderaddressmodifyapply.md) |
| `submit_fresh_inspect_info` | `/channels/ec/order/freshinspect/submit` | [上传生鲜质检信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_submitfreshinspectinfo.md) |
| `present_note` | `/channels/ec/order/presentnote/add` | [礼物订单新增备注信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_presentnote.md) |
| `get_present_sub_order` | `/channels/ec/order/presentsuborder/get` | [获取礼物单的子单列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_getpresentsuborder.md) |
| `get_pre_shipment_change_sku_wait_handle_list` | `/channels/ec/order/preshipmentchangesku/get` | [获取所有待发货前更换sku待处理请求](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_getpreshipmentchangeskuwaithandlelist.md) |
| `approve_pre_shipment_change_sku` | `/channels/ec/order/preshipmentchangesku/approve` | [同意待发货前更换sku请求](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_approvepreshipmentchangesku.md) |
| `reject_pre_shipment_change_sku` | `/channels/ec/order/preshipmentchangesku/reject` | [拒绝待发货前更换sku请求](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_rejectpreshipmentchangesku.md) |
| `decode_sensitive_info` | `/channels/ec/order/sensitiveinfo/decode` | [解密订单中的详细收货信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_decodesensitiveinfo.md) |
| `apply_real_number` | `/channels/ec/order/realnumber/apply` | [申请查看订单真实号码](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_applyrealnumber.md) |
| `get_real_number_view_audit` | `/channels/ec/order/realnumberviewaudit/get` | [查看订单真实号审核状态](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_getrealnumberviewaudit.md) |
| `apply_virtual_number_again` | `/channels/ec/order/virtualnumber/applyagain` | [订单再次申请虚拟号](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_applyvirtualnumberagain.md) |
| `delay_virtual_number` | `/channels/ec/order/virtualnumber/delay` | [订单虚拟号延期](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_delayvirtualnumber.md) |
| `private_number_add_phone` | `/channels/ec/merchant/privatenumber/addphone` | [添加待认证的手机号](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_privatenumberaddphone.md) |
| `private_number_send_verify_code` | `/channels/ec/merchant/privatenumber/sendverifycode` | [获取短信验证码](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_privatenumbersendverifycode.md) |
| `private_number_get_shop_phone` | `/channels/ec/merchant/privatenumber/getphone` | [获取小店手机号认证状态](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_privatenumbergetshopphone.md) |
| `submit_delivery_negotiation` | `/channels/ec/order/deliverynegotiation/submit` | [提交发货协商申请](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_submitdeliverynegotiation.md) |
| `query_delivery_negotiation` | `/channels/ec/order/deliverynegotiation/result/get` | [获取发货协商结果](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_querydeliverynegotiation.md) |
| `pull_shop_user_booking_list` | `/channels/ec/order/userbooking/list` | [获取用户预约发货列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_pullshopuserbookinglist.md) |
| `set_blind_box_item` | `/channels/ec/order/blindboxitem/set` | [设置潮玩订单盲盒款式](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_setblindboxitem.md) |

### `shop.funds.funds`（`shop/funds/funds.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_balance` | `/channels/ec/funds/getbalance` | [获取账户余额](https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_getbalance.md) |
| `get_bank_acct` | `/channels/ec/funds/getbankacct` | [获取结算账户](https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_getbankacct.md) |
| `get_funds_flow_detail` | `/channels/ec/funds/getfundsflowdetail` | [获取资金流水详情](https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_getfundsflowdetail.md) |
| `get_funds_flow_list` | `/channels/ec/funds/getfundsflowlist` | [获取资金流水列表](https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_getfundsflowlist.md) |
| `get_withdraw_detail` | `/channels/ec/funds/getwithdrawdetail` | [获取提现记录](https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_getwithdrawdetail.md) |
| `get_withdraw_list` | `/channels/ec/funds/getwithdrawlist` | [获取提现记录列表](https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_getwithdrawlist.md) |
| `set_bank_acct` | `/channels/ec/funds/setbankacct` | [修改结算账户](https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_setbankacct.md) |
| `submit_withdraw` | `/channels/ec/funds/submitwithdraw` | [商户提现](https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_submitwithdraw.md) |
| `list_order_flow` | `/channels/ec/funds/listorderflow` | [查询订单流水列表](https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_listorderflow.md) |

### `shop.funds.bank`（`shop/funds/bank.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `ec_get_bank_by_num` | `/shop/funds/getbankbynum` | [根据卡号查银行信息](https://developers.weixin.qq.com/doc/store/shop/API/funds/bank/api_ecgetbankbynum.md) |
| `ec_get_bank_list` | `/shop/funds/getbanklist` | [搜索银行列表](https://developers.weixin.qq.com/doc/store/shop/API/funds/bank/api_ecgetbanklist.md) |
| `ec_get_city` | `/shop/funds/getcity` | [查询城市列表](https://developers.weixin.qq.com/doc/store/shop/API/funds/bank/api_ecgetcity.md) |
| `ec_get_province` | `/shop/funds/getprovince` | [查询大陆银行省份列表](https://developers.weixin.qq.com/doc/store/shop/API/funds/bank/api_ecgetprovince.md) |
| `ec_get_sub_branch` | `/shop/funds/getsubbranch` | [查询支行列表](https://developers.weixin.qq.com/doc/store/shop/API/funds/bank/api_ecgetsubbranch.md) |

### `shop.funds.qr_code`（`shop/funds/qr_code.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `ec_get_qr_code` | `/shop/funds/qrcode/get` | [获取二维码](https://developers.weixin.qq.com/doc/store/shop/API/funds/qrcode/api_ecgetqrcode.md) |
| `ec_check_qr_code` | `/shop/funds/qrcode/check` | [查询扫码状态](https://developers.weixin.qq.com/doc/store/shop/API/funds/qrcode/api_eccheckqrcode.md) |

### `shop.coupon`（`shop/coupon.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `create_coupon` | `/channels/ec/coupon/create` | [创建优惠券](https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_createcoupon.md) |
| `get_coupon` | `/channels/ec/coupon/get` | [获取优惠券详情](https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_getcoupon.md) |
| `get_coupon_list` | `/channels/ec/coupon/get_list` | [获取优惠券ID列表](https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_getcouponlist.md) |
| `get_user_coupon` | `/channels/ec/coupon/get_user_coupon` | [获取用户优惠券详情](https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_getusercoupon.md) |
| `get_user_coupon_list` | `/channels/ec/coupon/get_user_coupon_list` | [获取用户优惠券ID列表](https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_getusercouponlist.md) |
| `update_coupon` | `/channels/ec/coupon/update` | [更新优惠券内容](https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_updatecoupon.md) |
| `update_coupon_status` | `/channels/ec/coupon/update_status` | [更新优惠券状态](https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_updatecouponstatus.md) |

### `shop.channels_shop_after_sale.after_sale`（`shop/channels_shop_after_sale/after_sale.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_after_sale_order` | `/channels/ec/aftersale/getaftersaleorder` | [获取售后单](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_getaftersaleorder.md) |
| `accept_apply` | `/channels/ec/aftersale/acceptapply` | [同意售后](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_acceptapply.md) |
| `accept_exchange_reship` | `/channels/ec/aftersale/acceptexchangereship` | [换货发货](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_acceptexchangereship.md) |
| `apply_virtual_tel_num` | `/channels/ec/aftersale/applyvirtualtelnum` | [售后单兑换虚拟号](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_applyvirtualtelnum.md) |
| `gen_after_sale_order` | `/channels/ec/aftersale/genaftersaleorder` | [代用户发起售后](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_genaftersaleorder.md) |
| `get_after_sale_list` | `/channels/ec/aftersale/getaftersalelist` | [获取售后单列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_getaftersalelist.md) |
| `merchant_update_after_sale` | `/channels/ec/aftersale/merchantupdateaftersale` | [商家协商](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_merchantupdateaftersale.md) |
| `get_after_sale_reason` | `/channels/ec/aftersale/reason/get` | [获取全量售后原因](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_getaftersalereason.md) |
| `reject_apply` | `/channels/ec/aftersale/rejectapply` | [拒绝售后](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_rejectapply.md) |
| `reject_exchange_reship` | `/channels/ec/aftersale/rejectexchangereship` | [换货拒绝发货](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_rejectexchangereship.md) |
| `get_after_sale_reject_reason` | `/channels/ec/aftersale/rejectreason/get` | [获取拒绝售后原因](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_getaftersalerejectreason.md) |
| `upload_refund_certificate` | `/channels/ec/aftersale/uploadrefundcertificate` | [上传退款凭证](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_uploadrefundcertificate.md) |
| `refund_price_diff` | `/channels/ec/aftersale/refundpricediff` | [代用户发起退差价](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_refundpricediff.md) |
| `handle_fast_exchange_receipt` | `/channels/ec/aftersale/handlefastexchangereceipt` | [商家处理极速换货用户退货](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_handlefastexchangereceipt.md) |
| `mmec_api_get_exchangeable_sku_list` | `/channels/ec/aftersale/getexchangeableskulist` | [查询可换货列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_mmecapi_getexchangeableskulist.md) |
| `merchant_reship` | `/channels/ec/aftersale/merchantreship` | [商家补寄发货](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_merchantreship.md) |
| `merchant_update_reship_express` | `/channels/ec/aftersale/merchantupdatereshipexpress` | [商家更新补寄物流信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_merchantupdatereshipexpress.md) |
| `mmec_api_get_after_sale_reason_by_order` | `/channels/ec/aftersale/reason/getbyorder` | [按订单获取可选售后原因](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_mmecapi_getaftersalereasonbyorder.md) |

### `shop.channels_shop_after_sale.complaint`（`shop/channels_shop_after_sale/complaint.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `add_complaint_material` | `/channels/ec/aftersale/addcomplaintmaterial` | [商家补充纠纷单留言](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/complaint/api_addcomplaintmaterial.md) |
| `add_complaint_proof` | `/channels/ec/aftersale/addcomplaintproof` | [商家举证](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/complaint/api_addcomplaintproof.md) |
| `get_complaint_order` | `/channels/ec/aftersale/getcomplaintorder` | [获取纠纷单](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/complaint/api_getcomplaintorder.md) |
| `mmec_api_sync_work_order` | `/channels/ec/aftersale/syncworkorder` | [同步工单](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/complaint/api_mmecapi_syncworkorder.md) |

### `shop.channels_shop_after_sale.guarantee`（`shop/channels_shop_after_sale/guarantee.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_guarantee_order` | `/channels/ec/aftersale/getguaranteeorder` | [获取保障单详情](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/guarantee/api_getguaranteeorder.md) |
| `merchant_accept_guarantee` | `/channels/ec/aftersale/merchantacceptguarantee` | [商家同意保障单申请](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/guarantee/api_merchantacceptguarantee.md) |
| `merchant_modify_guarantee` | `/channels/ec/aftersale/merchantmodifyguarantee` | [商家协商保障单](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/guarantee/api_merchantmodifyguarantee.md) |
| `merchant_proof_guarantee` | `/channels/ec/aftersale/merchantproofguarantee` | [商家举证保障单](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/guarantee/api_merchantproofguarantee.md) |
| `merchant_refuse_guarantee` | `/channels/ec/aftersale/merchantrefuseguarantee` | [商家拒绝保障单申请](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/guarantee/api_merchantrefuseguarantee.md) |
| `search_guarantee_order` | `/channels/ec/aftersale/searchguaranteeorder` | [商家获取保障单列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/guarantee/api_searchguaranteeorder.md) |

### `shop.kf`（`shop/kf.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `cos_upload` | `/channels/ec/commkf/cosupload` | [上传多媒体资源](https://developers.weixin.qq.com/doc/store/shop/API/kf/api_cosupload.md) |
| `send_msg` | `/channels/ec/commkf/sendmsg` | [发送消息](https://developers.weixin.qq.com/doc/store/shop/API/kf/api_sendmsg.md) |

### `shop.qic`（`shop/qic.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_inspect_config` | `/channels/ec/qic/inspect/config/get` | [查询质检仓配置](https://developers.weixin.qq.com/doc/store/shop/API/qic/api_getinspectconfig.md) |
| `get_inspect_submit_config` | `/channels/ec/qic/inspect/submitconfig/get` | [查询送检配置模板信息](https://developers.weixin.qq.com/doc/store/shop/API/qic/api_getinspectsubmitconfig.md) |
| `print_inspect_code` | `/channels/ec/qic/inspect/code/print` | [打印质检码](https://developers.weixin.qq.com/doc/store/shop/API/qic/api_printinspectcode.md) |
| `submit_inspect_info` | `/channels/ec/qic/inspect/submit` | [绑定送检信息](https://developers.weixin.qq.com/doc/store/shop/API/qic/api_submitinspectinfo.md) |
| `register_logistics` | `/channels/ec/qic/inspect/register_logistics` | [自寄快递送检](https://developers.weixin.qq.com/doc/store/shop/API/qic/api_registerlogistics.md) |

### `shop.channels_shop_delivery.address`（`shop/channels_shop_delivery/address.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `add_address` | `/channels/ec/merchant/address/add` | [添加地址](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/address/api_addaddress.md) |
| `get_address_list` | `/channels/ec/merchant/address/list` | [获取地址列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/address/api_getaddresslist.md) |
| `get_address` | `/channels/ec/merchant/address/get` | [获取地址详情](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/address/api_getaddress.md) |
| `update_address` | `/channels/ec/merchant/address/update` | [更新地址](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/address/api_updateaddress.md) |
| `delete_address` | `/channels/ec/merchant/address/delete` | [删除地址](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/address/api_deleteaddress.md) |

### `shop.channels_shop_delivery.merchant`（`shop/channels_shop_delivery/merchant.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `add_freight_template` | `/channels/ec/merchant/addfreighttemplate` | [增加运费模版](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/merchant/api_addfreighttemplate.md) |
| `get_freight_template_detail` | `/channels/ec/merchant/getfreighttemplatedetail` | [查询运费模版](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/merchant/api_getfreighttemplatedetail.md) |
| `get_freight_template_list` | `/channels/ec/merchant/getfreighttemplatelist` | [获取运费模板列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/merchant/api_getfreighttemplatelist.md) |
| `update_freight_template` | `/channels/ec/merchant/updatefreighttemplate` | [更新运费模版](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/merchant/api_updatefreighttemplate.md) |

### `shop.channels_shop_delivery.e_waybill`（`shop/channels_shop_delivery/e_waybill.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `e_waybill_get_template_config` | `/channels/ec/logistics/ewaybill/biz/template/config` | [获取面单标准模板](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_get_template_config.md) |
| `e_waybill_create_template` | `/channels/ec/logistics/ewaybill/biz/template/create` | [新增面单模板](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_createtemplate.md) |
| `e_waybill_del_template` | `/channels/ec/logistics/ewaybill/biz/template/delete` | [删除面单模版](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_deltemplate.md) |
| `e_waybill_update_template` | `/channels/ec/logistics/ewaybill/biz/template/update` | [更新面单模版](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_updatetemplate.md) |
| `e_waybill_get_template` | `/channels/ec/logistics/ewaybill/biz/template/get` | [获取面单模板信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_gettemplate.md) |
| `e_waybill_get_template_by_id` | `/channels/ec/logistics/ewaybill/biz/template/getbyid` | [根据模板ID获取面单模板信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_gettemplatebyid.md) |
| `e_waybill_get_acct` | `/channels/ec/logistics/ewaybill/biz/account/get` | [查询开通的电子面单网点/账号信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_getacct.md) |
| `e_waybill_get_delivery_list` | `/channels/ec/logistics/ewaybill/biz/delivery/get` | [查询开通的快递公司列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_getdeliverylist.md) |
| `e_waybill_pre_create_order` | `/channels/ec/logistics/ewaybill/biz/order/precreate` | [电子面单预取号](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_precreateorder.md) |
| `e_waybill_create_order` | `/channels/ec/logistics/ewaybill/biz/order/create` | [电子面单取号](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_createorder.md) |
| `e_waybill_add_sub_order` | `/channels/ec/logistics/ewaybill/biz/order/addsuborder` | [电子面单子件追加](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_addsuborder.md) |
| `e_waybill_cancel_order` | `/channels/ec/logistics/ewaybill/biz/order/cancel` | [电子面单取消下单](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_cancelorder.md) |
| `e_waybill_get_order` | `/channels/ec/logistics/ewaybill/biz/order/get` | [查询面单详情](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_getorder.md) |
| `get_print_content_supplier` | `/channels/ec/logistics/ewaybill/biz/print/get` | [获取打印报文](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_get_print_content_supplier.md) |
| `e_waybill_print_order` | `/channels/ec/logistics/ewaybill/biz/order/print` | [打印成功通知](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_printorder.md) |
| `e_waybill_batch_print_order` | `/channels/ec/logistics/ewaybill/biz/order/batchprint` | [批量打印通知](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_batchprintorder.md) |
| `get_service_result` | `/channels/ec/logistics/ewaybill/service/get` | [查询电子面单使用的物流服务](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_getserviceresult.md) |
| `e_waybill_update_collection_info` | `/channels/ec/logistics/ewaybill/collection/update` | [修改当面激活服务核验码](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_update_collection_info.md) |

### `shop.channels_shop_delivery.delivery`（`shop/channels_shop_delivery/delivery.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `send_delivery` | `/channels/ec/order/delivery/send` | [订单发货](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/delivery/api_senddelivery.md) |
| `delivery_compensation` | `/channels/ec/order/delivery/compensation` | [订单补发货](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/delivery/api_delivery_compensation.md) |
| `get_delivery_company_list_new` | `/channels/ec/order/deliverycompanylist/new/get` | [获取快递公司列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/delivery/api_getdeliverycompanylistnew.md) |

### `shop.warehouse`（`shop/warehouse.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `create_warehouse` | `/channels/ec/warehouse/create` | [创建区域仓库](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_createwarehouse.md) |
| `get_warehouse_list` | `/channels/ec/warehouse/list/get` | [查询区域仓库列表](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_getwarehouselist.md) |
| `get_warehouse` | `/channels/ec/warehouse/get` | [获取区域仓库](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_getwarehouse.md) |
| `update_warehouse_detail` | `/channels/ec/warehouse/detail/update` | [修改区域仓库详情](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_updatewarehousedetail.md) |
| `add_cover_locations` | `/channels/ec/warehouse/coverlocations/add` | [批量增加覆盖区域](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_addcoverlocations.md) |
| `del_cover_locations` | `/channels/ec/warehouse/coverlocations/del` | [批量删除覆盖区域](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_delcoverlocations.md) |
| `get_address_priority_sort` | `/channels/ec/warehouse/address/prioritysort/get` | [获取指定地址下区域仓库的优先级](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_getaddressprioritysort.md) |
| `set_address_priority_sort` | `/channels/ec/warehouse/address/prioritysort/set` | [设置指定地址下区域仓库的优先级](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_setaddressprioritysort.md) |
| `update_warehouse_stock` | `/channels/ec/warehouse/stock/update` | [更新区域仓库存数量](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_updatewarehousestock.md) |
| `get_warehouse_stock` | `/channels/ec/warehouse/stock/get` | [获取区域仓库存数量](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_getwarehousestock.md) |
| `get_address_code` | `/channels/ec/basics/addresscode/get` | [获取地址行政编码](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_getaddresscode.md) |

### `shop.league.promoter`（`shop/league/promoter.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_promoter` | `/channels/ec/league/promoter/get` | [获取带货者详情信息](https://developers.weixin.qq.com/doc/store/shop/API/league/promoter/api_getpromoter.md) |
| `get_promoter_list` | `/channels/ec/league/promoter/list/get` | [获取带货者列表](https://developers.weixin.qq.com/doc/store/shop/API/league/promoter/api_getpromoterlist.md) |
| `get_talent_product_data` | `/channels/ec/league/talent/getproductdatalist` | [获取带货者商品数据列表](https://developers.weixin.qq.com/doc/store/shop/API/league/promoter/api_gettalentproductdata.md) |
| `update_talent` | `/channels/ec/league/talent/update` | [编辑带货者](https://developers.weixin.qq.com/doc/store/shop/API/league/promoter/api_updatetalent.md) |

### `shop.league.item`（`shop/league/item.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `batch_add_item` | `/channels/ec/league/item/batchadd` | [批量新增联盟商品](https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_batchadditem.md) |
| `get_item` | `/channels/ec/league/item/get` | [获取联盟推广计划详情](https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_getitem.md) |
| `batch_add_head_supplier_item` | `/channels/ec/league/item/headsupplier/batchadd` | [批量新增联盟机构推广](https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_batchaddheadsupplieritem.md) |
| `get_item_list` | `/channels/ec/league/item/list/get` | [获取联盟商品列表](https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_getitemlist.md) |
| `upd_item` | `/channels/ec/league/item/upd` | [更新联盟推广计划信息](https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_upditem.md) |
| `list_spu_promotion_plans` | `/channels/ec/league/promotion/plan/list` | [获取商品推广计划列表](https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_listspupromotionplans.md) |
| `list_spu_promotion_talents` | `/channels/ec/league/promotion/talent/list` | [获取商品推广带货者列表](https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_listspupromotiontalents.md) |

### `shop.brand`（`shop/brand.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `add_brand_logic` | `/shop/ec/brand/add` | [新增品牌资质](https://developers.weixin.qq.com/doc/store/shop/API/brand/api_addbrandlogic.md) |
| `get_all_brands_logic` | `/shop/ec/brand/all` | [获取品牌库列表](https://developers.weixin.qq.com/doc/store/shop/API/brand/api_getallbrandslogic.md) |
| `cancel_audit_brand_logic` | `/shop/ec/brand/audit/cancel` | [撤回品牌资质审核](https://developers.weixin.qq.com/doc/store/shop/API/brand/api_cancelauditbrandlogic.md) |
| `delete_brand_logic` | `/channels/ec/brand/delete` | [删除品牌资质](https://developers.weixin.qq.com/doc/store/shop/API/brand/api_deletebrandlogic.md) |
| `get_brand_logic` | `/channels/ec/brand/get` | [获取品牌资质申请详情](https://developers.weixin.qq.com/doc/store/shop/API/brand/api_getbrandlogic.md) |
| `get_brand_list_logic` | `/channels/ec/brand/list/get` | [获取品牌资质申请列表](https://developers.weixin.qq.com/doc/store/shop/API/brand/api_getbrandlistlogic.md) |
| `update_brand_logic` | `/channels/ec/brand/update` | [更新品牌资质](https://developers.weixin.qq.com/doc/store/shop/API/brand/api_updatebrandlogic.md) |
| `get_valid_brand_list_logic` | `/channels/ec/brand/valid/list/get` | [获取生效中的品牌资质列表](https://developers.weixin.qq.com/doc/store/shop/API/brand/api_getvalidbrandlistlogic.md) |

### `shop.supplier.relation`（`shop/supplier/relation.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_supplier_list` | `/channels/ec/supplier/relation/get_supplier_list` | [获取供货商列表](https://developers.weixin.qq.com/doc/store/shop/API/supplier/relation/api_get_supplier_list.md) |
| `invite_supplier` | `/channels/ec/supplier/relation/invite_supplier` | [申请关联供货商](https://developers.weixin.qq.com/doc/store/shop/API/supplier/relation/api_invite_supplier.md) |

### `shop.supplier.auto`（`shop/supplier/auto.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_distribution` | `/channels/ec/supplier/relation/get_distribute` | [获取分配方式](https://developers.weixin.qq.com/doc/store/shop/API/supplier/auto/api_get_distribution.md) |
| `set_manually_distribution` | `/channels/ec/supplier/relation/set_manually_distribute` | [设置全店订单手动分配](https://developers.weixin.qq.com/doc/store/shop/API/supplier/auto/api_set_manually_distribution.md) |
| `set_all_distribution` | `/channels/ec/supplier/relation/set_all_distribution` | [设置全店订单自动分配](https://developers.weixin.qq.com/doc/store/shop/API/supplier/auto/api_set_all_distribution.md) |
| `set_product_distribution` | `/channels/ec/supplier/relation/set_product_distribute` | [设置按商品自动分配](https://developers.weixin.qq.com/doc/store/shop/API/supplier/auto/api_set_product_distribution.md) |
| `get_product_default_distribution` | `/channels/ec/supplier/relation/get_product_default_distribute` | [获取商品对应的自动分配供货商](https://developers.weixin.qq.com/doc/store/shop/API/supplier/auto/api_get_product_default_distribution.md) |
| `get_product_list` | `/channels/ec/supplier/relation/get_product_list` | [获取按商品自动分配的商品列表](https://developers.weixin.qq.com/doc/store/shop/API/supplier/auto/api_get_product_list.md) |

### `shop.supplier.order`（`shop/supplier/order.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `dropship_assign` | `/channels/ec/order/dropship/assign` | [分配订单代发](https://developers.weixin.qq.com/doc/store/shop/API/supplier/order/api_dropship_assign.md) |
| `dropship_cancel` | `/channels/ec/order/dropship/cancel` | [取消分配代发单](https://developers.weixin.qq.com/doc/store/shop/API/supplier/order/api_dropship_cancel.md) |
| `dropship_get` | `/channels/ec/order/dropship/get` | [查询代发单详情](https://developers.weixin.qq.com/doc/store/shop/API/supplier/order/api_dropship_get.md) |
| `dropship_list` | `/channels/ec/order/dropship/list` | [拉取代发单列表](https://developers.weixin.qq.com/doc/store/shop/API/supplier/order/api_dropship_list.md) |
| `dropship_search` | `/channels/ec/order/dropship/search` | [搜索代发单](https://developers.weixin.qq.com/doc/store/shop/API/supplier/order/api_dropship_search.md) |

### `shop.supply`（`shop/supply.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `supply_order_list` | `/channels/ec/order/supplyorder/list` | [获取供货单列表](https://developers.weixin.qq.com/doc/store/shop/API/supply/api_supplyorder_list.md) |
| `supply_order_get` | `/channels/ec/order/supplyorder/get` | [查询供货单详情](https://developers.weixin.qq.com/doc/store/shop/API/supply/api_supplyorder_get.md) |
| `supply_order_search` | `/channels/ec/order/supplyorder/search` | [搜索供货单](https://developers.weixin.qq.com/doc/store/shop/API/supply/api_supplyorder_search.md) |

### `shop.wecom`（`shop/wecom.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `shop_get_wecom_open_id` | `/channels/ec/wecom/get_wecom_id` | [获取关联账号企微id](https://developers.weixin.qq.com/doc/store/shop/API/wecom/api_shop_get_wecom_openid.md) |

### `shop.mini_and_store.basic`（`shop/mini_and_store/basic.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_download_url` | `/channels/ec/open/get_download_url` | [获取文件下载链接](https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/basic/api_getdownloadurl.md) |
| `upload_ec` | `/channels/ec/open/upload` | [上传资料](https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/basic/api_uploadec.md) |

### `shop.mini_and_store.cooperation_gift`（`shop/mini_and_store/cooperation_gift.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `list_present_activity` | `/channels/ec/b2c/activity/list/promoter/get` | [查询小店礼物活动列表](https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_list_present_activity.md) |
| `get_activity` | `/channels/ec/b2c/activity/info/promoter/get` | [查询礼物活动详情](https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_get_activity.md) |
| `set_present_receiver` | `/channels/ec/order/presentorder/receiver/set` | [指定礼物收礼者](https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_set_present_receiver.md) |
| `create_present_order` | `/channels/ec/order/presentorder/create` | [创建并发送礼物](https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_create_present_order.md) |
| `get_present_list` | `/channels/ec/order/presentlist/get` | [查询礼物订单列表](https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_get_present_list.md) |
| `get_receiver_order_list` | `/channels/ec/order/receiverorderlist/get` | [查询收礼者订单列表](https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_get_receiver_order_list.md) |
| `get_present` | `/channels/ec/order/present/get` | [查询礼物订单详情](https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_get_present.md) |
| `set_present_wish_message` | `/channels/ec/order/presentorder/wishmessage/set` | [指定礼物单祝福语](https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_set_present_wishmessage.md) |

### `shop.compass`（`shop/compass.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_shop_finder_authorization_list` | `/channels/ec/compass/shop/finder/authorization/list/get` | [获取授权视频号列表](https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopfinderauthorizationlist.md) |
| `get_shop_finder_list` | `/channels/ec/compass/shop/finder/list/get` | [获取带货达人列表](https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopfinderlist.md) |
| `get_shop_finder_overall` | `/channels/ec/compass/shop/finder/overall/get` | [获取带货数据概览](https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopfinderoverall.md) |
| `get_shop_finder_product_list` | `/channels/ec/compass/shop/finder/product/list/get` | [获取带货达人商品列表](https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopfinderproductlist.md) |
| `get_shop_finder_product_overall` | `/channels/ec/compass/shop/finder/product/overall/get` | [获取带货达人详情](https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopfinderproductoverall.md) |
| `get_shop_live_list` | `/channels/ec/compass/shop/live/list/get` | [获取店铺开播列表](https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshoplivelist.md) |
| `get_shop_overall` | `/channels/ec/compass/shop/overall/get` | [获取电商数据概览](https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopoverall.md) |
| `get_shop_product_data` | `/channels/ec/compass/shop/product/data/get` | [获取商品详细信息](https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopproductdata.md) |
| `get_shop_product_list` | `/channels/ec/compass/shop/product/list/get` | [获取商品列表](https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopproductlist.md) |
| `get_shop_sale_profile_data` | `/channels/ec/compass/shop/sale/profile/data/get` | [获取店铺人群数据](https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopsaleprofiledata.md) |

### `shop.vip`（`shop/vip.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_vip_user_score` | `/channels/ec/vip/user/score/get` | [获取用户积分](https://developers.weixin.qq.com/doc/store/shop/API/vip/api_getvipuserscore.md) |
| `get_user_info` | `/channels/ec/vip/user/info/get` | [获取用户信息](https://developers.weixin.qq.com/doc/store/shop/API/vip/api_getuserinfo.md) |
| `get_user_list` | `/channels/ec/vip/user/list/get` | [获取用户列表](https://developers.weixin.qq.com/doc/store/shop/API/vip/api_getuserlist.md) |
| `get_user_score_flow_record` | `/channels/ec/vip/user/score/flowrecord/get` | [获取用户积分流水](https://developers.weixin.qq.com/doc/store/shop/API/vip/api_getuserscoreflowrecord.md) |

### `shop.wxa_member.shop`（`shop/wxa_member/shop.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `v3_get_wxa_info` | `/channels/ec/vip/v3/wxa/info/get` | [小店获取关联小程序信息](https://developers.weixin.qq.com/doc/store/shop/API/wxamember/shop/api_v3_getwxainfo.md) |

### `shop.wxa_member.wxa`（`shop/wxa_member/wxa.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `v3_wxa_add_user_info` | `/wxa/vip/user/info/add` | [新增小程序会员信息](https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_adduserinfo.md) |
| `v3_wxa_update_user_info` | `/wxa/vip/user/info/update` | [更新小程序会员信息](https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_updateuserinfo.md) |
| `v3_wxa_get_user_info` | `/wxa/vip/user/info/get` | [获取小程序会员信息](https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_getuserinfo.md) |
| `v3_wxa_get_user_list` | `/wxa/vip/user/list/get` | [获取小程序会员列表](https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_getuserlist.md) |
| `v3_wxa_del_user_info` | `/wxa/vip/user/info/delete` | [删除小程序会员信息](https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_deluserinfo.md) |
| `v3_wxa_get_shop_list` | `/wxa/vip/shop/list/get` | [获取小程序已关联小店列表](https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_getshoplist.md) |

### `shop.subsidy.invoicing`（`shop/subsidy/invoicing.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `query_invoicing_info` | `/channels/ec/subsidy/query_invoicing_info` | [获取国补订单开票信息](https://developers.weixin.qq.com/doc/store/shop/API/subsidy/invoicing/api_query_invoicing_info.md) |
| `upload_invoice_info` | `/channels/ec/subsidy/upload_invoice_info` | [上传国补订单发票信息](https://developers.weixin.qq.com/doc/store/shop/API/subsidy/invoicing/api_upload_invoice_info.md) |
| `upload_invoice_file` | `/channels/ec/subsidy/upload_invoice_file` | [上传国补订单发票文件](https://developers.weixin.qq.com/doc/store/shop/API/subsidy/invoicing/api_upload_invoice_file.md) |

### `shop.platform_kf`（`shop/platform_kf.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_ticket_class_config` | `/channels/ec/platformkf/getticketclassconfig` | [查询工单分类配置](https://developers.weixin.qq.com/doc/store/shop/API/platformkf/api_getticketclassconfig.md) |
| `get_mch_ticket_list` | `/channels/ec/platformkf/getmchticketlist` | [获取商家工单列表](https://developers.weixin.qq.com/doc/store/shop/API/platformkf/api_getmchticketlist.md) |
| `get_mch_ticket_detail` | `/channels/ec/platformkf/getmchticketdetail` | [查询工单详情](https://developers.weixin.qq.com/doc/store/shop/API/platformkf/api_getmchticketdetail.md) |
| `operate_mch_ticket` | `/channels/ec/platformkf/operatemchticket` | [商户处理商家工单](https://developers.weixin.qq.com/doc/store/shop/API/platformkf/api_operatemchticket.md) |

## talent

[微信官方接口目录](https://developers.weixin.qq.com/doc/store/talent/openapi/index.md)

### `talent.basics`（`talent/basics.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_access_token` | `/cgi-bin/token` | [获取接口调用凭据](https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_getaccesstoken.md) |
| `get_api_quota` | `/cgi-bin/openapi/quota/get` | [查询API调用额度](https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_getapiquota.md) |
| `clear_quota` | `/cgi-bin/clear_quota` | [重置API调用次数](https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_clearquota.md) |
| `clear_quota_by_app_secret` | `/cgi-bin/clear_quota/v2` | [使用AppSecret重置API调用次数](https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_clearquotabyappsecret.md) |
| `clear_api_quota` | `/cgi-bin/openapi/quota/clear` | [重置指定API调用次数](https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_clearapiquota.md) |
| `get_api_domain_ip` | `/cgi-bin/get_api_domain_ip` | [获取微信API服务器IP](https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_getapidomainip.md) |
| `get_callback_ip` | `/cgi-bin/getcallbackip` | [获取微信推送服务器IP](https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_getcallbackip.md) |
| `callback_check` | `/cgi-bin/callback/check` | [网络通信检测](https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_callbackcheck.md) |

### `talent.order`（`talent/order.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_order_list` | `/channels/ec/talent/get_order_list` | [获取佣金单列表](https://developers.weixin.qq.com/doc/store/talent/openapi/order/api_get_order_list.md) |
| `get_order_detail` | `/channels/ec/talent/get_order_detail` | [获取佣金单详情](https://developers.weixin.qq.com/doc/store/talent/openapi/order/api_get_order_detail.md) |

### `talent.window`（`talent/window.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_product_list` | `/channels/ec/talent/window/product/list/get` | [获取达人橱窗商品列表](https://developers.weixin.qq.com/doc/store/talent/openapi/window/api_get_product_list.md) |
| `get_product_detail` | `/channels/ec/talent/window/product/get` | [获取达人橱窗商品详情](https://developers.weixin.qq.com/doc/store/talent/openapi/window/api_get_product_detail.md) |

## league_head_supplier

[微信官方接口目录](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/index.md)

### `league_head_supplier.basic`（`league_head_supplier/basic.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_access_token` | `/cgi-bin/token` | [获取接口调用凭据](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_getaccesstoken.md) |
| `get_stable_access_token` | `/cgi-bin/stable_token` | [获取稳定版接口调用凭据](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_getstableaccesstoken.md) |
| `get_api_quota` | `/cgi-bin/openapi/quota/get` | [查询API调用额度](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_getapiquota.md) |
| `clear_quota` | `/cgi-bin/clear_quota` | [重置API调用次数](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_clearquota.md) |
| `clear_quota_by_app_secret` | `/cgi-bin/clear_quota/v2` | [使用AppSecret重置API调用次数](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_clearquotabyappsecret.md) |
| `clear_api_quota` | `/cgi-bin/openapi/quota/clear` | [重置指定API调用次数](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_clearapiquota.md) |
| `get_api_domain_ip` | `/cgi-bin/get_api_domain_ip` | [获取微信API服务器IP](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_getapidomainip.md) |
| `get_callback_ip` | `/cgi-bin/getcallbackip` | [获取微信推送服务器IP](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_getcallbackip.md) |
| `callback_check` | `/cgi-bin/callback/check` | [网络通信检测](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_callbackcheck.md) |

### `league_head_supplier.shop`（`league_head_supplier/shop.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_product_detail` | `/channels/ec/league/headsupplier/productdetail/get` | [获取商品基础详情](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/shop/api_getproductdetail.md) |
| `get_subscribe_product` | `/channels/ec/league/headsupplier/subscription/getsubscribe` | [获取订阅的商品列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/shop/api_getsubscribeproduct.md) |
| `subscribe_product` | `/channels/ec/league/headsupplier/subscription/subscribe` | [商品订阅](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/shop/api_subscribeproduct.md) |
| `unsubscribe_product` | `/channels/ec/league/headsupplier/subscription/unsubscribe` | [取消商品订阅](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/shop/api_unsubscribeproduct.md) |
| `league_get_product_activity_info` | `/channels/ec/league/headsupplier/product/getactivity` | [获取商品活动补贴信息](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/shop/api_league_get_product_activity_info.md) |

### `league_head_supplier.category`（`league_head_supplier/category.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_all_category_from_league` | `/channels/ec/category/league/all` | [获取所有类目](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/category/api_getallcategoryfromleague.md) |

### `league_head_supplier.order`（`league_head_supplier/order.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_order` | `/channels/ec/league/headsupplier/order/get` | [获取佣金单详情](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/order/api_getorder.md) |
| `get_order_list` | `/channels/ec/league/headsupplier/order/list/get` | [获取佣金单列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/order/api_getorderlist.md) |

### `league_head_supplier.balance`（`league_head_supplier/balance.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_balance` | `/channels/ec/league/headsupplier/funds/balance/get` | [获取机构账户余额](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/balance/api_getbalance.md) |
| `get_funds_flow_detail` | `/channels/ec/league/headsupplier/funds/flowdetail/get` | [获取资金流水详情](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/balance/api_getfundsflowdetail.md) |
| `get_funds_flow_list` | `/channels/ec/league/headsupplier/funds/flowlist/get` | [获取资金流水列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/balance/api_getfundsflowlist.md) |

### `league_head_supplier.head_supplier`（`league_head_supplier/head_supplier.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_shop` | `/channels/ec/league/headsupplier/shop/get` | [获取合作小店详情](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/headsupplier/api_getshop.md) |
| `get_shop_list` | `/channels/ec/league/headsupplier/shop/list/get` | [获取合作小店列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/headsupplier/api_getshoplist.md) |
| `get_shop_lock_time` | `/channels/ec/league/headsupplier/lockcustomertime/getlocktime` | [获取店铺自定义的推广锁客时效](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/headsupplier/api_getshoplocktime.md) |
| `update_hs_relation` | `/channels/ec/league/headsupplier/headsupplierrelation/update` | [更新机构合作关系](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/headsupplier/api_update_hs_relation.md) |

### `league_head_supplier.open_talent.window`（`league_head_supplier/open_talent/window.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `add_window` | `/channels/ec/league/headsupplier/window/add` | [添加机构商品到橱窗](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_addwindow.md) |
| `get_window_auth` | `/channels/ec/league/headsupplier/windowauth/get` | [获取达人橱窗授权链接](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_getwindowauth.md) |
| `get_window_auth_status` | `/channels/ec/league/headsupplier/windowauth/status/get` | [获取达人橱窗授权状态](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_getwindowauthstatus.md) |
| `get_window_detail` | `/channels/ec/league/headsupplier/window/getdetail` | [查询橱窗上机构商品详情](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_getwindowdetail.md) |
| `get_all_window` | `/channels/ec/league/headsupplier/window/getall` | [查询橱窗上机构商品列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_getallwindow.md) |
| `remove_window` | `/channels/ec/league/headsupplier/window/remove` | [从橱窗移除机构商品](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_removewindow.md) |

### `league_head_supplier.open_talent.get_shop`（`league_head_supplier/open_talent/get_shop.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_cooperative_item_list` | `/channels/ec/league/headsupplier/cooperativeitem/list/get` | [获取合作商品列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_getcooperativeitemlist.md) |
| `list_selection_products` | `/channels/ec/league/headsupplier/selectionproducts/list/get` | [获取机构选品广场商品列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_listselectionproducts.md) |
| `get_item_promotion_detail` | `/channels/ec/league/headsupplier/item/promotiondetail/get` | [获取商品推广参数详情](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_getitempromotiondetail.md) |
| `add_sub_item` | `/channels/ec/league/headsupplier/subitem/add` | [配置达人佣金率](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_addsubitem.md) |
| `get_sub_item_list` | `/channels/ec/league/headsupplier/subitem/list/get` | [获取机构配置达人佣金计划列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_getsubitemlist.md) |
| `add_cooperative_item` | `/channels/ec/league/headsupplier/cooperativeitem/add` | [机构添加合作商品](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_addcooperativeitem.md) |
| `add_second_head_supplier_item` | `/channels/ec/league/headsupplier/secondheadsupplieritem/add` | [机构给帮卖机构供货](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_add_secondheadsupplier_item.md) |
| `get_second_head_supplier_item_list` | `/channels/ec/league/headsupplier/secondheadsupplieritem/getlist` | [机构获取已添加的推广计划](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_get_secondheadsupplier_itemlist.md) |
| `update_second_head_supplier_item` | `/channels/ec/league/headsupplier/secondheadsupplieritem/update` | [机构更新或删除已添加的推广计划](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_update_secondheadsupplier_item.md) |

### `league_head_supplier.sharer.account`（`league_head_supplier/sharer/account.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_promoter_register_and_bind_status` | `/channels/ec/promoter/get_promoter_register_and_bind_status` | [获取推客的注册状态以及和机构的绑定状态](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_getpromoterregisterandbindstatus.md) |
| `set_sharer_commission_info` | `/channels/ec/promoter/set_sharer_commission_info` | [设置推客的的分佣类型和比例信息](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_setsharercommissioninfo.md) |
| `get_bind_sharer_list` | `/channels/ec/promoter/get_bind_sharer_list` | [获取机构绑定的推客信息](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_getbindsharerlist.md) |
| `mmec_promoter_head_supplier_unbind_promoter` | `/channels/ec/promoter/headsupplier_unbind_promoter` | [机构解绑推客](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_mmecpromoter_headsupplier_unbind_promoter.md) |
| `get_bind_shop_list` | `/channels/ec/promoter/get_bind_shop_list` | [获取合作的小店列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_getbindshoplist.md) |
| `get_bind_shop_promoter_list` | `/channels/ec/promoter/get_bind_shop_promoter_list` | [获取合作小店的关联账号列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_getbindshoppromoterlist.md) |
| `get_bind_talent_list` | `/channels/ec/promoter/get_bind_talent_list` | [获取合作的带货者列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_getbindtalentlist.md) |

### `league_head_supplier.sharer.get_shop`（`league_head_supplier/sharer/get_shop.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_product_promotion_link_info` | `/channels/ec/promoter/get_product_promotion_link_info` | [获取推客对某个商品的推广短链](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_getproductpromotionlinkinfo.md) |
| `get_product_promotion_qr_code_info` | `/channels/ec/promoter/get_product_promotion_qrcode_info` | [获取推客对某个商品的推广二维码](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_getproductpromotionqrcodeinfo.md) |
| `get_promote_product_detail` | `/channels/ec/promoter/get_promote_product_detail` | [获取可推广的商品详情](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_getpromoteproductdetail.md) |
| `get_promote_product_list` | `/channels/ec/promoter/get_promote_product_list` | [获取可推广的商品id列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_getpromoteproductlist.md) |
| `get_promoter_single_product_promotion_info` | `/channels/ec/promoter/get_promoter_single_product_promotion_info` | [获取某个推客某个商品的内嵌商品卡片product_promotion_link](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_getpromotersingleproductpromotioninfo.md) |
| `get_sharer_product_commission_info` | `/channels/ec/promoter/get_sharer_product_commission_info` | [获取推客的某个商品的推广分佣比例](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_getsharerproductcommissioninfo.md) |
| `set_sharer_product_commission_info` | `/channels/ec/promoter/set_sharer_product_commission_info` | [设置推客的单个商品的分佣比例信息](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_setsharerproductcommissioninfo.md) |
| `get_promoter_product_share_stats` | `/channels/ec/league/headsupplier/promoteraction/getproductsharestats` | [获取商品推广统计数据](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_getpromoterproductsharestats.md) |

### `league_head_supplier.sharer.coupon`（`league_head_supplier/sharer/coupon.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_promote_cooperative_coupon_list` | `/channels/ec/promoter/get_cooperative_coupon_list` | [获取定向券ID列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_getpromotecooperativecouponlist.md) |
| `get_promote_coupon_detail` | `/channels/ec/promoter/get_coupon_detail` | [获取券ID对应的详情内容](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_getpromotecoupondetail.md) |
| `get_promote_coupon_promoter_share_link` | `/channels/ec/promoter/get_coupon_promoter_share_link` | [获取某个券ID对应的小程序内嵌微信小店优惠券推广参数](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_getpromotecouponpromotersharelink.md) |
| `get_promote_coupon_qr_code` | `/channels/ec/promoter/get_coupon_qr_code` | [获取某个券ID对应的推广二维码](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_getpromotecouponqrcode.md) |
| `get_promote_coupon_short_link` | `/channels/ec/promoter/get_coupon_short_link` | [获取某个券ID对应的推广短链](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_getpromotecouponshortlink.md) |
| `get_promote_publish_coupon_list` | `/channels/ec/promoter/get_public_coupon_list` | [获取公开券ID列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_getpromotepublishcouponlist.md) |
| `set_coupon_to_head_supplier` | `/channels/ec/promoter/set_coupon_to_headsupplier` | [分发优惠券给其他机构](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_set_coupon_to_headsupplier.md) |
| `get_coupon_to_head_supplier` | `/channels/ec/promoter/get_coupon_to_headsupplier` | [获取分发给其他机构的优惠券](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_get_coupon_to_headsupplier.md) |

### `league_head_supplier.sharer.live`（`league_head_supplier/sharer/live.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_live_protection_qr_code` | `/channels/ec/league/headsupplier/liveprotection/getqrcode` | [获取直播大场保护的提报二维码](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getliveprotectionqrcode.md) |
| `get_live_commission_product_list` | `/channels/ec/promoter/get_live_commission_product_list` | [获取某个带货者当前直播的带货商品列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivecommissionproductlist.md) |
| `get_live_notice_record_list` | `/channels/ec/promoter/get_live_notice_record_list` | [获取带货者的直播预约列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivenoticerecordlist.md) |
| `get_live_notice_record_qr_code` | `/channels/ec/promoter/get_live_notice_record_qr_code` | [为某个推客生成单个直播预约的推广二维码](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivenoticerecordqrcode.md) |
| `get_live_notice_reservation_info` | `/channels/ec/promoter/get_live_notice_reservation_info` | [获取直播预约的单个推客的推广预约人数](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivenoticereservationinfo.md) |
| `get_live_record_list` | `/channels/ec/promoter/get_live_record_list` | [获取带货者的直播列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getliverecordlist.md) |
| `get_live_record_qr_code` | `/channels/ec/promoter/get_live_record_qr_code` | [为某个推客生成单个直播的推广二维码](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getliverecordqrcode.md) |
| `get_shop_live_commission_product_list` | `/channels/ec/promoter/get_shop_live_commission_product_list` | [获取小店关联账号的当前直播的自营商品列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshoplivecommissionproductlist.md) |
| `get_shop_live_notice_record_list` | `/channels/ec/promoter/get_shop_live_notice_record_list` | [获取小店关联账号的预约直播列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshoplivenoticerecordlist.md) |
| `get_shop_live_notice_record_qr_code` | `/channels/ec/promoter/get_shop_live_notice_record_qr_code` | [为推客生成小店关联账号直播预约的推广二维码](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshoplivenoticerecordqrcode.md) |
| `get_shop_live_record_list` | `/channels/ec/promoter/get_shop_live_record_list` | [获取小店关联账号的直播列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshopliverecordlist.md) |
| `get_shop_live_record_qr_code` | `/channels/ec/promoter/get_shop_live_record_qr_code` | [为推客生成小店关联账号直播的推广二维码](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshopliverecordqrcode.md) |
| `get_shop_live_notice_promoter_share_link` | `/channels/ec/promoter/get_shop_live_notice_promoter_share_link` | [为推客获取小店关联账号直播预约的推广参数](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshoplivenoticepromotersharelink.md) |
| `get_live_notice_promoter_share_link` | `/channels/ec/promoter/get_live_notice_promoter_share_link` | [生成某个带货者的用于直播预约的推广参数](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivenoticepromotersharelink.md) |
| `get_live_notice_stats` | `/channels/ec/league/headsupplier/promoteraction/getlivenoticestats` | [获取直播预告推广统计数据](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivenoticestats.md) |
| `get_promoter_live_stats` | `/channels/ec/league/headsupplier/promoteraction/getlivestats` | [获取直播推广统计数据](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getpromoterlivestats.md) |

### `league_head_supplier.sharer.video`（`league_head_supplier/sharer/video.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_feed_list` | `/channels/ec/promoter/get_feed_list` | [获取带货者推广的短视频信息](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/video/api_getfeedlist.md) |
| `get_feed_promotion_info` | `/channels/ec/promoter/get_feed_promotion_info` | [生成某个带货者的某些短视频内嵌短视频卡片需要的feedtoken](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/video/api_getfeedpromotioninfo.md) |
| `get_shop_feed_list` | `/channels/ec/promoter/get_shop_feed_list` | [获取小店关联账号的短视频列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/video/api_getshopfeedlist.md) |
| `get_shop_feed_promotion_info` | `/channels/ec/promoter/get_shop_feed_promotion_info` | [生成小店关联账号的短视频内嵌小程序推广信息](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/video/api_getshopfeedpromotioninfo.md) |

### `league_head_supplier.sharer.article`（`league_head_supplier/sharer/article.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_shop_mp_article_list` | `/channels/ec/promoter/get_shop_mp_article_list` | [获取小店关联账号的文章列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/article/api_getshopmparticlelist.md) |
| `get_talent_biz_article_list` | `/channels/ec/promoter/get_talent_biz_article_list` | [获取某个带货者可推广文章列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/article/api_gettalentbizarticlelist.md) |

### `league_head_supplier.sharer.clue`（`league_head_supplier/sharer/clue.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_clue` | `/channels/ec/league/headsupplier/clue/get` | [推客机构获取内容推广的自营商品订单详情](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/clue/api_getclue.md) |
| `get_clue_list` | `/channels/ec/league/headsupplier/clue/list/get` | [推客机构获取内容推广的自营商品订单列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/clue/api_getcluelist.md) |

## supplier

[微信官方接口目录](https://developers.weixin.qq.com/doc/store/supplier/api/index.md)

### `supplier.basics`（`supplier/basics.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_access_token` | `/cgi-bin/token` | [获取接口调用凭据](https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_getaccesstoken.md) |
| `get_api_quota` | `/cgi-bin/openapi/quota/get` | [查询API调用额度](https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_getapiquota.md) |
| `clear_quota` | `/cgi-bin/clear_quota` | [重置API调用次数](https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_clearquota.md) |
| `clear_quota_by_app_secret` | `/cgi-bin/clear_quota/v2` | [使用AppSecret重置API调用次数](https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_clearquotabyappsecret.md) |
| `clear_api_quota` | `/cgi-bin/openapi/quota/clear` | [重置指定API调用次数](https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_clearapiquota.md) |
| `get_api_domain_ip` | `/cgi-bin/get_api_domain_ip` | [获取微信API服务器IP](https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_getapidomainip.md) |
| `get_callback_ip` | `/cgi-bin/getcallbackip` | [获取微信推送服务器IP](https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_getcallbackip.md) |
| `callback_check` | `/cgi-bin/callback/check` | [网络通信检测](https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_callbackcheck.md) |

### `supplier.account`（`supplier/account.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_supplier_base_info` | `/channels/ec/supplier/base/get_supplier_base_info` | [获取供货商基础信息](https://developers.weixin.qq.com/doc/store/supplier/api/account/api_get_supplier_base_info.md) |

### `supplier.dropship.dropship_relation`（`supplier/dropship/dropship_relation.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_ec_list` | `/channels/ec/supplier/relation/get_ec_list` | [获取关联的商家列表](https://developers.weixin.qq.com/doc/store/supplier/api/dropship/dropship-relation/api_get_ec_list.md) |
| `accept_invitation` | `/channels/ec/supplier/relation/accept_invitation` | [同意商家关联申请](https://developers.weixin.qq.com/doc/store/supplier/api/dropship/dropship-relation/api_accept_invitation.md) |
| `reject_invitation` | `/channels/ec/supplier/relation/reject_invitation` | [拒绝商家关联申请](https://developers.weixin.qq.com/doc/store/supplier/api/dropship/dropship-relation/api_reject_invitation.md) |

### `supplier.dropship.dropship_order`（`supplier/dropship/dropship_order.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `dropship_list` | `/channels/ec/order/dropship/supplier/list` | [获取代发单列表](https://developers.weixin.qq.com/doc/store/supplier/api/dropship/dropship-order/api_dropship_list.md) |
| `dropship_get` | `/channels/ec/order/dropship/supplier/get` | [查询代发单详情](https://developers.weixin.qq.com/doc/store/supplier/api/dropship/dropship-order/api_dropship_get.md) |
| `dropship_search` | `/channels/ec/order/dropship/supplier/search` | [搜索代发单](https://developers.weixin.qq.com/doc/store/supplier/api/dropship/dropship-order/api_dropship_search.md) |

### `supplier.supply.supply_category`（`supplier/supply/supply_category.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_all_category` | `/shop/ec/category/all` | [获取所有类目](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getallcategory.md) |
| `get_category_detail` | `/shop/ec/category/detail` | [获取类目信息](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getcategorydetail.md) |
| `add_category` | `/channels/ec/category/add` | [申请类目](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_addcategory.md) |
| `cancel_audit_category` | `/shop/ec/category/audit/cancel` | [撤销类目审核](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_cancelauditcategory.md) |
| `get_category_relation_list` | `/shop/ec/category/get_category_relation_list` | [获取店铺的类目权限列表](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getcategoryrelationlist.md) |
| `get_category_relation_detail` | `/shop/ec/category/get_category_relation_detail` | [获取店铺的类目权限详情](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getcategoryrelationdetail.md) |
| `get_biz_cat_flow_list` | `/shop/ec/category/getbizcatflowlist` | [获取店铺的类目审核单列表](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getbizcatflowlist.md) |
| `get_biz_cat_flow_detail` | `/shop/ec/category/getbizcatflowdetail` | [获取店铺的类目审核单详情](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getbizcatflowdetail.md) |

### `supplier.supply.supply_product`（`supplier/supply/supply_product.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_category_product_rule` | `/shop/ec/category/getcategoryproductrule` | [获取类目下商品发布规则](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_getcategoryproductrule.md) |
| `add_supply_product` | `/channels/ec/supplier/product/add` | [添加货品](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_addsupplyproduct.md) |
| `update_supply_product` | `/channels/ec/supplier/product/update` | [更新货品](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_updatesupplyproduct.md) |
| `get_supply_product` | `/channels/ec/supplier/product/get` | [获取货品详情](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_getsupplyproduct.md) |
| `get_supply_product_list` | `/channels/ec/supplier/product/list/get` | [获取货品列表](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_getsupplyproductlist.md) |
| `delete_supply_product` | `/channels/ec/supplier/product/delete` | [删除货品](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_deletesupplyproduct.md) |
| `listing_supply_product` | `/channels/ec/supplier/product/listing` | [上架货品](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_listingsupplyproduct.md) |
| `delisting_supply_product` | `/channels/ec/supplier/product/delisting` | [下架货品](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_delistingsupplyproduct.md) |
| `cancel_audit_supply_product` | `/channels/ec/supplier/product/audit/cancel` | [撤回货品审核](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_cancelauditsupplyproduct.md) |
| `update_supply_product_audit_free` | `/channels/ec/supplier/product/auditfree` | [免审更新货品](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_updatesupplyproductauditfree.md) |
| `product_classify` | `/channels/ec/product/category/classify` | [类目推荐](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_product_classify.md) |
| `external_product_mapping_new` | `/channels/ec/product/externalproductmappingnew` | [商品属性映射及推荐](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_externalproductmappingnew.md) |

### `supplier.supply.supply_product_stock`（`supplier/supply/supply_product_stock.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `batch_get_stock` | `/channels/ec/product/stock/batchget` | [批量获取库存信息](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product-stock/api_batchgetstock.md) |
| `get_stock` | `/channels/ec/product/stock/get` | [获取库存](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product-stock/api_getstock.md) |
| `get_stock_flow` | `/channels/ec/product/stock/getflow` | [获取库存流水](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product-stock/api_getstockflow.md) |
| `update_stock` | `/channels/ec/product/stock/update` | [快速更新库存](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product-stock/api_updatestock.md) |

### `supplier.supply.freight_template`（`supplier/supply/freight_template.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `add_freight_template` | `/channels/ec/merchant/addfreighttemplate` | [增加运费模版](https://developers.weixin.qq.com/doc/store/supplier/api/supply/freight-template/api_addfreighttemplate.md) |
| `get_freight_template_detail` | `/channels/ec/merchant/getfreighttemplatedetail` | [查询运费模版](https://developers.weixin.qq.com/doc/store/supplier/api/supply/freight-template/api_getfreighttemplatedetail.md) |
| `get_freight_template_list` | `/channels/ec/merchant/getfreighttemplatelist` | [获取运费模板列表](https://developers.weixin.qq.com/doc/store/supplier/api/supply/freight-template/api_getfreighttemplatelist.md) |
| `update_freight_template` | `/channels/ec/merchant/updatefreighttemplate` | [更新运费模版](https://developers.weixin.qq.com/doc/store/supplier/api/supply/freight-template/api_updatefreighttemplate.md) |

### `supplier.supply.supply_order`（`supplier/supply/supply_order.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `supply_order_list` | `/channels/ec/order/supplyorder/supplier/list` | [获取供货单列表](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-order/api_supplyorder_list.md) |
| `supply_order_get` | `/channels/ec/order/supplyorder/supplier/get` | [查询供货单详情](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-order/api_supplyorder_get.md) |
| `supply_order_search` | `/channels/ec/order/supplyorder/supplier/search` | [搜索供货单](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-order/api_supplyorder_search.md) |

### `supplier.delivery.address`（`supplier/delivery/address.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `add_address` | `/channels/ec/merchant/address/add` | [添加地址](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/address/api_addaddress.md) |
| `get_address_list` | `/channels/ec/merchant/address/list` | [获取地址列表](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/address/api_getaddresslist.md) |
| `get_address` | `/channels/ec/merchant/address/get` | [获取地址详情](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/address/api_getaddress.md) |
| `update_address` | `/channels/ec/merchant/address/update` | [更新地址](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/address/api_updateaddress.md) |
| `delete_address` | `/channels/ec/merchant/address/delete` | [删除地址](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/address/api_deleteaddress.md) |

### `supplier.delivery.electronic`（`supplier/delivery/electronic.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `e_waybill_get_template_config` | `/channels/ec/logistics/ewaybill/biz/template/config` | [获取面单标准模板](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_get_template_config.md) |
| `e_waybill_create_template` | `/channels/ec/logistics/ewaybill/biz/template/create` | [新增面单模板](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_createtemplate.md) |
| `e_waybill_del_template` | `/channels/ec/logistics/ewaybill/biz/template/delete` | [删除面单模版](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_deltemplate.md) |
| `e_waybill_update_template` | `/channels/ec/logistics/ewaybill/biz/template/update` | [更新面单模版](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_updatetemplate.md) |
| `e_waybill_get_template` | `/channels/ec/logistics/ewaybill/biz/template/get` | [获取面单模板信息](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_gettemplate.md) |
| `e_waybill_get_template_by_id` | `/channels/ec/logistics/ewaybill/biz/template/getbyid` | [根据模板ID获取面单模板信息](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_gettemplatebyid.md) |
| `e_waybill_get_acct` | `/channels/ec/logistics/ewaybill/biz/account/get` | [查询开通的电子面单网点/账号信息](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_getacct.md) |
| `get_delivery_company_list_new` | `/channels/ec/order/deliverycompanylist/new/get` | [获取快递公司列表](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_getdeliverycompanylistnew.md) |
| `e_waybill_get_delivery_list` | `/channels/ec/logistics/ewaybill/biz/delivery/get` | [查询开通的快递公司列表](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_getdeliverylist.md) |
| `e_waybill_pre_create_order` | `/channels/ec/logistics/ewaybill/biz/order/precreate` | [电子面单预取号](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_precreateorder.md) |
| `e_waybill_create_order` | `/channels/ec/logistics/ewaybill/biz/order/create` | [电子面单取号](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_createorder.md) |
| `e_waybill_add_sub_order` | `/channels/ec/logistics/ewaybill/biz/order/addsuborder` | [电子面单子件追加](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_addsuborder.md) |
| `e_waybill_cancel_order` | `/channels/ec/logistics/ewaybill/biz/order/cancel` | [电子面单取消下单](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_cancelorder.md) |
| `e_waybill_get_order` | `/channels/ec/logistics/ewaybill/biz/order/get` | [查询面单详情](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_getorder.md) |
| `get_print_content_supplier` | `/channels/ec/logistics/ewaybill/biz/order/getprintinfo` | [获取打印报文](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_get_print_content_supplier.md) |
| `e_waybill_print_order` | `/channels/ec/logistics/ewaybill/biz/order/print` | [打印成功通知](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_printorder.md) |
| `e_waybill_batch_print_order` | `/channels/ec/logistics/ewaybill/biz/order/batchprint` | [批量打印通知](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_batchprintorder.md) |

### `supplier.delivery.shipping`（`supplier/delivery/shipping.py`）

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `delivery_send` | `/channels/ec/order/dropship/supplier/delivery/send` | [代发单与供货单发货](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/shipping/api_delivery_send.md) |
| `delivery_update` | `/channels/ec/order/dropship/supplier/delivery/update` | [修改代发单与供货单物流](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/shipping/api_delivery_update.md) |
