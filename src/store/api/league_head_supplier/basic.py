from wechat_sdk.store.api._account import StableAccountAPI


class BasicAPI(StableAccountAPI):
    """带货机构基础接口。

    通过 BasicAPI(client) 绑定当前小店账号。
    通用账号方法继承自 _account.AccountAPI，稳定版凭据方法由 _account.StableAccountAPI 提供。
    """
