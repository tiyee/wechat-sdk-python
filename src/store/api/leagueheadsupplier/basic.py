from wechat_sdk.store.api._account import StableAccountAPI


class BasicAPI(StableAccountAPI):
    """带货机构基础接口。

    按微信官方角色目录，从 client.leagueheadsupplier.basic 访问。
    通用账号方法继承自 _account.AccountAPI，稳定版凭据方法由 _account.StableAccountAPI 提供。
    """
