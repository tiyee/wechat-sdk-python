"""Example of configuring the generic transport; no network request is made."""

from wechat_sdk.core import MemoryTokenStore
from wechat_sdk.open_platform import OpenPlatformClient

store = MemoryTokenStore()
store.set("access_token", "YOUR_ACCESS_TOKEN")

with OpenPlatformClient(token_store=store, max_retries=1) as client:
    # Call client.request with a real API path and appropriate parameters.
    pass
