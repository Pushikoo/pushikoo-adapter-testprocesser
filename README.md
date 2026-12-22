# pushikoo-adapter-testprocesser

Python 3.12 · [Pushikoo SDK](https://github.com/Pushikoo/pushikoo-sdk-python/tree/v0.3.0) · HTTP 协议 1.0.0 · AGPL-3.0-only

同步 Processer 模板，SDK 在线程池中运行它。只处理正文的**第一个非空白文字节点**：包含 `DONOT` 时返回 `Dropped(reason="DONOT received")`，否则将该节点里的大写 A 全部替换成 B。与旧示例一样不对后续段落做全局替换。

## 配置与行为

插件级和实例级配置均为 `{"field1":1}`，类型为数值、默认 1。保留旧字段作为模型示例，不控制替换逻辑。无密钥、无外部服务。

- 使用 SDK `map_text` 处理解码后的文字，由 SDK 转义写回；不触碰图片、链接地址、代码、元数据。链接的可见标签属于文字节点。
- 空正文、只有图片或代码的消息可正常通过。首项为图片时跳过它，处理其后的第一个文字节点。
- 例如 `A **A**` 变为 `B **A**`；`DONOT send` 被丢弃。Markdown 格式化可能改变等价排版，比较结果请按节点语义判断。
- 处理状态只在单次调用内保存。改成真实插件时不要把配置、计数器或消息存到共享的业务对象上。

与 testgetter 联调：基线后增加 `get_list_option.count`，testpusher 的首段应包含 `B mock post`。改用新 ID `drop` 可验证终止。

## 启动

与主程序共用 compose 内网，在已有的 `services` 下添加以下服务。示例无持久状态，不需要数据卷，不向宿主机暴露端口。注册密钥使用主程序的同一环境变量，不要提交到仓库。

```yaml
services:
  testprocesser:
    image: ghcr.io/pushikoo/pushikoo-adapter-testprocesser:rewrite
    restart: unless-stopped
    environment:
      PUSHIKOO_URL: http://pushikoo:8000
      PUSHIKOO_PLUGIN_URL: http://testprocesser:8000
      PUSHIKOO_JOIN_SECRET: ${PUSHIKOO_JOIN_SECRET}
```

SDK 在注册后提供受保护的 `/manifest`、`/health` 和 `POST /processer/process`。每个容器只运行一个 worker。

## 开发与发布

```bash
uv sync --locked
uv run ruff check
uv run ruff format --check
uv run pytest -q
docker build --pull -t testprocesser:local .
```

[测试](test/test_basic.py) 用 SDK 的假宿主调用插件，不依赖线上环境。推送 `rewrite` 后 [GitHub Actions](.github/workflows/image.yml) 先跑测试，再构建镜像、运行独立协议 1.0.0 一致性检查。通过后发布 `:rewrite` 和 `:sha-<7 位提交哈希>`；固定版本测试建议用后者。正式版标签 `vX.Y.Z` 对应镜像 `:X.Y.Z`。不再发布到 PyPI。
