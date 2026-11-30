from wechat_sdk.store.api._account import AccountAPI


class BasicsAPI(AccountAPI):
    """达人基础接口。

    按微信官方角色目录，从 client.talent.basics 访问。
    凭据获取、配额管理、网络检测和 IP 查询沿用各角色共用的 _account.AccountAPI 实现。
    """
