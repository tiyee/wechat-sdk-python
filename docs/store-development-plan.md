# 微信小店 API 开发计划

在现有 `wechat_sdk.store.StoreClient` 上增加四个角色入口。按 2026-11-25 核对的四份官方目录，共规划 **459 个公开接口方法、76 个业务模块**。统计单位是角色目录中的接口详情页。同一 HTTP 路径出现在多个角色时，各角色保留自己的入口和契约测试。[逐项接口与文件清单](./store-api-inventory.md)

| 角色 | 客户端入口 | 接口数 | 业务模块数 | 官方目录 |
| --- | --- | ---: | ---: | --- |
| 小店商家 | `client.shop` | 291 | 46 | [shop/API](https://developers.weixin.qq.com/doc/store/shop/API/index.md) |
| 带货达人 | `client.talent` | 12 | 3 | [talent/openapi](https://developers.weixin.qq.com/doc/store/talent/openapi/index.md) |
| 带货机构 | `client.leagueheadsupplier` | 86 | 15 | [leagueheadsupplier/api](https://developers.weixin.qq.com/doc/store/leagueheadsupplier/api/index.md) |
| 供货商 | `client.supplier` | 70 | 12 | [supplier/api](https://developers.weixin.qq.com/doc/store/supplier/api/index.md) |

七个阶段的接口已接入 `StoreClient`。运行 `uv run pytest tests/test_store.py` 可离线核对四个角色的公开方法、官方详情页、请求路径和参数，并回放商品、达人佣金单及跨账号代发流程。[逐项请求样例](../tests/fixtures/store_routes.jsonl) · [离线验收测试](../tests/test_store.py)

## 从文档路径定位文件和方法

以 `src/wechat_sdk/store/api/` 为根。先取角色，再从文档路径中去掉该角色紧随其后的 `API/`、`openapi/` 或 `api/`。剩余路径的末段定义接口方法，倒数第二段作为 `.py` 文件名，更前的每一段保留为子包。Python 包名和文件名中的连字符转为下划线。方法名沿用仓库约定，去掉文档扩展名和开头的 `api_`，保留其余拼写。客户端属性与文件层级一致。

| 官方路径（相对于 `/doc/store/`，省略扩展名） | SDK 文件（相对于 `src/wechat_sdk/store/api/`） | 公开调用 |
| --- | --- | --- |
| `shop/API/channels-shop-product/shop/api_addproduct` | `shop/channels_shop_product/shop.py` | `client.shop.channels_shop_product.shop.addproduct(...)` |
| `talent/openapi/order/api_get_order_detail` | `talent/order.py` | `client.talent.order.get_order_detail(...)` |
| `leagueheadsupplier/api/sharer/clue/api_getclue` | `leagueheadsupplier/sharer/clue.py` | `client.leagueheadsupplier.sharer.clue.getclue(...)` |
| `supplier/api/supply/supply-product/api_getcategoryproductrule` | `supplier/supply/supply_product.py` | `client.supplier.supply.supply_product.getcategoryproductrule(...)` |

商家侧的 `shop/API/supplier/order/` 映射为 `shop/supplier/order.py`，供货商侧的 `supplier/api/dropship/dropship-order/` 映射为 `supplier/dropship/dropship_order.py`。两个文件分别面向分配代发的商家和履约的供货商。

目录里有一个特殊末段 `mmecapi_addproductthirdpartysource`。计划将它放入 `shop/channels_shop_product/shop.py`，按详情页英文名公开为 `addproductthirdpartysource`。其他以 `api_mmecapi_` 开头的条目仍按通则只去掉 `api_`。[新增第三方货源信息](https://developers.weixin.qq.com/doc/store/shop/API/channels-shop-product/shop/mmecapi_addproductthirdpartysource.md)

## Client 与 API 的分工

- 扩展已有 `StoreClient`，复用同步传输、可注入的 `httpx.Client` 和 `TokenStore`。每个客户端实例绑定当前调用账号，按账号隔离凭据存储。角色入口用于定位资源，调用权限取决于该账号或其授权凭据。[StoreClient](../src/wechat_sdk/store/client.py) · [公共传输层](../src/wechat_sdk/core/client.py)
- 当前账号的 `app_id`、`secret_id`、`mch_id` 及适用的密钥、证书由 Client 持有。公开方法仅接收业务参数，目标店铺、达人、订单等标识保留微信协议字段名。公共签名、验签、加解密由 Client 处理，接口按需声明加密字段。
- 资源类通过 `BASE_URL` 声明请求域名，方法只给出 HTTP 方法、相对请求路径及业务参数。下载微信返回的地址前，由对应 API 类校验其域名。凭据获取请求按协议关闭自动 token 注入。[API 基类](../src/wechat_sdk/core/api.py) · [获取接口调用凭据](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getaccesstoken.md)
- 每个公开接口方法的 docstring 首行使用详情页的官方英文名，保留大小写及下划线。空一行后以“该接口用于”说明操作及对象。例如 `client.shop.apimgnt.common.getaccesstoken()` 的文档开头如下。[获取接口调用凭据](https://developers.weixin.qq.com/doc/store/shop/API/apimgnt/common/api_getaccesstoken.md)

```text
接口英文名：getAccessToken

该接口用于获取当前微信小店商家的接口调用凭据。
```

## 开发顺序与验收

阶段 1 建立四个角色的凭据入口和离线请求测试。阶段 2 先用接口数最少的达人目录验证端到端调用。其余阶段按业务交付，逐文件归属见清单。

| 阶段 | 接口数 | 交付范围 | 离线验收场景 |
| --- | ---: | --- | --- |
| 1 · 四角色基础接口 | 35 | 商家 `apimgnt/common` 10 项、达人 `basics` 8 项、机构 `basic` 9 项、供货商 `basics` 8 项 | 从四个公开入口分别获取凭据，校验各账号的 appid、secret 和 token 使用位置。分别验证配额查询与重置。 |
| 2 · 达人订单与橱窗 | 4 | `talent/order`、`talent/window` | 从佣金单列表取订单与 SKU 标识查询详情，从橱窗列表取商品并获取详情。 |
| 3 · 商家开店与商品 | 74 | 素材资源、店铺信息、类目及规则、品牌、商品、库存、赠品及限时抢购 | 回放上传素材、读取类目、添加商品、查询库存，验证文件上传和嵌套商品字段。 |
| 4 · 商家交易与履约 | 107 | 订单、售后、物流、仓库、质检、客服和平台工单 | 回放查单、发货、查询售后单及处理工单，核对面单参数和状态变更请求。 |
| 5 · 商家经营与合作 | 100 | 主页、收藏、资金、优惠券、联盟、供货合作、供货单、企微、小程序合作、罗盘、会员和国补开票 | 回放优惠券创建与查询、订单代发分配、资金查询和会员查询。验证返回下载地址的处理。 |
| 6 · 带货机构业务 | 77 | 合作店铺、商品类目、佣金单、账户、达人橱窗与合作商品、推客推广及订单线索 | 回放合作商品查询、橱窗操作、推广短链和佣金单查询，校验机构凭据与目标带货者字段。 |
| 7 · 供货商业务 | 62 | 供货商账号、代发关系与代发单、供货商品与库存、运费模板、供货单及物流 | 用供货商凭据查询代发单、发货及修改物流。与商家分配代发的请求分别断言角色入口和协议路径。 |
| **合计** | **459** | **76 个业务模块** | 每项均能从公开入口追溯至对应的详情页和请求测试。 |

### 首个业务接口的验收样例

使用 `httpx.MockTransport` 和预置达人 token，从 `StoreClient` 调用 `client.talent.order.get_order_detail(order_id="O1", sku_id="S1")`。断言请求为 `POST /channels/ec/talent/get_order_detail`，查询串携带 `access_token`，JSON 请求体仅含字符串 `order_id` 和 `sku_id`。再传入可选的 `special_id`，核对其原值进入请求体。成功回放校验佣金信息，失败回放校验 `WeChatAPIError` 保留微信错误码。[获取佣金单详情](https://developers.weixin.qq.com/doc/store/talent/openapi/order/api_get_order_detail.md)

### 每批交付条件

1. 对照详情页确认官方英文名、HTTP 方法、域名、相对路径、凭据类型、参数位置和返回格式。清单中的每个方法均能从对应角色入口调用。
2. 用离线契约测试逐项断言请求。按实际接口覆盖可选字段省略、分页、嵌套对象、上传、下载，以及微信业务错误。写操作遇到传输失败时验证请求不会被意外重复发送。
3. 按角色核对官方详情页集合、公开方法集合和测试清单。共享协议实现时保留各角色的测试。全部阶段完成后，运行仓库现有测试，检查四角色条目数分别为 291、12、86、70。
