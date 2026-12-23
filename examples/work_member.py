"""Read a member with either the synchronous or the asynchronous API."""

import asyncio
import sys
from os import environ

from wechat_sdk_python.work import WorkClient
from wechat_sdk_python.work.aio_api.user import UserAPI as AsyncUserAPI
from wechat_sdk_python.work.api.user import UserAPI
from wechat_sdk_python.work.models.user import GetResponse


def read_member() -> GetResponse:
    """Read a member using credentials supplied through the environment.

    Returns:
        GetResponse: Member fields visible to the application.
    """
    with WorkClient(
        app_id=environ["CORPID"], secret_id=environ["APP_SECRET"]
    ) as client:
        return UserAPI(client).get(user_id=environ["USER_ID"])


async def read_member_async() -> GetResponse:
    """Read a member using the asynchronous transport.

    Returns:
        GetResponse: Member fields visible to the application.
    """
    async with WorkClient(
        app_id=environ["CORPID"], secret_id=environ["APP_SECRET"]
    ) as client:
        return await AsyncUserAPI(client).get(user_id=environ["USER_ID"])


if __name__ == "__main__":
    if "--async" in sys.argv:
        asyncio.run(read_member_async())
    else:
        read_member()
    print("已读取成员资料。")
