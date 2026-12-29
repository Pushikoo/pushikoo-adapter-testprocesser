from importlib.metadata import version

from pushikoo_sdk import Dropped, Message, Processer, create_app
from pushikoo_sdk.context import CallContext
from pushikoo_sdk.markdown import parser, serialize

from .config import AdapterConfig, InstanceConfig


class TestProcesser(Processer):
    name = "pushikoo-adapter-testprocesser"
    version = version(name)
    config_model = AdapterConfig
    instance_config_model = InstanceConfig

    def process(
        self, ctx: CallContext[AdapterConfig, InstanceConfig], message: Message
    ) -> Message | Dropped:
        # Per-call state: one processer object can serve several instances concurrently.
        first = True
        drop = False

        def edit(text: str) -> str:
            nonlocal first, drop
            if not first or not text.strip():
                return text
            first = False
            drop = "DONOT" in text
            return text.replace("A", "B")

        env: dict = {}
        tokens = parser().parse(message.body, env)
        for token in tokens:
            for child in token.children or ():
                if child.type == "text":
                    child.content = edit(child.content)
        body = serialize(tokens, env)
        if drop:
            return Dropped(reason="DONOT received")
        return message.model_copy(update={"body": body})


app = create_app(TestProcesser())
