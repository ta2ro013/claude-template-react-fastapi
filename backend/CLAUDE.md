# backend

FastAPI アプリケーション。ルートの `CLAUDE.md` が全体規則で、ここは backend 固有の補足である。

## レイヤ

| パス | 置いてよいもの |
| --- | --- |
| `app/api/routes` | HTTP。`Depends` で service を受け、schema を返す |
| `app/schemas` | リクエストとレスポンス |
| `app/services` | ユースケース。FastAPI を import しない |
| `app/repositories` | `Protocol` と adapter。今は `InMemoryNoteRepository` |
| `app/domain` | dataclass とドメイン例外 |
| `app/core` | `Settings` のみが環境変数を読む |
| `tests` | service の単体と、`TestClient` による HTTP |

新しいリソースは `notes` と同じファイル分割にする。例外を HTTP に変える処理は `app/api/errors.py` に足す。

import の向きは `lint-imports` が検査する。

- 順は `app.api.routes`、`app.services`、`app.repositories`、`app.domain`
- domain は他の層を import しない
- routes は repositories を直接 import しない

## コマンド

```bash
uv sync --all-groups
uv run uvicorn app.main:app --reload --port 8000
uv run pytest
uv run ruff check .
uv run ruff format .
uv run pyright
uv run lint-imports
uv run python -m scripts.export_openapi ../frontend/src/api/generated/openapi.json
```

schema を変えたら、リポジトリルートで `just gen-api`。サーバは起動しない。`scripts/export_openapi.py` が `app.openapi()` を JSON にする。生成された TypeScript は手で編集しない。

依存は `uv add` / `uv add --dev`。`uv.lock` をコミットする。テスト用 HTTP クライアントは `httpx2`（Starlette の `TestClient` が要求する）。

## テスト

`create_app(settings)` は呼び出しごとに空のインメモリ store を作る。モジュール直下の `app` をテスト間で共有しない。時刻と ID に依存する service テストは、コンストラクタの `clock` と `ids` を差し替える。

テストは1関数1振る舞い、AAA（`# Arrange` / `# Act` / `# Assert` の区切りコメント）で書く。詳細はルートの `CLAUDE.md`。

## 設定

`backend/.env` は gitignore される。追加する変数は `APP_` + フィールド名（大文字）、`Settings`、`.env.example` の3点を同時に変える。CORS は JSON 配列かカンマ区切り。
