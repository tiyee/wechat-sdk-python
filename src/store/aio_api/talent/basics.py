# Generated from src/store/api/talent/basics.py by tools/generate_aio_api.py.
"""微信小店达人基础服务接口."""

from .._account import AccountAPI


class BasicsAPI(AccountAPI):
    """达人基础接口.

    通过 BasicsAPI(client) 绑定当前小店账号。
    凭据获取、配额管理、网络检测和 IP 查询沿用各角色共用的 _account.AccountAPI 实现。
    """
