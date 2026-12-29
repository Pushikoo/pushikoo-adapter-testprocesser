import pytest
from pushikoo_sdk import Message
from pushikoo_sdk.markdown import parser, to_text
from pushikoo_sdk.testing import plugin_client

from pushikoo_adapter_testprocesser import TestProcesser as Plugin


async def process(test, body, files=None):
    msg = Message(
        source_id="A",
        ts="2026-12-21T00:00:00Z",
        title="A",
        body=body,
        extra={"key": "A"},
    )
    response = await test.call(
        "/processer/process",
        message=msg,
        context={
            "files": files or {},
            "config": {"field1": 2},
            "instance_config": {"field1": 3.5},
        },
    )
    assert response.status_code == 200
    return response.json()


async def test_replacement_scope():
    async with plugin_client(Plugin()) as test:
        manifest = (await test.client.get("/manifest")).json()
        assert (
            manifest["name"] == "pushikoo-adapter-testprocesser"
            and manifest["role"] == "processer"
        )
        result = await process(test, r"\*A\* A **DONOT A** [A](https://example.org/A)")
        assert result["result"] == "message"
        msg = result["message"]
        assert msg["source_id"] == msg["title"] == msg["extra"]["key"] == "A"
        assert to_text(msg["body"]) == "*B* B DONOT A A"
        assert '<a href="https://example.org/A">A</a>' in parser().render(msg["body"])


async def test_leading_image_and_code():
    async with plugin_client(Plugin()) as test:
        key = test.host.add_file(b"pixels", "image/png")
        uri = f"pushikoo://files/{key}"
        info = test.host.info(key) | {"width": 1, "height": 1}
        body = f"![DONOT A]({uri}) `DONOT A` [A](https://example.org/A)"
        msg = (await process(test, body, {key: info}))["message"]
        html = parser().render(msg["body"])
        assert f'src="{uri}" alt="DONOT A"' in html
        assert "<code>DONOT A</code>" in html
        assert '<a href="https://example.org/A">B</a>' in html


@pytest.mark.parametrize("body", ["DONOT send A", "**DONOT** send A"])
async def test_drop(body):
    async with plugin_client(Plugin()) as test:
        assert await process(test, body) == {
            "result": "drop",
            "reason": "DONOT received",
        }
        assert (await process(test, "A"))["message"]["body"].strip() == "B"


async def test_empty_body():
    async with plugin_client(Plugin()) as test:
        result = await process(test, "")
        assert result["result"] == "message" and not result["message"]["body"].strip()
