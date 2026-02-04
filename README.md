## qr-generator

Command-line tool that generates a QR code PNG from a URL.

### Install deps

```bash
UV_CACHE_DIR=/tmp/uv-cache uv sync
```

### Usage

```bash
uv run qr-generator "https://example.com" --output example.png
```

```bash
uv run python -m qr_generator "https://example.com" --output example.png
```
