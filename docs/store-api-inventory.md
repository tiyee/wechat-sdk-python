# 微信小店 API 接口与文件清单

本清单配合[微信小店 API 开发计划](./store-development-plan.md)使用。每节标题为相对于 `src/wechat_sdk/store/api/` 的计划文件，表中列出该文件的公开方法。点击中文接口名可查看官方详情。请求路径取自目录，HTTP 方法、参数和权限以详情页为准。

## shop

[微信官方接口目录](https://developers.weixin.qq.com/doc/store/shop/API/index.md)

### `shop/apimgnt/common.py`

阶段 1，共 10 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getaccesstoken` | `/cgi-bin/token` | [获取接口调用凭据](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getaccesstoken.md) |
| `getstableaccesstoken` | `/cgi-bin/stable_token` | [获取稳定版接口调用凭据](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getstableaccesstoken.md) |
| `getapiquota` | `/cgi-bin/openapi/quota/get` | [查询API调用额度](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getapiquota.md) |
| `getridinfo` | `/cgi-bin/openapi/rid/get` | [查询rid信息](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getridinfo.md) |
| `clearquota` | `/cgi-bin/clear_quota` | [重置API调用次数](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_clearquota.md) |
| `clearapiquota` | `/cgi-bin/openapi/quota/clear` | [重置指定API调用次数](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_clearapiquota.md) |
| `clearquotabyappsecret` | `/cgi-bin/clear_quota/v2` | [使用AppSecret重置API调用次数](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_clearquotabyappsecret.md) |
| `callbackcheck` | `/cgi-bin/callback/check` | [网络通信检测](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_callbackcheck.md) |
| `getapidomainip` | `/cgi-bin/get_api_domain_ip` | [获取微信API服务器IP](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getapidomainip.md) |
| `getcallbackip` | `/cgi-bin/getcallbackip` | [获取微信推送服务器IP](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getcallbackip.md) |

### `shop/apimgnt/resource.py`

阶段 3，共 8 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `img_upload` | `/shop/ec/basics/img/upload` | [上传图片](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_img_upload.md) |
| `getdatabymediaid` | `/channels/ec/basics/media/get` | [通过mediaid获取数据](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_getdatabymediaid.md) |
| `qualificationupload` | `/shop/ec/basics/qualification/upload` | [上传资质图片](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_qualificationupload.md) |
| `img_uploadv2` | `/shop/ec/basics/img/uploadv2` | [上传图片V2](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_img_uploadv2.md) |
| `video_initupload` | `/shop/ec/basics/video/initupload` | [申请上传视频](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_video_initupload.md) |
| `video_uploadpart` | `/shop/ec/basics/video/uploadpart` | [上传视频数据分块](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_video_uploadpart.md) |
| `video_finishupload` | `/shop/ec/basics/video/finishupload` | [完成视频上传](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_video_finishupload.md) |
| `video_getplayinfo` | `/shop/ec/basics/video/getplayinfo` | [获取上传后的视频临时URL](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/resource/api_video_getplayinfo.md) |

### `shop/storemanage.py`

阶段 3，共 4 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `mmecapi_basicinfo` | `/channels/ec/basics/info/get` | [获取店铺基本信息](https://developers.weixin.qq.com/doc/store/shop/API/storemanage/api_mmecapi_basicinfo.md) |
| `getshoph5url` | `/channels/ec/basics/shop/h5url/get` | [获取店铺H5链接](https://developers.weixin.qq.com/doc/store/shop/API/storemanage/api_getshoph5url.md) |
| `getshopqrcode` | `/channels/ec/basics/shop/qrcode/get` | [获取店铺二维码](https://developers.weixin.qq.com/doc/store/shop/API/storemanage/api_getshopqrcode.md) |
| `getshoptaglink` | `/channels/ec/basics/shop/taglink/get` | [获取店铺口令](https://developers.weixin.qq.com/doc/store/shop/API/storemanage/api_getshoptaglink.md) |

### `shop/homepage/storewindow.py`

阶段 5，共 4 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getstorewindowproductlist` | `/channels/ec/store/window/product/list/get` | [获取主页展示商品列表](https://developers.weixin.qq.com/doc/store/shop/API/homepage/storewindow/api_getstorewindowproductlist.md) |
| `reorderstorewindowproduct` | `/channels/ec/store/window/product/reorder` | [重新排序主页展示商品](https://developers.weixin.qq.com/doc/store/shop/API/homepage/storewindow/api_reorderstorewindowproduct.md) |
| `hidestorewindowproduct` | `/channels/ec/store/window/product/hide` | [隐藏小店主页商品](https://developers.weixin.qq.com/doc/store/shop/API/homepage/storewindow/api_hidestorewindowproduct.md) |
| `settopstorewindowproduct` | `/channels/ec/store/window/product/settop` | [置顶小店主页商品](https://developers.weixin.qq.com/doc/store/shop/API/homepage/storewindow/api_settopstorewindowproduct.md) |

### `shop/homepage/background.py`

阶段 5，共 4 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `submitbackgroundapply` | `/channels/ec/basics/homepage/background/apply/submit` | [提交背景图申请](https://developers.weixin.qq.com/doc/store/shop/API/homepage/background/api_submitbackgroundapply.md) |
| `getbackground` | `/channels/ec/basics/homepage/background/get` | [查询背景图](https://developers.weixin.qq.com/doc/store/shop/API/homepage/background/api_getbackground.md) |
| `removebackground` | `/channels/ec/basics/homepage/background/remove` | [清空主页背景图并撤销流程中的申请](https://developers.weixin.qq.com/doc/store/shop/API/homepage/background/api_removebackground.md) |
| `cancelbackgroundapply` | `/channels/ec/basics/homepage/background/apply/cancel` | [撤销主页背景图申请](https://developers.weixin.qq.com/doc/store/shop/API/homepage/background/api_cancelbackgroundapply.md) |

### `shop/homepage/banner.py`

阶段 5，共 4 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `submitbannerapply` | `/channels/ec/basics/homepage/banner/apply/submit` | [提交精选展示位申请](https://developers.weixin.qq.com/doc/store/shop/API/homepage/banner/api_submitbannerapply.md) |
| `getbanner` | `/channels/ec/basics/homepage/banner/get` | [查询精选展示位](https://developers.weixin.qq.com/doc/store/shop/API/homepage/banner/api_getbanner.md) |
| `removebanner` | `/channels/ec/basics/homepage/banner/remove` | [清空精选展示位并撤销流程中的申请](https://developers.weixin.qq.com/doc/store/shop/API/homepage/banner/api_removebanner.md) |
| `cancelbannerapply` | `/channels/ec/basics/homepage/banner/apply/cancel` | [撤销精选展示位申请](https://developers.weixin.qq.com/doc/store/shop/API/homepage/banner/api_cancelbannerapply.md) |

### `shop/homepage/shoptype.py`

阶段 5，共 2 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getclassificationtree` | `/channels/ec/store/classification/tree/get` | [获取在店铺主页展示的商品分类](https://developers.weixin.qq.com/doc/store/shop/API/homepage/shoptype/api_getclassificationtree.md) |
| `getclassificationproductlist` | `/channels/ec/store/classification/tree/product/get` | [获取分类关联的商品ID列表](https://developers.weixin.qq.com/doc/store/shop/API/homepage/shoptype/api_getclassificationproductlist.md) |

### `shop/channels_shop_product/shop.py`

阶段 3，共 25 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `addproduct` | `/channels/ec/product/add` | [添加商品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_addproduct.md) |
| `deleteproduct` | `/channels/ec/product/delete` | [删除商品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_deleteproduct.md) |
| `getproduct` | `/channels/ec/product/get` | [获取商品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproduct.md) |
| `getproductlist` | `/channels/ec/product/list/get` | [获取商品列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproductlist.md) |
| `updateproduct` | `/channels/ec/product/update` | [更新商品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_updateproduct.md) |
| `updateproductauditfree` | `/channels/ec/product/auditfree` | [免审更新商品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_updateproductauditfree.md) |
| `listingproduct` | `/channels/ec/product/listing` | [上架商品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_listingproduct.md) |
| `delistingproduct` | `/channels/ec/product/delisting` | [下架商品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_delistingproduct.md) |
| `cancelauditproduct` | `/channels/ec/product/audit/cancel` | [撤回商品审核](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_cancelauditproduct.md) |
| `getproducth5url` | `/channels/ec/product/h5url/get` | [获取商品H5短链](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproducth5url.md) |
| `getproducttaglink` | `/channels/ec/product/taglink/get` | [获取商品口令](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproducttaglink.md) |
| `getproductqrcode` | `/channels/ec/product/qrcode/get` | [获取商品二维码](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproductqrcode.md) |
| `getproductscheme` | `/channels/ec/product/scheme/get` | [获取商品Scheme码](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproductscheme.md) |
| `product_classify` | `/channels/ec/product/category/classify` | [类目推荐](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_product_classify.md) |
| `begintimingsale` | `/channels/ec/product/begintimingsale` | [商品立即开售](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_begintimingsale.md) |
| `canceltimingsale` | `/channels/ec/product/canceltimingsale` | [取消商品开售](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_canceltimingsale.md) |
| `externalproductmapping` | `/channels/ec/product/externalproductmapping` | [站内外商品属性映射](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_externalproductmapping.md) |
| `categoryprecheck` | `/channels/ec/product/categoryprecheck` | [发品前校验](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_categoryprecheck.md) |
| `getproductauditstrategy` | `/channels/ec/product/auditstrategy/get` | [获取商品上架策略](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproductauditstrategy.md) |
| `setproductauditstrategy` | `/channels/ec/product/auditstrategy/set` | [设置商品上架策略](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_setproductauditstrategy.md) |
| `getproductauditquota` | `/channels/ec/product/getauditquota` | [获取商品提审限额](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproductauditquota.md) |
| `externalproductmappingnew` | `/channels/ec/product/externalproductmappingnew` | [商品属性映射及推荐](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_externalproductmappingnew.md) |
| `productbrandrecommend` | `/channels/ec/product/productbrandrecommend` | [商品品牌推荐](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_productbrandrecommend.md) |
| `addproductthirdpartysource` | `/channels/ec/product/addproductthirdpartysource` | [新增第三方货源信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/mmecapi_addproductthirdpartysource.md) |
| `getproductrestrictedinfo` | `/channels/ec/product/getproductrestrictedinfo` | [获取商品受限场景信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/api_getproductrestrictedinfo.md) |

### `shop/channels_shop_product/stock.py`

阶段 3，共 4 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getstock` | `/channels/ec/product/stock/get` | [获取库存](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/stock/api_getstock.md) |
| `batchgetstock` | `/channels/ec/product/stock/batchget` | [批量获取库存信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/stock/api_batchgetstock.md) |
| `getstockflow` | `/channels/ec/product/stock/getflow` | [获取库存流水](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/stock/api_getstockflow.md) |
| `updatestock` | `/channels/ec/product/stock/update` | [快速更新库存](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/stock/api_updatestock.md) |

### `shop/channels_shop_product/gift.py`

阶段 3，共 6 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `addgiftproduct` | `/channels/ec/product/gift/add` | [添加非卖商品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/gift/api_addgiftproduct.md) |
| `updategiftproduct` | `/channels/ec/product/gift/update` | [更新非卖商品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/gift/api_updategiftproduct.md) |
| `setproductasgift` | `/channels/ec/product/gift/onsale/set` | [在售商品转赠品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/gift/api_setproductasgift.md) |
| `getgiftproduct` | `/channels/ec/product/gift/get` | [获取赠品](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/gift/api_getgiftproduct.md) |
| `getgiftproductlist` | `/channels/ec/product/gift/list/get` | [获取赠品列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/gift/api_getgiftproductlist.md) |
| `updategiftstock` | `/channels/ec/product/gift/stock/update` | [更新赠品库存](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/gift/api_updategiftstock.md) |

### `shop/channels_shop_product/giftactivity.py`

阶段 3，共 3 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `addgiftactivity` | `/channels/ec/product/activity/add` | [创建赠品活动](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/giftactivity/api_addgiftactivity.md) |
| `deletegiftactivity` | `/channels/ec/product/activity/del` | [删除赠品活动](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/giftactivity/api_deletegiftactivity.md) |
| `stopgiftactivity` | `/channels/ec/product/activity/stop` | [停止赠品活动](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/giftactivity/api_stopgiftactivity.md) |

### `shop/channels_shop_product/limiteddiscounttask.py`

阶段 3，共 5 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `addlimiteddiscounttask` | `/channels/ec/product/limiteddiscounttask/add` | [添加限时抢购任务](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/limiteddiscounttask/api_addlimiteddiscounttask.md) |
| `getlimiteddiscounttasklist` | `/channels/ec/product/limiteddiscounttask/list/get` | [获取限时抢购任务列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/limiteddiscounttask/api_getlimiteddiscounttasklist.md) |
| `stoplimiteddiscounttask` | `/channels/ec/product/limiteddiscounttask/stop` | [停止限时抢购任务](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/limiteddiscounttask/api_stoplimiteddiscounttask.md) |
| `deletelimiteddiscounttask` | `/channels/ec/product/limiteddiscounttask/delete` | [删除限时抢购任务](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/limiteddiscounttask/api_deletelimiteddiscounttask.md) |
| `updatelimiteddiscounttask` | `/channels/ec/product/limiteddiscounttask/update` | [更新限时抢购任务](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/limiteddiscounttask/api_updatelimiteddiscounttask.md) |

### `shop/favorite/shopfavorite.py`

阶段 5，共 1 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getfavoritescount` | `/channels/ec/favorites/count/get` | [获取店铺收藏的人数](https://developers.weixin.qq.com/doc/store/shop/API/favorite/shopfavorite/api_getfavoritescount.md) |

### `shop/channels_shop_category.py`

阶段 3，共 8 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getallcategory` | `/shop/ec/category/all` | [获取所有类目](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-category/api_getallcategory.md) |
| `getcategorydetail` | `/shop/ec/category/detail` | [获取类目信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-category/api_getcategorydetail.md) |
| `addcategory` | `/channels/ec/category/add` | [申请类目](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-category/api_addcategory.md) |
| `getbizcatflowlist` | `/shop/ec/category/getbizcatflowlist` | [获取店铺的类目审核单列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-category/api_getbizcatflowlist.md) |
| `getbizcatflowdetail` | `/shop/ec/category/getbizcatflowdetail` | [获取店铺的类目审核单详情](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-category/api_getbizcatflowdetail.md) |
| `getcategoryrelationlist` | `/shop/ec/category/get_category_relation_list` | [获取店铺的类目权限列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-category/api_getcategoryrelationlist.md) |
| `getcategoryrelationdetail` | `/shop/ec/category/get_category_relation_detail` | [获取店铺的类目权限详情](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-category/api_getcategoryrelationdetail.md) |
| `cancelauditcategory` | `/shop/ec/category/audit/cancel` | [撤销类目审核](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-category/api_cancelauditcategory.md) |

### `shop/category_rule.py`

阶段 3，共 3 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_category_rule` | `/shop/ec/category/getcategoryrule` | [获取保证金类目规则](https://developers.weixin.qq.com/doc/store/shop/API/category-rule/api_get_category_rule.md) |
| `get_delivery_method_category_rule` | `/shop/ec/category/getcategoryrule` | [获取发货方式类目规则](https://developers.weixin.qq.com/doc/store/shop/API/category-rule/api_get_delivery_method_category_rule.md) |
| `getcategoryproductrule` | `/shop/ec/category/getcategoryproductrule` | [获取类目下商品发布规则](https://developers.weixin.qq.com/doc/store/shop/API/category-rule/api_getcategoryproductrule.md) |

### `shop/channels_shop_order.py`

阶段 4，共 27 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getorderlist` | `/channels/ec/order/list/get` | [获取订单列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_getorderlist.md) |
| `getorder` | `/channels/ec/order/get` | [获取订单详情](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_getorder.md) |
| `searchorder` | `/channels/ec/order/search` | [订单搜索](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_searchorder.md) |
| `changeorderprice` | `/channels/ec/order/price/update` | [修改订单价格](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_changeorderprice.md) |
| `changemerchantnotes` | `/channels/ec/order/merchantnotes/update` | [修改订单备注](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_changemerchantnotes.md) |
| `changeorderaddress` | `/channels/ec/order/address/update` | [修改订单地址](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_changeorderaddress.md) |
| `changedeliveryinfo` | `/channels/ec/order/deliveryinfo/update` | [修改物流信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_changedeliveryinfo.md) |
| `acceptorderaddressmodifyapply` | `/channels/ec/order/addressmodify/accept` | [同意用户修改收货地址申请](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_acceptorderaddressmodifyapply.md) |
| `rejectorderaddressmodifyapply` | `/channels/ec/order/addressmodify/reject` | [拒绝用户修改收货地址申请](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_rejectorderaddressmodifyapply.md) |
| `submitfreshinspectinfo` | `/channels/ec/order/freshinspect/submit` | [上传生鲜质检信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_submitfreshinspectinfo.md) |
| `presentnote` | `/channels/ec/order/presentnote/add` | [礼物订单新增备注信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_presentnote.md) |
| `getpresentsuborder` | `/channels/ec/order/presentsuborder/get` | [获取礼物单的子单列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_getpresentsuborder.md) |
| `getpreshipmentchangeskuwaithandlelist` | `/channels/ec/order/preshipmentchangesku/get` | [获取所有待发货前更换sku待处理请求](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_getpreshipmentchangeskuwaithandlelist.md) |
| `approvepreshipmentchangesku` | `/channels/ec/order/preshipmentchangesku/approve` | [同意待发货前更换sku请求](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_approvepreshipmentchangesku.md) |
| `rejectpreshipmentchangesku` | `/channels/ec/order/preshipmentchangesku/reject` | [拒绝待发货前更换sku请求](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_rejectpreshipmentchangesku.md) |
| `decodesensitiveinfo` | `/channels/ec/order/sensitiveinfo/decode` | [解密订单中的详细收货信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_decodesensitiveinfo.md) |
| `applyrealnumber` | `/channels/ec/order/realnumber/apply` | [申请查看订单真实号码](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_applyrealnumber.md) |
| `getrealnumberviewaudit` | `/channels/ec/order/realnumberviewaudit/get` | [查看订单真实号审核状态](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_getrealnumberviewaudit.md) |
| `applyvirtualnumberagain` | `/channels/ec/order/virtualnumber/applyagain` | [订单再次申请虚拟号](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_applyvirtualnumberagain.md) |
| `delayvirtualnumber` | `/channels/ec/order/virtualnumber/delay` | [订单虚拟号延期](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_delayvirtualnumber.md) |
| `privatenumberaddphone` | `/channels/ec/merchant/privatenumber/addphone` | [添加待认证的手机号](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_privatenumberaddphone.md) |
| `privatenumbersendverifycode` | `/channels/ec/merchant/privatenumber/sendverifycode` | [获取短信验证码](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_privatenumbersendverifycode.md) |
| `privatenumbergetshopphone` | `/channels/ec/merchant/privatenumber/getphone` | [获取小店手机号认证状态](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_privatenumbergetshopphone.md) |
| `submitdeliverynegotiation` | `/channels/ec/order/deliverynegotiation/submit` | [提交发货协商申请](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_submitdeliverynegotiation.md) |
| `querydeliverynegotiation` | `/channels/ec/order/deliverynegotiation/result/get` | [获取发货协商结果](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_querydeliverynegotiation.md) |
| `pullshopuserbookinglist` | `/channels/ec/order/userbooking/list` | [获取用户预约发货列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_pullshopuserbookinglist.md) |
| `setblindboxitem` | `/channels/ec/order/blindboxitem/set` | [设置潮玩订单盲盒款式](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-order/api_setblindboxitem.md) |

### `shop/funds/funds.py`

阶段 5，共 9 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getbalance` | `/channels/ec/funds/getbalance` | [获取账户余额](https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_getbalance.md) |
| `getbankacct` | `/channels/ec/funds/getbankacct` | [获取结算账户](https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_getbankacct.md) |
| `getfundsflowdetail` | `/channels/ec/funds/getfundsflowdetail` | [获取资金流水详情](https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_getfundsflowdetail.md) |
| `getfundsflowlist` | `/channels/ec/funds/getfundsflowlist` | [获取资金流水列表](https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_getfundsflowlist.md) |
| `getwithdrawdetail` | `/channels/ec/funds/getwithdrawdetail` | [获取提现记录](https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_getwithdrawdetail.md) |
| `getwithdrawlist` | `/channels/ec/funds/getwithdrawlist` | [获取提现记录列表](https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_getwithdrawlist.md) |
| `setbankacct` | `/channels/ec/funds/setbankacct` | [修改结算账户](https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_setbankacct.md) |
| `submitwithdraw` | `/channels/ec/funds/submitwithdraw` | [商户提现](https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_submitwithdraw.md) |
| `listorderflow` | `/channels/ec/funds/listorderflow` | [查询订单流水列表](https://developers.weixin.qq.com/doc/store/shop/API/funds/funds/api_listorderflow.md) |

### `shop/funds/bank.py`

阶段 5，共 5 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `ecgetbankbynum` | `/shop/funds/getbankbynum` | [根据卡号查银行信息](https://developers.weixin.qq.com/doc/store/shop/API/funds/bank/api_ecgetbankbynum.md) |
| `ecgetbanklist` | `/shop/funds/getbanklist` | [搜索银行列表](https://developers.weixin.qq.com/doc/store/shop/API/funds/bank/api_ecgetbanklist.md) |
| `ecgetcity` | `/shop/funds/getcity` | [查询城市列表](https://developers.weixin.qq.com/doc/store/shop/API/funds/bank/api_ecgetcity.md) |
| `ecgetprovince` | `/shop/funds/getprovince` | [查询大陆银行省份列表](https://developers.weixin.qq.com/doc/store/shop/API/funds/bank/api_ecgetprovince.md) |
| `ecgetsubbranch` | `/shop/funds/getsubbranch` | [查询支行列表](https://developers.weixin.qq.com/doc/store/shop/API/funds/bank/api_ecgetsubbranch.md) |

### `shop/funds/qrcode.py`

阶段 5，共 2 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `ecgetqrcode` | `/shop/funds/qrcode/get` | [获取二维码](https://developers.weixin.qq.com/doc/store/shop/API/funds/qrcode/api_ecgetqrcode.md) |
| `eccheckqrcode` | `/shop/funds/qrcode/check` | [查询扫码状态](https://developers.weixin.qq.com/doc/store/shop/API/funds/qrcode/api_eccheckqrcode.md) |

### `shop/coupon.py`

阶段 5，共 7 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `createcoupon` | `/channels/ec/coupon/create` | [创建优惠券](https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_createcoupon.md) |
| `getcoupon` | `/channels/ec/coupon/get` | [获取优惠券详情](https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_getcoupon.md) |
| `getcouponlist` | `/channels/ec/coupon/get_list` | [获取优惠券ID列表](https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_getcouponlist.md) |
| `getusercoupon` | `/channels/ec/coupon/get_user_coupon` | [获取用户优惠券详情](https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_getusercoupon.md) |
| `getusercouponlist` | `/channels/ec/coupon/get_user_coupon_list` | [获取用户优惠券ID列表](https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_getusercouponlist.md) |
| `updatecoupon` | `/channels/ec/coupon/update` | [更新优惠券内容](https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_updatecoupon.md) |
| `updatecouponstatus` | `/channels/ec/coupon/update_status` | [更新优惠券状态](https://developers.weixin.qq.com/doc/store/shop/API/coupon/api_updatecouponstatus.md) |

### `shop/channels_shop_aftersale/aftersale.py`

阶段 4，共 18 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getaftersaleorder` | `/channels/ec/aftersale/getaftersaleorder` | [获取售后单](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_getaftersaleorder.md) |
| `acceptapply` | `/channels/ec/aftersale/acceptapply` | [同意售后](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_acceptapply.md) |
| `acceptexchangereship` | `/channels/ec/aftersale/acceptexchangereship` | [换货发货](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_acceptexchangereship.md) |
| `applyvirtualtelnum` | `/channels/ec/aftersale/applyvirtualtelnum` | [售后单兑换虚拟号](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_applyvirtualtelnum.md) |
| `genaftersaleorder` | `/channels/ec/aftersale/genaftersaleorder` | [代用户发起售后](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_genaftersaleorder.md) |
| `getaftersalelist` | `/channels/ec/aftersale/getaftersalelist` | [获取售后单列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_getaftersalelist.md) |
| `merchantupdateaftersale` | `/channels/ec/aftersale/merchantupdateaftersale` | [商家协商](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_merchantupdateaftersale.md) |
| `getaftersalereason` | `/channels/ec/aftersale/reason/get` | [获取全量售后原因](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_getaftersalereason.md) |
| `rejectapply` | `/channels/ec/aftersale/rejectapply` | [拒绝售后](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_rejectapply.md) |
| `rejectexchangereship` | `/channels/ec/aftersale/rejectexchangereship` | [换货拒绝发货](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_rejectexchangereship.md) |
| `getaftersalerejectreason` | `/channels/ec/aftersale/rejectreason/get` | [获取拒绝售后原因](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_getaftersalerejectreason.md) |
| `uploadrefundcertificate` | `/channels/ec/aftersale/uploadrefundcertificate` | [上传退款凭证](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_uploadrefundcertificate.md) |
| `refundpricediff` | `/channels/ec/aftersale/refundpricediff` | [代用户发起退差价](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_refundpricediff.md) |
| `handlefastexchangereceipt` | `/channels/ec/aftersale/handlefastexchangereceipt` | [商家处理极速换货用户退货](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_handlefastexchangereceipt.md) |
| `mmecapi_getexchangeableskulist` | `/channels/ec/aftersale/getexchangeableskulist` | [查询可换货列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_mmecapi_getexchangeableskulist.md) |
| `merchantreship` | `/channels/ec/aftersale/merchantreship` | [商家补寄发货](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_merchantreship.md) |
| `merchantupdatereshipexpress` | `/channels/ec/aftersale/merchantupdatereshipexpress` | [商家更新补寄物流信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_merchantupdatereshipexpress.md) |
| `mmecapi_getaftersalereasonbyorder` | `/channels/ec/aftersale/reason/getbyorder` | [按订单获取可选售后原因](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/aftersale/api_mmecapi_getaftersalereasonbyorder.md) |

### `shop/channels_shop_aftersale/complaint.py`

阶段 4，共 4 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `addcomplaintmaterial` | `/channels/ec/aftersale/addcomplaintmaterial` | [商家补充纠纷单留言](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/complaint/api_addcomplaintmaterial.md) |
| `addcomplaintproof` | `/channels/ec/aftersale/addcomplaintproof` | [商家举证](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/complaint/api_addcomplaintproof.md) |
| `getcomplaintorder` | `/channels/ec/aftersale/getcomplaintorder` | [获取纠纷单](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/complaint/api_getcomplaintorder.md) |
| `mmecapi_syncworkorder` | `/channels/ec/aftersale/syncworkorder` | [同步工单](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/complaint/api_mmecapi_syncworkorder.md) |

### `shop/channels_shop_aftersale/guarantee.py`

阶段 4，共 6 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getguaranteeorder` | `/channels/ec/aftersale/getguaranteeorder` | [获取保障单详情](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/guarantee/api_getguaranteeorder.md) |
| `merchantacceptguarantee` | `/channels/ec/aftersale/merchantacceptguarantee` | [商家同意保障单申请](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/guarantee/api_merchantacceptguarantee.md) |
| `merchantmodifyguarantee` | `/channels/ec/aftersale/merchantmodifyguarantee` | [商家协商保障单](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/guarantee/api_merchantmodifyguarantee.md) |
| `merchantproofguarantee` | `/channels/ec/aftersale/merchantproofguarantee` | [商家举证保障单](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/guarantee/api_merchantproofguarantee.md) |
| `merchantrefuseguarantee` | `/channels/ec/aftersale/merchantrefuseguarantee` | [商家拒绝保障单申请](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/guarantee/api_merchantrefuseguarantee.md) |
| `searchguaranteeorder` | `/channels/ec/aftersale/searchguaranteeorder` | [商家获取保障单列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-aftersale/guarantee/api_searchguaranteeorder.md) |

### `shop/kf.py`

阶段 4，共 2 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `cosupload` | `/channels/ec/commkf/cosupload` | [上传多媒体资源](https://developers.weixin.qq.com/doc/store/shop/API/kf/api_cosupload.md) |
| `sendmsg` | `/channels/ec/commkf/sendmsg` | [发送消息](https://developers.weixin.qq.com/doc/store/shop/API/kf/api_sendmsg.md) |

### `shop/qic.py`

阶段 4，共 5 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getinspectconfig` | `/channels/ec/qic/inspect/config/get` | [查询质检仓配置](https://developers.weixin.qq.com/doc/store/shop/API/qic/api_getinspectconfig.md) |
| `getinspectsubmitconfig` | `/channels/ec/qic/inspect/submitconfig/get` | [查询送检配置模板信息](https://developers.weixin.qq.com/doc/store/shop/API/qic/api_getinspectsubmitconfig.md) |
| `printinspectcode` | `/channels/ec/qic/inspect/code/print` | [打印质检码](https://developers.weixin.qq.com/doc/store/shop/API/qic/api_printinspectcode.md) |
| `submitinspectinfo` | `/channels/ec/qic/inspect/submit` | [绑定送检信息](https://developers.weixin.qq.com/doc/store/shop/API/qic/api_submitinspectinfo.md) |
| `registerlogistics` | `/channels/ec/qic/inspect/register_logistics` | [自寄快递送检](https://developers.weixin.qq.com/doc/store/shop/API/qic/api_registerlogistics.md) |

### `shop/channels_shop_delivery/address.py`

阶段 4，共 5 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `addaddress` | `/channels/ec/merchant/address/add` | [添加地址](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/address/api_addaddress.md) |
| `getaddresslist` | `/channels/ec/merchant/address/list` | [获取地址列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/address/api_getaddresslist.md) |
| `getaddress` | `/channels/ec/merchant/address/get` | [获取地址详情](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/address/api_getaddress.md) |
| `updateaddress` | `/channels/ec/merchant/address/update` | [更新地址](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/address/api_updateaddress.md) |
| `deleteaddress` | `/channels/ec/merchant/address/delete` | [删除地址](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/address/api_deleteaddress.md) |

### `shop/channels_shop_delivery/merchant.py`

阶段 4，共 4 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `addfreighttemplate` | `/channels/ec/merchant/addfreighttemplate` | [增加运费模版](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/merchant/api_addfreighttemplate.md) |
| `getfreighttemplatedetail` | `/channels/ec/merchant/getfreighttemplatedetail` | [查询运费模版](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/merchant/api_getfreighttemplatedetail.md) |
| `getfreighttemplatelist` | `/channels/ec/merchant/getfreighttemplatelist` | [获取运费模板列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/merchant/api_getfreighttemplatelist.md) |
| `updatefreighttemplate` | `/channels/ec/merchant/updatefreighttemplate` | [更新运费模版](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/merchant/api_updatefreighttemplate.md) |

### `shop/channels_shop_delivery/ewaybill.py`

阶段 4，共 18 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `ewaybill_get_template_config` | `/channels/ec/logistics/ewaybill/biz/template/config` | [获取面单标准模板](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_get_template_config.md) |
| `ewaybill_createtemplate` | `/channels/ec/logistics/ewaybill/biz/template/create` | [新增面单模板](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_createtemplate.md) |
| `ewaybill_deltemplate` | `/channels/ec/logistics/ewaybill/biz/template/delete` | [删除面单模版](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_deltemplate.md) |
| `ewaybill_updatetemplate` | `/channels/ec/logistics/ewaybill/biz/template/update` | [更新面单模版](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_updatetemplate.md) |
| `ewaybill_gettemplate` | `/channels/ec/logistics/ewaybill/biz/template/get` | [获取面单模板信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_gettemplate.md) |
| `ewaybill_gettemplatebyid` | `/channels/ec/logistics/ewaybill/biz/template/getbyid` | [根据模板ID获取面单模板信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_gettemplatebyid.md) |
| `ewaybill_getacct` | `/channels/ec/logistics/ewaybill/biz/account/get` | [查询开通的电子面单网点/账号信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_getacct.md) |
| `ewaybill_getdeliverylist` | `/channels/ec/logistics/ewaybill/biz/delivery/get` | [查询开通的快递公司列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_getdeliverylist.md) |
| `ewaybill_precreateorder` | `/channels/ec/logistics/ewaybill/biz/order/precreate` | [电子面单预取号](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_precreateorder.md) |
| `ewaybill_createorder` | `/channels/ec/logistics/ewaybill/biz/order/create` | [电子面单取号](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_createorder.md) |
| `ewaybill_addsuborder` | `/channels/ec/logistics/ewaybill/biz/order/addsuborder` | [电子面单子件追加](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_addsuborder.md) |
| `ewaybill_cancelorder` | `/channels/ec/logistics/ewaybill/biz/order/cancel` | [电子面单取消下单](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_cancelorder.md) |
| `ewaybill_getorder` | `/channels/ec/logistics/ewaybill/biz/order/get` | [查询面单详情](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_getorder.md) |
| `get_print_content_supplier` | `/channels/ec/logistics/ewaybill/biz/print/get` | [获取打印报文](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_get_print_content_supplier.md) |
| `ewaybill_printorder` | `/channels/ec/logistics/ewaybill/biz/order/print` | [打印成功通知](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_printorder.md) |
| `ewaybill_batchprintorder` | `/channels/ec/logistics/ewaybill/biz/order/batchprint` | [批量打印通知](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_batchprintorder.md) |
| `getserviceresult` | `/channels/ec/logistics/ewaybill/service/get` | [查询电子面单使用的物流服务](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_getserviceresult.md) |
| `ewaybill_update_collection_info` | `/channels/ec/logistics/ewaybill/collection/update` | [修改当面激活服务核验码](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/ewaybill/api_ewaybill_update_collection_info.md) |

### `shop/channels_shop_delivery/delivery.py`

阶段 4，共 3 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `senddelivery` | `/channels/ec/order/delivery/send` | [订单发货](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/delivery/api_senddelivery.md) |
| `delivery_compensation` | `/channels/ec/order/delivery/compensation` | [订单补发货](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/delivery/api_delivery_compensation.md) |
| `getdeliverycompanylistnew` | `/channels/ec/order/deliverycompanylist/new/get` | [获取快递公司列表](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-delivery/delivery/api_getdeliverycompanylistnew.md) |

### `shop/warehouse.py`

阶段 4，共 11 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `createwarehouse` | `/channels/ec/warehouse/create` | [创建区域仓库](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_createwarehouse.md) |
| `getwarehouselist` | `/channels/ec/warehouse/list/get` | [查询区域仓库列表](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_getwarehouselist.md) |
| `getwarehouse` | `/channels/ec/warehouse/get` | [获取区域仓库](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_getwarehouse.md) |
| `updatewarehousedetail` | `/channels/ec/warehouse/detail/update` | [修改区域仓库详情](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_updatewarehousedetail.md) |
| `addcoverlocations` | `/channels/ec/warehouse/coverlocations/add` | [批量增加覆盖区域](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_addcoverlocations.md) |
| `delcoverlocations` | `/channels/ec/warehouse/coverlocations/del` | [批量删除覆盖区域](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_delcoverlocations.md) |
| `getaddressprioritysort` | `/channels/ec/warehouse/address/prioritysort/get` | [获取指定地址下区域仓库的优先级](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_getaddressprioritysort.md) |
| `setaddressprioritysort` | `/channels/ec/warehouse/address/prioritysort/set` | [设置指定地址下区域仓库的优先级](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_setaddressprioritysort.md) |
| `updatewarehousestock` | `/channels/ec/warehouse/stock/update` | [更新区域仓库存数量](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_updatewarehousestock.md) |
| `getwarehousestock` | `/channels/ec/warehouse/stock/get` | [获取区域仓库存数量](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_getwarehousestock.md) |
| `getaddresscode` | `/channels/ec/basics/addresscode/get` | [获取地址行政编码](https://developers.weixin.qq.com/doc/store/shop/API/warehouse/api_getaddresscode.md) |

### `shop/league/promoter.py`

阶段 5，共 4 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getpromoter` | `/channels/ec/league/promoter/get` | [获取带货者详情信息](https://developers.weixin.qq.com/doc/store/shop/API/league/promoter/api_getpromoter.md) |
| `getpromoterlist` | `/channels/ec/league/promoter/list/get` | [获取带货者列表](https://developers.weixin.qq.com/doc/store/shop/API/league/promoter/api_getpromoterlist.md) |
| `gettalentproductdata` | `/channels/ec/league/talent/getproductdatalist` | [获取带货者商品数据列表](https://developers.weixin.qq.com/doc/store/shop/API/league/promoter/api_gettalentproductdata.md) |
| `updatetalent` | `/channels/ec/league/talent/update` | [编辑带货者](https://developers.weixin.qq.com/doc/store/shop/API/league/promoter/api_updatetalent.md) |

### `shop/league/item.py`

阶段 5，共 7 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `batchadditem` | `/channels/ec/league/item/batchadd` | [批量新增联盟商品](https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_batchadditem.md) |
| `getitem` | `/channels/ec/league/item/get` | [获取联盟推广计划详情](https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_getitem.md) |
| `batchaddheadsupplieritem` | `/channels/ec/league/item/headsupplier/batchadd` | [批量新增联盟机构推广](https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_batchaddheadsupplieritem.md) |
| `getitemlist` | `/channels/ec/league/item/list/get` | [获取联盟商品列表](https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_getitemlist.md) |
| `upditem` | `/channels/ec/league/item/upd` | [更新联盟推广计划信息](https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_upditem.md) |
| `listspupromotionplans` | `/channels/ec/league/promotion/plan/list` | [获取商品推广计划列表](https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_listspupromotionplans.md) |
| `listspupromotiontalents` | `/channels/ec/league/promotion/talent/list` | [获取商品推广带货者列表](https://developers.weixin.qq.com/doc/store/shop/API/league/item/api_listspupromotiontalents.md) |

### `shop/brand.py`

阶段 3，共 8 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `addbrandlogic` | `/shop/ec/brand/add` | [新增品牌资质](https://developers.weixin.qq.com/doc/store/shop/API/brand/api_addbrandlogic.md) |
| `getallbrandslogic` | `/shop/ec/brand/all` | [获取品牌库列表](https://developers.weixin.qq.com/doc/store/shop/API/brand/api_getallbrandslogic.md) |
| `cancelauditbrandlogic` | `/shop/ec/brand/audit/cancel` | [撤回品牌资质审核](https://developers.weixin.qq.com/doc/store/shop/API/brand/api_cancelauditbrandlogic.md) |
| `deletebrandlogic` | `/channels/ec/brand/delete` | [删除品牌资质](https://developers.weixin.qq.com/doc/store/shop/API/brand/api_deletebrandlogic.md) |
| `getbrandlogic` | `/channels/ec/brand/get` | [获取品牌资质申请详情](https://developers.weixin.qq.com/doc/store/shop/API/brand/api_getbrandlogic.md) |
| `getbrandlistlogic` | `/channels/ec/brand/list/get` | [获取品牌资质申请列表](https://developers.weixin.qq.com/doc/store/shop/API/brand/api_getbrandlistlogic.md) |
| `updatebrandlogic` | `/channels/ec/brand/update` | [更新品牌资质](https://developers.weixin.qq.com/doc/store/shop/API/brand/api_updatebrandlogic.md) |
| `getvalidbrandlistlogic` | `/channels/ec/brand/valid/list/get` | [获取生效中的品牌资质列表](https://developers.weixin.qq.com/doc/store/shop/API/brand/api_getvalidbrandlistlogic.md) |

### `shop/supplier/relation.py`

阶段 5，共 2 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_supplier_list` | `/channels/ec/supplier/relation/get_supplier_list` | [获取供货商列表](https://developers.weixin.qq.com/doc/store/shop/API/supplier/relation/api_get_supplier_list.md) |
| `invite_supplier` | `/channels/ec/supplier/relation/invite_supplier` | [申请关联供货商](https://developers.weixin.qq.com/doc/store/shop/API/supplier/relation/api_invite_supplier.md) |

### `shop/supplier/auto.py`

阶段 5，共 6 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_distribution` | `/channels/ec/supplier/relation/get_distribute` | [获取分配方式](https://developers.weixin.qq.com/doc/store/shop/API/supplier/auto/api_get_distribution.md) |
| `set_manually_distribution` | `/channels/ec/supplier/relation/set_manually_distribute` | [设置全店订单手动分配](https://developers.weixin.qq.com/doc/store/shop/API/supplier/auto/api_set_manually_distribution.md) |
| `set_all_distribution` | `/channels/ec/supplier/relation/set_all_distribution` | [设置全店订单自动分配](https://developers.weixin.qq.com/doc/store/shop/API/supplier/auto/api_set_all_distribution.md) |
| `set_product_distribution` | `/channels/ec/supplier/relation/set_product_distribute` | [设置按商品自动分配](https://developers.weixin.qq.com/doc/store/shop/API/supplier/auto/api_set_product_distribution.md) |
| `get_product_default_distribution` | `/channels/ec/supplier/relation/get_product_default_distribute` | [获取商品对应的自动分配供货商](https://developers.weixin.qq.com/doc/store/shop/API/supplier/auto/api_get_product_default_distribution.md) |
| `get_product_list` | `/channels/ec/supplier/relation/get_product_list` | [获取按商品自动分配的商品列表](https://developers.weixin.qq.com/doc/store/shop/API/supplier/auto/api_get_product_list.md) |

### `shop/supplier/order.py`

阶段 5，共 5 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `dropship_assign` | `/channels/ec/order/dropship/assign` | [分配订单代发](https://developers.weixin.qq.com/doc/store/shop/API/supplier/order/api_dropship_assign.md) |
| `dropship_cancel` | `/channels/ec/order/dropship/cancel` | [取消分配代发单](https://developers.weixin.qq.com/doc/store/shop/API/supplier/order/api_dropship_cancel.md) |
| `dropship_get` | `/channels/ec/order/dropship/get` | [查询代发单详情](https://developers.weixin.qq.com/doc/store/shop/API/supplier/order/api_dropship_get.md) |
| `dropship_list` | `/channels/ec/order/dropship/list` | [拉取代发单列表](https://developers.weixin.qq.com/doc/store/shop/API/supplier/order/api_dropship_list.md) |
| `dropship_search` | `/channels/ec/order/dropship/search` | [搜索代发单](https://developers.weixin.qq.com/doc/store/shop/API/supplier/order/api_dropship_search.md) |

### `shop/supply.py`

阶段 5，共 3 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `supplyorder_list` | `/channels/ec/order/supplyorder/list` | [获取供货单列表](https://developers.weixin.qq.com/doc/store/shop/API/supply/api_supplyorder_list.md) |
| `supplyorder_get` | `/channels/ec/order/supplyorder/get` | [查询供货单详情](https://developers.weixin.qq.com/doc/store/shop/API/supply/api_supplyorder_get.md) |
| `supplyorder_search` | `/channels/ec/order/supplyorder/search` | [搜索供货单](https://developers.weixin.qq.com/doc/store/shop/API/supply/api_supplyorder_search.md) |

### `shop/wecom.py`

阶段 5，共 1 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `shop_get_wecom_openid` | `/channels/ec/wecom/get_wecom_id` | [获取关联账号企微id](https://developers.weixin.qq.com/doc/store/shop/API/wecom/api_shop_get_wecom_openid.md) |

### `shop/miniandstore/basic.py`

阶段 5，共 2 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getdownloadurl` | `/channels/ec/open/get_download_url` | [获取文件下载链接](https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/basic/api_getdownloadurl.md) |
| `uploadec` | `/channels/ec/open/upload` | [上传资料](https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/basic/api_uploadec.md) |

### `shop/miniandstore/cooperation_gift.py`

阶段 5，共 8 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `list_present_activity` | `/channels/ec/b2c/activity/list/promoter/get` | [查询小店礼物活动列表](https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_list_present_activity.md) |
| `get_activity` | `/channels/ec/b2c/activity/info/promoter/get` | [查询礼物活动详情](https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_get_activity.md) |
| `set_present_receiver` | `/channels/ec/order/presentorder/receiver/set` | [指定礼物收礼者](https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_set_present_receiver.md) |
| `create_present_order` | `/channels/ec/order/presentorder/create` | [创建并发送礼物](https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_create_present_order.md) |
| `get_present_list` | `/channels/ec/order/presentlist/get` | [查询礼物订单列表](https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_get_present_list.md) |
| `get_receiver_order_list` | `/channels/ec/order/receiverorderlist/get` | [查询收礼者订单列表](https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_get_receiver_order_list.md) |
| `get_present` | `/channels/ec/order/present/get` | [查询礼物订单详情](https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_get_present.md) |
| `set_present_wishmessage` | `/channels/ec/order/presentorder/wishmessage/set` | [指定礼物单祝福语](https://developers.weixin.qq.com/doc/store/shop/API/miniandstore/cooperation_gift/api_set_present_wishmessage.md) |

### `shop/compass.py`

阶段 5，共 10 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getshopfinderauthorizationlist` | `/channels/ec/compass/shop/finder/authorization/list/get` | [获取授权视频号列表](https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopfinderauthorizationlist.md) |
| `getshopfinderlist` | `/channels/ec/compass/shop/finder/list/get` | [获取带货达人列表](https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopfinderlist.md) |
| `getshopfinderoverall` | `/channels/ec/compass/shop/finder/overall/get` | [获取带货数据概览](https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopfinderoverall.md) |
| `getshopfinderproductlist` | `/channels/ec/compass/shop/finder/product/list/get` | [获取带货达人商品列表](https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopfinderproductlist.md) |
| `getshopfinderproductoverall` | `/channels/ec/compass/shop/finder/product/overall/get` | [获取带货达人详情](https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopfinderproductoverall.md) |
| `getshoplivelist` | `/channels/ec/compass/shop/live/list/get` | [获取店铺开播列表](https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshoplivelist.md) |
| `getshopoverall` | `/channels/ec/compass/shop/overall/get` | [获取电商数据概览](https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopoverall.md) |
| `getshopproductdata` | `/channels/ec/compass/shop/product/data/get` | [获取商品详细信息](https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopproductdata.md) |
| `getshopproductlist` | `/channels/ec/compass/shop/product/list/get` | [获取商品列表](https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopproductlist.md) |
| `getshopsaleprofiledata` | `/channels/ec/compass/shop/sale/profile/data/get` | [获取店铺人群数据](https://developers.weixin.qq.com/doc/store/shop/API/compass/api_getshopsaleprofiledata.md) |

### `shop/vip.py`

阶段 5，共 4 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getvipuserscore` | `/channels/ec/vip/user/score/get` | [获取用户积分](https://developers.weixin.qq.com/doc/store/shop/API/vip/api_getvipuserscore.md) |
| `getuserinfo` | `/channels/ec/vip/user/info/get` | [获取用户信息](https://developers.weixin.qq.com/doc/store/shop/API/vip/api_getuserinfo.md) |
| `getuserlist` | `/channels/ec/vip/user/list/get` | [获取用户列表](https://developers.weixin.qq.com/doc/store/shop/API/vip/api_getuserlist.md) |
| `getuserscoreflowrecord` | `/channels/ec/vip/user/score/flowrecord/get` | [获取用户积分流水](https://developers.weixin.qq.com/doc/store/shop/API/vip/api_getuserscoreflowrecord.md) |

### `shop/wxamember/shop.py`

阶段 5，共 1 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `v3_getwxainfo` | `/channels/ec/vip/v3/wxa/info/get` | [小店获取关联小程序信息](https://developers.weixin.qq.com/doc/store/shop/API/wxamember/shop/api_v3_getwxainfo.md) |

### `shop/wxamember/wxa.py`

阶段 5，共 6 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `v3_wxa_adduserinfo` | `/wxa/vip/user/info/add` | [新增小程序会员信息](https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_adduserinfo.md) |
| `v3_wxa_updateuserinfo` | `/wxa/vip/user/info/update` | [更新小程序会员信息](https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_updateuserinfo.md) |
| `v3_wxa_getuserinfo` | `/wxa/vip/user/info/get` | [获取小程序会员信息](https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_getuserinfo.md) |
| `v3_wxa_getuserlist` | `/wxa/vip/user/list/get` | [获取小程序会员列表](https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_getuserlist.md) |
| `v3_wxa_deluserinfo` | `/wxa/vip/user/info/delete` | [删除小程序会员信息](https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_deluserinfo.md) |
| `v3_wxa_getshoplist` | `/wxa/vip/shop/list/get` | [获取小程序已关联小店列表](https://developers.weixin.qq.com/doc/store/shop/API/wxamember/wxa/api_v3_wxa_getshoplist.md) |

### `shop/subsidy/invoicing.py`

阶段 5，共 3 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `query_invoicing_info` | `/channels/ec/subsidy/query_invoicing_info` | [获取国补订单开票信息](https://developers.weixin.qq.com/doc/store/shop/API/subsidy/invoicing/api_query_invoicing_info.md) |
| `upload_invoice_info` | `/channels/ec/subsidy/upload_invoice_info` | [上传国补订单发票信息](https://developers.weixin.qq.com/doc/store/shop/API/subsidy/invoicing/api_upload_invoice_info.md) |
| `upload_invoice_file` | `/channels/ec/subsidy/upload_invoice_file` | [上传国补订单发票文件](https://developers.weixin.qq.com/doc/store/shop/API/subsidy/invoicing/api_upload_invoice_file.md) |

### `shop/platformkf.py`

阶段 4，共 4 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getticketclassconfig` | `/channels/ec/platformkf/getticketclassconfig` | [查询工单分类配置](https://developers.weixin.qq.com/doc/store/shop/API/platformkf/api_getticketclassconfig.md) |
| `getmchticketlist` | `/channels/ec/platformkf/getmchticketlist` | [获取商家工单列表](https://developers.weixin.qq.com/doc/store/shop/API/platformkf/api_getmchticketlist.md) |
| `getmchticketdetail` | `/channels/ec/platformkf/getmchticketdetail` | [查询工单详情](https://developers.weixin.qq.com/doc/store/shop/API/platformkf/api_getmchticketdetail.md) |
| `operatemchticket` | `/channels/ec/platformkf/operatemchticket` | [商户处理商家工单](https://developers.weixin.qq.com/doc/store/shop/API/platformkf/api_operatemchticket.md) |

## talent

[微信官方接口目录](https://developers.weixin.qq.com/doc/store/talent/openapi/index.md)

### `talent/basics.py`

阶段 1，共 8 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getaccesstoken` | `/cgi-bin/token` | [获取接口调用凭据](https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_getaccesstoken.md) |
| `getapiquota` | `/cgi-bin/openapi/quota/get` | [查询API调用额度](https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_getapiquota.md) |
| `clearquota` | `/cgi-bin/clear_quota` | [重置API调用次数](https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_clearquota.md) |
| `clearquotabyappsecret` | `/cgi-bin/clear_quota/v2` | [使用AppSecret重置API调用次数](https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_clearquotabyappsecret.md) |
| `clearapiquota` | `/cgi-bin/openapi/quota/clear` | [重置指定API调用次数](https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_clearapiquota.md) |
| `getapidomainip` | `/cgi-bin/get_api_domain_ip` | [获取微信API服务器IP](https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_getapidomainip.md) |
| `getcallbackip` | `/cgi-bin/getcallbackip` | [获取微信推送服务器IP](https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_getcallbackip.md) |
| `callbackcheck` | `/cgi-bin/callback/check` | [网络通信检测](https://developers.weixin.qq.com/doc/store/talent/openapi/basics/api_callbackcheck.md) |

### `talent/order.py`

阶段 2，共 2 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_order_list` | `/channels/ec/talent/get_order_list` | [获取佣金单列表](https://developers.weixin.qq.com/doc/store/talent/openapi/order/api_get_order_list.md) |
| `get_order_detail` | `/channels/ec/talent/get_order_detail` | [获取佣金单详情](https://developers.weixin.qq.com/doc/store/talent/openapi/order/api_get_order_detail.md) |

### `talent/window.py`

阶段 2，共 2 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_product_list` | `/channels/ec/talent/window/product/list/get` | [获取达人橱窗商品列表](https://developers.weixin.qq.com/doc/store/talent/openapi/window/api_get_product_list.md) |
| `get_product_detail` | `/channels/ec/talent/window/product/get` | [获取达人橱窗商品详情](https://developers.weixin.qq.com/doc/store/talent/openapi/window/api_get_product_detail.md) |

## leagueheadsupplier

[微信官方接口目录](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/index.md)

### `leagueheadsupplier/basic.py`

阶段 1，共 9 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getaccesstoken` | `/cgi-bin/token` | [获取接口调用凭据](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_getaccesstoken.md) |
| `getstableaccesstoken` | `/cgi-bin/stable_token` | [获取稳定版接口调用凭据](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_getstableaccesstoken.md) |
| `getapiquota` | `/cgi-bin/openapi/quota/get` | [查询API调用额度](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_getapiquota.md) |
| `clearquota` | `/cgi-bin/clear_quota` | [重置API调用次数](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_clearquota.md) |
| `clearquotabyappsecret` | `/cgi-bin/clear_quota/v2` | [使用AppSecret重置API调用次数](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_clearquotabyappsecret.md) |
| `clearapiquota` | `/cgi-bin/openapi/quota/clear` | [重置指定API调用次数](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_clearapiquota.md) |
| `getapidomainip` | `/cgi-bin/get_api_domain_ip` | [获取微信API服务器IP](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_getapidomainip.md) |
| `getcallbackip` | `/cgi-bin/getcallbackip` | [获取微信推送服务器IP](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_getcallbackip.md) |
| `callbackcheck` | `/cgi-bin/callback/check` | [网络通信检测](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/basic/api_callbackcheck.md) |

### `leagueheadsupplier/shop.py`

阶段 6，共 5 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getproductdetail` | `/channels/ec/league/headsupplier/productdetail/get` | [获取商品基础详情](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/shop/api_getproductdetail.md) |
| `getsubscribeproduct` | `/channels/ec/league/headsupplier/subscription/getsubscribe` | [获取订阅的商品列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/shop/api_getsubscribeproduct.md) |
| `subscribeproduct` | `/channels/ec/league/headsupplier/subscription/subscribe` | [商品订阅](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/shop/api_subscribeproduct.md) |
| `unsubscribeproduct` | `/channels/ec/league/headsupplier/subscription/unsubscribe` | [取消商品订阅](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/shop/api_unsubscribeproduct.md) |
| `league_get_product_activity_info` | `/channels/ec/league/headsupplier/product/getactivity` | [获取商品活动补贴信息](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/shop/api_league_get_product_activity_info.md) |

### `leagueheadsupplier/category.py`

阶段 6，共 1 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getallcategoryfromleague` | `/channels/ec/category/league/all` | [获取所有类目](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/category/api_getallcategoryfromleague.md) |

### `leagueheadsupplier/order.py`

阶段 6，共 2 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getorder` | `/channels/ec/league/headsupplier/order/get` | [获取佣金单详情](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/order/api_getorder.md) |
| `getorderlist` | `/channels/ec/league/headsupplier/order/list/get` | [获取佣金单列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/order/api_getorderlist.md) |

### `leagueheadsupplier/balance.py`

阶段 6，共 3 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getbalance` | `/channels/ec/league/headsupplier/funds/balance/get` | [获取机构账户余额](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/balance/api_getbalance.md) |
| `getfundsflowdetail` | `/channels/ec/league/headsupplier/funds/flowdetail/get` | [获取资金流水详情](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/balance/api_getfundsflowdetail.md) |
| `getfundsflowlist` | `/channels/ec/league/headsupplier/funds/flowlist/get` | [获取资金流水列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/balance/api_getfundsflowlist.md) |

### `leagueheadsupplier/headsupplier.py`

阶段 6，共 4 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getshop` | `/channels/ec/league/headsupplier/shop/get` | [获取合作小店详情](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/headsupplier/api_getshop.md) |
| `getshoplist` | `/channels/ec/league/headsupplier/shop/list/get` | [获取合作小店列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/headsupplier/api_getshoplist.md) |
| `getshoplocktime` | `/channels/ec/league/headsupplier/lockcustomertime/getlocktime` | [获取店铺自定义的推广锁客时效](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/headsupplier/api_getshoplocktime.md) |
| `update_hs_relation` | `/channels/ec/league/headsupplier/headsupplierrelation/update` | [更新机构合作关系](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/headsupplier/api_update_hs_relation.md) |

### `leagueheadsupplier/opentalent/window.py`

阶段 6，共 6 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `addwindow` | `/channels/ec/league/headsupplier/window/add` | [添加机构商品到橱窗](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_addwindow.md) |
| `getwindowauth` | `/channels/ec/league/headsupplier/windowauth/get` | [获取达人橱窗授权链接](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_getwindowauth.md) |
| `getwindowauthstatus` | `/channels/ec/league/headsupplier/windowauth/status/get` | [获取达人橱窗授权状态](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_getwindowauthstatus.md) |
| `getwindowdetail` | `/channels/ec/league/headsupplier/window/getdetail` | [查询橱窗上机构商品详情](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_getwindowdetail.md) |
| `getallwindow` | `/channels/ec/league/headsupplier/window/getall` | [查询橱窗上机构商品列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_getallwindow.md) |
| `removewindow` | `/channels/ec/league/headsupplier/window/remove` | [从橱窗移除机构商品](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/window/api_removewindow.md) |

### `leagueheadsupplier/opentalent/getshop.py`

阶段 6，共 9 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getcooperativeitemlist` | `/channels/ec/league/headsupplier/cooperativeitem/list/get` | [获取合作商品列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_getcooperativeitemlist.md) |
| `listselectionproducts` | `/channels/ec/league/headsupplier/selectionproducts/list/get` | [获取机构选品广场商品列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_listselectionproducts.md) |
| `getitempromotiondetail` | `/channels/ec/league/headsupplier/item/promotiondetail/get` | [获取商品推广参数详情](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_getitempromotiondetail.md) |
| `addsubitem` | `/channels/ec/league/headsupplier/subitem/add` | [配置达人佣金率](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_addsubitem.md) |
| `getsubitemlist` | `/channels/ec/league/headsupplier/subitem/list/get` | [获取机构配置达人佣金计划列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_getsubitemlist.md) |
| `addcooperativeitem` | `/channels/ec/league/headsupplier/cooperativeitem/add` | [机构添加合作商品](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_addcooperativeitem.md) |
| `add_secondheadsupplier_item` | `/channels/ec/league/headsupplier/secondheadsupplieritem/add` | [机构给帮卖机构供货](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_add_secondheadsupplier_item.md) |
| `get_secondheadsupplier_itemlist` | `/channels/ec/league/headsupplier/secondheadsupplieritem/getlist` | [机构获取已添加的推广计划](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_get_secondheadsupplier_itemlist.md) |
| `update_secondheadsupplier_item` | `/channels/ec/league/headsupplier/secondheadsupplieritem/update` | [机构更新或删除已添加的推广计划](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/opentalent/getshop/api_update_secondheadsupplier_item.md) |

### `leagueheadsupplier/sharer/account.py`

阶段 6，共 7 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getpromoterregisterandbindstatus` | `/channels/ec/promoter/get_promoter_register_and_bind_status` | [获取推客的注册状态以及和机构的绑定状态](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_getpromoterregisterandbindstatus.md) |
| `setsharercommissioninfo` | `/channels/ec/promoter/set_sharer_commission_info` | [设置推客的的分佣类型和比例信息](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_setsharercommissioninfo.md) |
| `getbindsharerlist` | `/channels/ec/promoter/get_bind_sharer_list` | [获取机构绑定的推客信息](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_getbindsharerlist.md) |
| `mmecpromoter_headsupplier_unbind_promoter` | `/channels/ec/promoter/headsupplier_unbind_promoter` | [机构解绑推客](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_mmecpromoter_headsupplier_unbind_promoter.md) |
| `getbindshoplist` | `/channels/ec/promoter/get_bind_shop_list` | [获取合作的小店列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_getbindshoplist.md) |
| `getbindshoppromoterlist` | `/channels/ec/promoter/get_bind_shop_promoter_list` | [获取合作小店的关联账号列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_getbindshoppromoterlist.md) |
| `getbindtalentlist` | `/channels/ec/promoter/get_bind_talent_list` | [获取合作的带货者列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/account/api_getbindtalentlist.md) |

### `leagueheadsupplier/sharer/getshop.py`

阶段 6，共 8 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getproductpromotionlinkinfo` | `/channels/ec/promoter/get_product_promotion_link_info` | [获取推客对某个商品的推广短链](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_getproductpromotionlinkinfo.md) |
| `getproductpromotionqrcodeinfo` | `/channels/ec/promoter/get_product_promotion_qrcode_info` | [获取推客对某个商品的推广二维码](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_getproductpromotionqrcodeinfo.md) |
| `getpromoteproductdetail` | `/channels/ec/promoter/get_promote_product_detail` | [获取可推广的商品详情](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_getpromoteproductdetail.md) |
| `getpromoteproductlist` | `/channels/ec/promoter/get_promote_product_list` | [获取可推广的商品id列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_getpromoteproductlist.md) |
| `getpromotersingleproductpromotioninfo` | `/channels/ec/promoter/get_promoter_single_product_promotion_info` | [获取某个推客某个商品的内嵌商品卡片product_promotion_link](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_getpromotersingleproductpromotioninfo.md) |
| `getsharerproductcommissioninfo` | `/channels/ec/promoter/get_sharer_product_commission_info` | [获取推客的某个商品的推广分佣比例](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_getsharerproductcommissioninfo.md) |
| `setsharerproductcommissioninfo` | `/channels/ec/promoter/set_sharer_product_commission_info` | [设置推客的单个商品的分佣比例信息](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_setsharerproductcommissioninfo.md) |
| `getpromoterproductsharestats` | `/channels/ec/league/headsupplier/promoteraction/getproductsharestats` | [获取商品推广统计数据](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/getshop/api_getpromoterproductsharestats.md) |

### `leagueheadsupplier/sharer/coupon.py`

阶段 6，共 8 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getpromotecooperativecouponlist` | `/channels/ec/promoter/get_cooperative_coupon_list` | [获取定向券ID列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_getpromotecooperativecouponlist.md) |
| `getpromotecoupondetail` | `/channels/ec/promoter/get_coupon_detail` | [获取券ID对应的详情内容](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_getpromotecoupondetail.md) |
| `getpromotecouponpromotersharelink` | `/channels/ec/promoter/get_coupon_promoter_share_link` | [获取某个券ID对应的小程序内嵌微信小店优惠券推广参数](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_getpromotecouponpromotersharelink.md) |
| `getpromotecouponqrcode` | `/channels/ec/promoter/get_coupon_qr_code` | [获取某个券ID对应的推广二维码](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_getpromotecouponqrcode.md) |
| `getpromotecouponshortlink` | `/channels/ec/promoter/get_coupon_short_link` | [获取某个券ID对应的推广短链](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_getpromotecouponshortlink.md) |
| `getpromotepublishcouponlist` | `/channels/ec/promoter/get_public_coupon_list` | [获取公开券ID列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_getpromotepublishcouponlist.md) |
| `set_coupon_to_headsupplier` | `/channels/ec/promoter/set_coupon_to_headsupplier` | [分发优惠券给其他机构](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_set_coupon_to_headsupplier.md) |
| `get_coupon_to_headsupplier` | `/channels/ec/promoter/get_coupon_to_headsupplier` | [获取分发给其他机构的优惠券](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/coupon/api_get_coupon_to_headsupplier.md) |

### `leagueheadsupplier/sharer/live.py`

阶段 6，共 16 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getliveprotectionqrcode` | `/channels/ec/league/headsupplier/liveprotection/getqrcode` | [获取直播大场保护的提报二维码](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getliveprotectionqrcode.md) |
| `getlivecommissionproductlist` | `/channels/ec/promoter/get_live_commission_product_list` | [获取某个带货者当前直播的带货商品列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivecommissionproductlist.md) |
| `getlivenoticerecordlist` | `/channels/ec/promoter/get_live_notice_record_list` | [获取带货者的直播预约列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivenoticerecordlist.md) |
| `getlivenoticerecordqrcode` | `/channels/ec/promoter/get_live_notice_record_qr_code` | [为某个推客生成单个直播预约的推广二维码](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivenoticerecordqrcode.md) |
| `getlivenoticereservationinfo` | `/channels/ec/promoter/get_live_notice_reservation_info` | [获取直播预约的单个推客的推广预约人数](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivenoticereservationinfo.md) |
| `getliverecordlist` | `/channels/ec/promoter/get_live_record_list` | [获取带货者的直播列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getliverecordlist.md) |
| `getliverecordqrcode` | `/channels/ec/promoter/get_live_record_qr_code` | [为某个推客生成单个直播的推广二维码](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getliverecordqrcode.md) |
| `getshoplivecommissionproductlist` | `/channels/ec/promoter/get_shop_live_commission_product_list` | [获取小店关联账号的当前直播的自营商品列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshoplivecommissionproductlist.md) |
| `getshoplivenoticerecordlist` | `/channels/ec/promoter/get_shop_live_notice_record_list` | [获取小店关联账号的预约直播列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshoplivenoticerecordlist.md) |
| `getshoplivenoticerecordqrcode` | `/channels/ec/promoter/get_shop_live_notice_record_qr_code` | [为推客生成小店关联账号直播预约的推广二维码](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshoplivenoticerecordqrcode.md) |
| `getshopliverecordlist` | `/channels/ec/promoter/get_shop_live_record_list` | [获取小店关联账号的直播列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshopliverecordlist.md) |
| `getshopliverecordqrcode` | `/channels/ec/promoter/get_shop_live_record_qr_code` | [为推客生成小店关联账号直播的推广二维码](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshopliverecordqrcode.md) |
| `getshoplivenoticepromotersharelink` | `/channels/ec/promoter/get_shop_live_notice_promoter_share_link` | [为推客获取小店关联账号直播预约的推广参数](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getshoplivenoticepromotersharelink.md) |
| `getlivenoticepromotersharelink` | `/channels/ec/promoter/get_live_notice_promoter_share_link` | [生成某个带货者的用于直播预约的推广参数](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivenoticepromotersharelink.md) |
| `getlivenoticestats` | `/channels/ec/league/headsupplier/promoteraction/getlivenoticestats` | [获取直播预告推广统计数据](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getlivenoticestats.md) |
| `getpromoterlivestats` | `/channels/ec/league/headsupplier/promoteraction/getlivestats` | [获取直播推广统计数据](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/live/api_getpromoterlivestats.md) |

### `leagueheadsupplier/sharer/video.py`

阶段 6，共 4 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getfeedlist` | `/channels/ec/promoter/get_feed_list` | [获取带货者推广的短视频信息](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/video/api_getfeedlist.md) |
| `getfeedpromotioninfo` | `/channels/ec/promoter/get_feed_promotion_info` | [生成某个带货者的某些短视频内嵌短视频卡片需要的feedtoken](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/video/api_getfeedpromotioninfo.md) |
| `getshopfeedlist` | `/channels/ec/promoter/get_shop_feed_list` | [获取小店关联账号的短视频列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/video/api_getshopfeedlist.md) |
| `getshopfeedpromotioninfo` | `/channels/ec/promoter/get_shop_feed_promotion_info` | [生成小店关联账号的短视频内嵌小程序推广信息](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/video/api_getshopfeedpromotioninfo.md) |

### `leagueheadsupplier/sharer/article.py`

阶段 6，共 2 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getshopmparticlelist` | `/channels/ec/promoter/get_shop_mp_article_list` | [获取小店关联账号的文章列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/article/api_getshopmparticlelist.md) |
| `gettalentbizarticlelist` | `/channels/ec/promoter/get_talent_biz_article_list` | [获取某个带货者可推广文章列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/article/api_gettalentbizarticlelist.md) |

### `leagueheadsupplier/sharer/clue.py`

阶段 6，共 2 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getclue` | `/channels/ec/league/headsupplier/clue/get` | [推客机构获取内容推广的自营商品订单详情](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/clue/api_getclue.md) |
| `getcluelist` | `/channels/ec/league/headsupplier/clue/list/get` | [推客机构获取内容推广的自营商品订单列表](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/sharer/clue/api_getcluelist.md) |

## supplier

[微信官方接口目录](https://developers.weixin.qq.com/doc/store/supplier/api/index.md)

### `supplier/basics.py`

阶段 1，共 8 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getaccesstoken` | `/cgi-bin/token` | [获取接口调用凭据](https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_getaccesstoken.md) |
| `getapiquota` | `/cgi-bin/openapi/quota/get` | [查询API调用额度](https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_getapiquota.md) |
| `clearquota` | `/cgi-bin/clear_quota` | [重置API调用次数](https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_clearquota.md) |
| `clearquotabyappsecret` | `/cgi-bin/clear_quota/v2` | [使用AppSecret重置API调用次数](https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_clearquotabyappsecret.md) |
| `clearapiquota` | `/cgi-bin/openapi/quota/clear` | [重置指定API调用次数](https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_clearapiquota.md) |
| `getapidomainip` | `/cgi-bin/get_api_domain_ip` | [获取微信API服务器IP](https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_getapidomainip.md) |
| `getcallbackip` | `/cgi-bin/getcallbackip` | [获取微信推送服务器IP](https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_getcallbackip.md) |
| `callbackcheck` | `/cgi-bin/callback/check` | [网络通信检测](https://developers.weixin.qq.com/doc/store/supplier/api/basics/api_callbackcheck.md) |

### `supplier/account.py`

阶段 7，共 1 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_supplier_base_info` | `/channels/ec/supplier/base/get_supplier_base_info` | [获取供货商基础信息](https://developers.weixin.qq.com/doc/store/supplier/api/account/api_get_supplier_base_info.md) |

### `supplier/dropship/dropship_relation.py`

阶段 7，共 3 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `get_ec_list` | `/channels/ec/supplier/relation/get_ec_list` | [获取关联的商家列表](https://developers.weixin.qq.com/doc/store/supplier/api/dropship/dropship-relation/api_get_ec_list.md) |
| `accept_invitation` | `/channels/ec/supplier/relation/accept_invitation` | [同意商家关联申请](https://developers.weixin.qq.com/doc/store/supplier/api/dropship/dropship-relation/api_accept_invitation.md) |
| `reject_invitation` | `/channels/ec/supplier/relation/reject_invitation` | [拒绝商家关联申请](https://developers.weixin.qq.com/doc/store/supplier/api/dropship/dropship-relation/api_reject_invitation.md) |

### `supplier/dropship/dropship_order.py`

阶段 7，共 3 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `dropship_list` | `/channels/ec/order/dropship/supplier/list` | [获取代发单列表](https://developers.weixin.qq.com/doc/store/supplier/api/dropship/dropship-order/api_dropship_list.md) |
| `dropship_get` | `/channels/ec/order/dropship/supplier/get` | [查询代发单详情](https://developers.weixin.qq.com/doc/store/supplier/api/dropship/dropship-order/api_dropship_get.md) |
| `dropship_search` | `/channels/ec/order/dropship/supplier/search` | [搜索代发单](https://developers.weixin.qq.com/doc/store/supplier/api/dropship/dropship-order/api_dropship_search.md) |

### `supplier/supply/supply_category.py`

阶段 7，共 8 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getallcategory` | `/shop/ec/category/all` | [获取所有类目](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getallcategory.md) |
| `getcategorydetail` | `/shop/ec/category/detail` | [获取类目信息](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getcategorydetail.md) |
| `addcategory` | `/channels/ec/category/add` | [申请类目](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_addcategory.md) |
| `cancelauditcategory` | `/shop/ec/category/audit/cancel` | [撤销类目审核](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_cancelauditcategory.md) |
| `getcategoryrelationlist` | `/shop/ec/category/get_category_relation_list` | [获取店铺的类目权限列表](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getcategoryrelationlist.md) |
| `getcategoryrelationdetail` | `/shop/ec/category/get_category_relation_detail` | [获取店铺的类目权限详情](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getcategoryrelationdetail.md) |
| `getbizcatflowlist` | `/shop/ec/category/getbizcatflowlist` | [获取店铺的类目审核单列表](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getbizcatflowlist.md) |
| `getbizcatflowdetail` | `/shop/ec/category/getbizcatflowdetail` | [获取店铺的类目审核单详情](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-category/api_getbizcatflowdetail.md) |

### `supplier/supply/supply_product.py`

阶段 7，共 12 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `getcategoryproductrule` | `/shop/ec/category/getcategoryproductrule` | [获取类目下商品发布规则](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_getcategoryproductrule.md) |
| `addsupplyproduct` | `/channels/ec/supplier/product/add` | [添加货品](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_addsupplyproduct.md) |
| `updatesupplyproduct` | `/channels/ec/supplier/product/update` | [更新货品](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_updatesupplyproduct.md) |
| `getsupplyproduct` | `/channels/ec/supplier/product/get` | [获取货品详情](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_getsupplyproduct.md) |
| `getsupplyproductlist` | `/channels/ec/supplier/product/list/get` | [获取货品列表](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_getsupplyproductlist.md) |
| `deletesupplyproduct` | `/channels/ec/supplier/product/delete` | [删除货品](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_deletesupplyproduct.md) |
| `listingsupplyproduct` | `/channels/ec/supplier/product/listing` | [上架货品](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_listingsupplyproduct.md) |
| `delistingsupplyproduct` | `/channels/ec/supplier/product/delisting` | [下架货品](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_delistingsupplyproduct.md) |
| `cancelauditsupplyproduct` | `/channels/ec/supplier/product/audit/cancel` | [撤回货品审核](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_cancelauditsupplyproduct.md) |
| `updatesupplyproductauditfree` | `/channels/ec/supplier/product/auditfree` | [免审更新货品](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_updatesupplyproductauditfree.md) |
| `product_classify` | `/channels/ec/product/category/classify` | [类目推荐](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_product_classify.md) |
| `externalproductmappingnew` | `/channels/ec/product/externalproductmappingnew` | [商品属性映射及推荐](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product/api_externalproductmappingnew.md) |

### `supplier/supply/supply_product_stock.py`

阶段 7，共 4 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `batchgetstock` | `/channels/ec/product/stock/batchget` | [批量获取库存信息](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product-stock/api_batchgetstock.md) |
| `getstock` | `/channels/ec/product/stock/get` | [获取库存](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product-stock/api_getstock.md) |
| `getstockflow` | `/channels/ec/product/stock/getflow` | [获取库存流水](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product-stock/api_getstockflow.md) |
| `updatestock` | `/channels/ec/product/stock/update` | [快速更新库存](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-product-stock/api_updatestock.md) |

### `supplier/supply/freight_template.py`

阶段 7，共 4 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `addfreighttemplate` | `/channels/ec/merchant/addfreighttemplate` | [增加运费模版](https://developers.weixin.qq.com/doc/store/supplier/api/supply/freight-template/api_addfreighttemplate.md) |
| `getfreighttemplatedetail` | `/channels/ec/merchant/getfreighttemplatedetail` | [查询运费模版](https://developers.weixin.qq.com/doc/store/supplier/api/supply/freight-template/api_getfreighttemplatedetail.md) |
| `getfreighttemplatelist` | `/channels/ec/merchant/getfreighttemplatelist` | [获取运费模板列表](https://developers.weixin.qq.com/doc/store/supplier/api/supply/freight-template/api_getfreighttemplatelist.md) |
| `updatefreighttemplate` | `/channels/ec/merchant/updatefreighttemplate` | [更新运费模版](https://developers.weixin.qq.com/doc/store/supplier/api/supply/freight-template/api_updatefreighttemplate.md) |

### `supplier/supply/supply_order.py`

阶段 7，共 3 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `supplyorder_list` | `/channels/ec/order/supplyorder/supplier/list` | [获取供货单列表](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-order/api_supplyorder_list.md) |
| `supplyorder_get` | `/channels/ec/order/supplyorder/supplier/get` | [查询供货单详情](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-order/api_supplyorder_get.md) |
| `supplyorder_search` | `/channels/ec/order/supplyorder/supplier/search` | [搜索供货单](https://developers.weixin.qq.com/doc/store/supplier/api/supply/supply-order/api_supplyorder_search.md) |

### `supplier/delivery/address.py`

阶段 7，共 5 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `addaddress` | `/channels/ec/merchant/address/add` | [添加地址](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/address/api_addaddress.md) |
| `getaddresslist` | `/channels/ec/merchant/address/list` | [获取地址列表](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/address/api_getaddresslist.md) |
| `getaddress` | `/channels/ec/merchant/address/get` | [获取地址详情](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/address/api_getaddress.md) |
| `updateaddress` | `/channels/ec/merchant/address/update` | [更新地址](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/address/api_updateaddress.md) |
| `deleteaddress` | `/channels/ec/merchant/address/delete` | [删除地址](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/address/api_deleteaddress.md) |

### `supplier/delivery/electronic.py`

阶段 7，共 17 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `ewaybill_get_template_config` | `/channels/ec/logistics/ewaybill/biz/template/config` | [获取面单标准模板](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_get_template_config.md) |
| `ewaybill_createtemplate` | `/channels/ec/logistics/ewaybill/biz/template/create` | [新增面单模板](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_createtemplate.md) |
| `ewaybill_deltemplate` | `/channels/ec/logistics/ewaybill/biz/template/delete` | [删除面单模版](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_deltemplate.md) |
| `ewaybill_updatetemplate` | `/channels/ec/logistics/ewaybill/biz/template/update` | [更新面单模版](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_updatetemplate.md) |
| `ewaybill_gettemplate` | `/channels/ec/logistics/ewaybill/biz/template/get` | [获取面单模板信息](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_gettemplate.md) |
| `ewaybill_gettemplatebyid` | `/channels/ec/logistics/ewaybill/biz/template/getbyid` | [根据模板ID获取面单模板信息](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_gettemplatebyid.md) |
| `ewaybill_getacct` | `/channels/ec/logistics/ewaybill/biz/account/get` | [查询开通的电子面单网点/账号信息](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_getacct.md) |
| `getdeliverycompanylistnew` | `/channels/ec/order/deliverycompanylist/new/get` | [获取快递公司列表](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_getdeliverycompanylistnew.md) |
| `ewaybill_getdeliverylist` | `/channels/ec/logistics/ewaybill/biz/delivery/get` | [查询开通的快递公司列表](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_getdeliverylist.md) |
| `ewaybill_precreateorder` | `/channels/ec/logistics/ewaybill/biz/order/precreate` | [电子面单预取号](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_precreateorder.md) |
| `ewaybill_createorder` | `/channels/ec/logistics/ewaybill/biz/order/create` | [电子面单取号](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_createorder.md) |
| `ewaybill_addsuborder` | `/channels/ec/logistics/ewaybill/biz/order/addsuborder` | [电子面单子件追加](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_addsuborder.md) |
| `ewaybill_cancelorder` | `/channels/ec/logistics/ewaybill/biz/order/cancel` | [电子面单取消下单](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_cancelorder.md) |
| `ewaybill_getorder` | `/channels/ec/logistics/ewaybill/biz/order/get` | [查询面单详情](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_getorder.md) |
| `get_print_content_supplier` | `/channels/ec/logistics/ewaybill/biz/order/getprintinfo` | [获取打印报文](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_get_print_content_supplier.md) |
| `ewaybill_printorder` | `/channels/ec/logistics/ewaybill/biz/order/print` | [打印成功通知](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_printorder.md) |
| `ewaybill_batchprintorder` | `/channels/ec/logistics/ewaybill/biz/order/batchprint` | [批量打印通知](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/electronic/api_ewaybill_batchprintorder.md) |

### `supplier/delivery/shipping.py`

阶段 7，共 2 项。

| SDK 方法 | 请求路径 | 官方接口 |
| --- | --- | --- |
| `delivery_send` | `/channels/ec/order/dropship/supplier/delivery/send` | [代发单与供货单发货](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/shipping/api_delivery_send.md) |
| `delivery_update` | `/channels/ec/order/dropship/supplier/delivery/update` | [修改代发单与供货单物流](https://developers.weixin.qq.com/doc/store/supplier/api/delivery/shipping/api_delivery_update.md) |
