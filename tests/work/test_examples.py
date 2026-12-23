"""Exercise the standalone Work examples with network access disabled."""

import asyncio
import runpy
from functools import partial
from pathlib import Path

import httpx

from wechat_sdk_python.work import WorkClient

EXAMPLES = Path(__file__).resolve().parents[2] / "examples"


def test_offline_example(capsys):
    """Check all three identities using the public entry point.

    Args:
        capsys: Captures the example's success message.
    """
    runpy.run_path(str(EXAMPLES / "work_offline.py"), run_name="__main__")
    assert "离线验证通过" in capsys.readouterr().out


def test_member_example(monkeypatch):
    """Read a member with both clients without contacting a real enterprise.

    Args:
        monkeypatch: Supplies synthetic account details and a local HTTP transport.
    """

    def reply(request):
        """Handle the two requests made by the example.

        Args:
            request: A credential or member request.

        Returns:
            httpx.Response: Simulated platform response.
        """
        if request.url.path == "/cgi-bin/gettoken":
            assert request.url.params["corpid"] == "demo"
            return httpx.Response(
                200, json={"access_token": "token", "expires_in": 7200}
            )
        assert request.url.path == "/cgi-bin/user/get"
        assert dict(request.url.params) == {"userid": "member", "access_token": "token"}
        return httpx.Response(200, json={"userid": "member", "errcode": 0})

    monkeypatch.setenv("CORPID", "demo")
    monkeypatch.setenv("APP_SECRET", "secret")
    monkeypatch.setenv("USER_ID", "member")
    with httpx.Client(transport=httpx.MockTransport(reply)) as pool:
        monkeypatch.setattr(
            "wechat_sdk_python.work.WorkClient", partial(WorkClient, http_client=pool)
        )
        code = runpy.run_path(str(EXAMPLES / "work_member.py"))
        member = code["read_member"]()
        assert member.user_id == "member"
        assert asyncio.run(code["read_member_async"]()) == member
