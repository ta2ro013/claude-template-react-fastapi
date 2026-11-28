# Claude Code 向け React + FastAPI テンプレート

個人用テンプレートである。アプリの原型を、あとから壊さずに直せる形で始める。新しい機能は、同梱の「メモ」機能と同じ層の切り方で足す。

回答とコミットメッセージ以外のコード・識別子・コマンドは英語。ユーザーへの説明は日本語でよい。

## ドキュメントとフェーズ

作業の前に `docs/status.md` を読む。実装するのは、今のフェーズが求める範囲だけである。

- `docs/product.md` と `docs/architecture.md` はゴールである。フェーズの途中の妥協は `docs/status.md` に書く。
- Phase 1 は、ローカルの Docker Compose で全機能が動くことである。ゴール文書にクラウド（例: Azure）と書いてあっても、`docs/roadmap.md` の Phase 1 の完了条件を満たす前に、クラウドの作業を始めない。
- 実装がゴール文書と食い違うときは、コードを先にずらさない。文書の更新を提案し、ユーザーの同意を得てから直す。変更の履歴は git に残す。

## ディレクトリ

```text
frontend/     React + TypeScript + Vite。画面と API クライアント
backend/      FastAPI。HTTP、ユースケース、保存先の境界
docs/         ゴールとフェーズ。product、architecture、roadmap、status
.claude/      権限、フック、コマンド、スキル、サブエージェント
```

`frontend` と `backend` は互いに import しない。契約は HTTP の JSON だけである。

## アーキテクチャ

```text
画面 (features/)
  -> 型付きクライアント (frontend/src/api/)
    -> /api  （開発時は Vite が backend:8000 へ中継）
      -> routes   HTTP の入出力だけ
        -> services  ユースケース。FastAPI も SQL も知らない
          -> repositories  保存の port と adapter
            -> domain  フレームワークに依存しない型
```

レイヤの規則:

- `routes` はリクエストの検証、service の呼び出し、ステータスコードへの変換だけを行う。分岐の本体や保存処理を書かない。
- `schemas` は API の入出力（Pydantic）。`domain` の型と混ぜない。
- `services` は `NoteRepository` のような Protocol に依存する。具象の DB クラスを new しない。
- 保存先を替えるときは `repositories` に adapter を足す。service と route は変えない。
- 画面コンポーネントは `fetch` しない。呼ぶのは `src/api/` だけ。データ取得の状態は feature の hook に置く。
- JSON は snake_case のまま扱う。フロントで camelCase に変換する層を足さない。型は `just gen-api` が `frontend/src/api/generated/schema.ts` に書く。このファイルは手で編集しない。

サンプルの保存先はプロセス内メモリである。再起動で消える。本番のデータが必要になったら、新しい repository 実装で差し替える。ルートから SQLite や外部 API を直接触らない。

## コマンド

リポジトリルートで実行する。

```bash
just setup            # 依存のインストールと lefthook（git hook）
just install          # uv sync、frontend とルートの npm install
just dev              # API :8000 と Vite :5173
just test             # pytest と vitest
just lint             # ruff、pyright、import-linter、biome、tsc
just format           # ruff format と biome format
just gen-api          # OpenAPI から frontend の型を生成
just check-api        # 生成型が schema と違うと失敗
just check            # lint + test + frontend build + check-api
just setup-browser   # Playwright 用 Chromium（初回だけ）
```

個別:

```bash
cd backend && uv run pytest
cd backend && uv run ruff check . && uv run ruff format --check .
cd backend && uv run uvicorn app.main:app --reload --port 8000
cd frontend && npm test
cd frontend && npm run dev
cd frontend && npm run build
```

依存の追加は `cd backend && uv add <pkg>`、開発専用は `uv add --dev <pkg>`。フロントは `cd frontend && npm install <pkg>`。ロックファイル（`uv.lock`、`package-lock.json`、ルートの `package-lock.json`）をコミットする。

## Git hook

| ファイル | 役割 |
| --- | --- |
| `lefthook.yml` | git の pre-commit と pre-push。`just setup` が `.git/hooks` に入れる |
| `.claude/hooks/` | Claude Code のツールフック。git hook ではない |

| hook | 対象 | 実行 |
| --- | --- | --- |
| pre-commit | staged の `backend/**/*.py` | `ruff check`、`ruff format --check`、`pyright`、`lint-imports` |
| pre-commit | staged の frontend（js/ts/css/json） | `biome check` |
| pre-push | リポジトリ全体 | `pytest` と `vitest`。省くときは `LEFTHOOK_EXCLUDE=tests git push` |

pre-commit は parallel。pytest と vitest は pre-commit に入れない。個人の上書きは `lefthook-local.yml`（git に入れない）。

## API の型

- backend の schema を変えたら `just gen-api`
- `openapi-typescript` はルートの devDependency。frontend は TypeScript 6、このパッケージの peer は TypeScript 5
- 生成物は `frontend/src/api/generated/schema.ts`。手で編集しない
- `frontend/src/api/types.ts` は生成型の別名だけ。形を直接書かない
- `frontend/src/api/generated/openapi.json` は中間ファイル。git に入れない
- CI は `just check-api`（再生成して `git diff --exit-code`）

## コーディング規約

- Python 3.12、Ruff（行幅 100）、Pyright（`typeCheckingMode = standard`）。型ヒントを付ける。`Any` は使わない。固定の文字列の集合は `StrEnum` にする。
- 設定は `app/core/config.py` の `Settings` だけが環境変数を読む。`os.environ` を散らさない。新しい変数は `APP_` プレフィックス、`backend/.env.example`、このファイルの説明を同時に更新する。
- エンドポイントは `/api` 配下。エラー本文は `{"detail": "..."}`。
- テストは `create_app()` でアプリを作り、メモリ上の状態をケース間で共有しない。service の単体テストと、HTTP のテストを両方書く。
- 1つのテスト関数は1つの振る舞いだけを検証する。作成と削除、JSON とカンマ区切り、のように目的が違う検証を同じ関数へまとめない。
- テストは AAA で書く。Python の区切りは次のコメント。TypeScript は `#` を `//` にする。Act と Assert も同じ形。
  ```text
  # --------
  # Arrange
  # --------
  ```
- TypeScript は strict。`any` を使わない。import は Vite の設定に合わせ拡張子付き（`./NoteForm.tsx`）。型だけの import は `import type`。整形と lint は Biome、型チェックは `tsc`。TypeScript は 6 系。
- UI の文字列は今は日本語。識別子は英語。
- 新しい画面は `frontend/src/features/<name>/` に置く。複数 feature で使う部品だけ `src/components/` に上げる。
- 依存を足す前に、標準ライブラリと既存の依存で足りないか確認する。足したら理由が分かる最小の差分にする。

## 完了の定義

機能や修正は、次が全部満たせるまで完了ではない。

1. 振る舞いのテストがある。正常系と、主な失敗（バリデーション、404 など）を含む。
2. API の schema を変えたら `just gen-api` を実行し、生成ファイルをコミットしている。生成ファイルは手で編集しない。
3. `just lint`（Ruff、Pyright、import-linter、Biome、tsc）と `just test` が通る。公開した画面やビルド成果物に影響する変更は `just build` も通る。
4. `.env` の実値をコミットしていない。新しい設定は `.env.example` のみを更新している。
5. 差分を自分で読み、レイヤを飛び越えていない。

テストが落ちたまま「あとで直す」にしない。

## やってはいけないこと

- ルートハンドラ、React コンポーネント、`main.py` にビジネスロジックを書く。
- `frontend` から `backend` のファイルを import する。逆も同じ。
- コンポーネントや hook 以外の場所に `fetch` を増やす。`src/api/client.ts` の `request` を経由する。
- 秘密やトークンをソースやログやチャットの貼り付けに含める。`.env` は読めない前提で、値はユーザーがローカルファイルへ書く。
- `git push --force`、`git reset --hard`、`git clean -f`、`sudo`、対象を限らない `rm -rf` を実行する。例外は `.playwright_mcp` と `/tmp` 配下の削除だけ。`/tmp/../etc` や `/tmpfoo` は含まない。
- サンプルのインメモリ実装を、説明なしに ORM や認証基盤へ広げない。必要なら repository の差し替えとして計画してから行う。
- 生成したコードを読まずに、無関係なファイルまで整形・改名して差分を膨らませる。
- 依頼されていないリファクタを、機能追加のコミットに混ぜる。

## 機能を足すとき

メモ（`notes`）を複製する。

1. `backend/app/domain` に型を置く。
2. `repositories` に Protocol と、当面のインメモリ実装を置く。
3. `services` にユースケースを書く。テストは HTTP なしで先に書く。
4. `schemas` と `routes` を足し、`app/api/router.py` に載せる。`tests` で HTTP を検証する。
5. `just gen-api` を実行する。`src/api/types.ts` には生成型の別名を足し、`src/api/<resource>.ts` を足す。`generated/` は手で編集しない。
6. `src/features/<resource>/` に hook と画面を置き、`App` から使う。
7. `just lint` と `just test` を実行する。画面の見た目や操作を変えたときは、下の Playwright MCP でも確認する。

スラッシュコマンド: `/plan-feature`、`/add-endpoint`、`/write-tests`、`/review`、`/product`、`/architecture`、`/roadmap`、`/status`。レビュー専用のサブエージェントは `code-reviewer`。

## サンプル API

| メソッド | パス | 説明 |
| --- | --- | --- |
| GET | `/api/health` | `{"status":"ok"}` |
| GET | `/api/notes` | 新しい順 |
| POST | `/api/notes` | 作成。title は空白不可、最大 200 文字 |
| GET | `/api/notes/{id}` | 取得 |
| PATCH | `/api/notes/{id}` | 渡した項目だけ更新 |
| DELETE | `/api/notes/{id}` | 204 |

開発時、ブラウザは `http://localhost:5173` を開き、`/api` は Vite が `API_PROXY_TARGET`（既定 `http://127.0.0.1:8000`）へ転送する。別オリジンを本番ビルドから呼ぶときだけ `frontend/.env.local` の `VITE_API_BASE_URL` を設定する。

## 画面の確認（Playwright MCP）

`.mcp.json` の `playwright` が `@playwright/mcp` を起動する。画面、フォーム、表示データを変えたあとは、Vitest に加えてこのブラウザで確認する。

1. 初回だけ `just setup-browser` を実行する。Chromium と、Linux で必要な OS ライブラリを入れる。すでに Chrome があるなら、`.mcp.json` の args に `--browser` と `chrome` を足してインストールを省ける。
2. `just dev` で API と Vite を起動する。
3. Playwright MCP で `http://127.0.0.1:5173` を開き、変えた操作を行う。コンソールエラーと、期待した表示を見る。
4. 自動保存のスクリーンショットは `.playwright_mcp/` に溜まる。git に入れない。溢れたらそのディレクトリだけ削除してよい。他のパスの `rm -rf` はフックが止める。
