# pushikoo-adapter-testprocesser

Example [Pushikoo](https://github.com/Pushikoo/Pushikoo) processer and template for new processers.

## Behavior

The plugin looks at the first non-blank text node of the body:

- If it contains `DONOT`, the message is dropped with the reason `DONOT received`.
- Otherwise every `A` in this node becomes `B`. `A **A**` turns into `B **A**`.

Later text, images, link targets, code and metadata are not changed. Messages without text pass through.

## Configuration

Plugin and instance each have one number, `field1` (default 1). It demonstrates configuration and has no effect.

## Deployment

Add the service to the Compose project of the [Pushikoo](https://github.com/Pushikoo/Pushikoo) host:

```yaml
services:
  testprocesser:
    image: ghcr.io/pushikoo/pushikoo-adapter-testprocesser:<version>
    restart: unless-stopped
    environment:
      PUSHIKOO_URL: http://pushikoo:8000
      PUSHIKOO_PLUGIN_URL: http://testprocesser:8000
      PUSHIKOO_JOIN_SECRET: ${PUSHIKOO_JOIN_SECRET}
```

`PUSHIKOO_JOIN_SECRET` is the registration secret of the host. The plugin registers itself; do not publish its port. The plugin keeps no state and needs no volume.

## Development

```sh
uv sync --locked
uv run ruff check && uv run ruff format --check
uv run pytest -q
docker build -t pushikoo-adapter-testprocesser:local .
```

The tests run offline. CI also runs the [conformance checker](https://github.com/Pushikoo/Pushikoo/blob/main/protocol/README.md#conformance-checker) against the image. A `vX.Y.Z` tag publishes the image and creates a GitHub release.
