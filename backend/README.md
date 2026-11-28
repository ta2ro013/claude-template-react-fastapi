# backend

FastAPI の API です。セットアップと全体の規約はリポジトリ直下の [README.md](../README.md) を見てください。

```bash
uv sync --all-groups
uv run uvicorn app.main:app --reload --port 8000
uv run pytest
uv run ruff check .
```

サンプルのメモはプロセス内メモリに保存します。再起動すると消えます。

schema を変えたら、リポジトリルートで `just gen-api`。
