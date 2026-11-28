# Claude Code 向け React + FastAPI テンプレート

Claude Code（Anthropic の CLI コーディングエージェント）と一緒にアプリを始めるための GitHub テンプレートです。特定の組織や業務のコードは入っていません。画面は React（TypeScript、Vite）、API は FastAPI です。

最初から層を分けてあり、あとから整理するときの土台にします。同梱の「メモ」は、その切り方の見本です。データはプロセス内メモリにあり、API を止めると消えます。

このリポジトリで **Use this template** を出すには、GitHub の Settings → General → **Template repository** を一度有効にします。

## 新しいリポジトリの作り方

1. このリポジトリの **Use this template** → **Create a new repository** を選ぶ。
2. 作ったリポジトリを clone する。
3. 下の「初回セットアップ」を実行する。
4. プロジェクトのルートで `claude` を起動する。`CLAUDE.md` がルールとして読み込まれます。

## 初回セットアップ

必要です: Node.js 22 以上、Python 3.12、[uv](https://docs.astral.sh/uv/)、[just](https://just.systems/)、Git。

```bash
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env.local
just install
just dev
```

- 画面: http://localhost:5173
- API: http://localhost:8000/api/health
- API ドキュメント: http://localhost:8000/docs

`just dev` は API と Vite を同時に起動します。ブラウザは Vite だけを見ます。`/api` への通信は Vite が `127.0.0.1:8000` へ中継します。フロントの `.env.local` は、通常そのままで動きます。

よく使うコマンド:

```bash
just test     # pytest と vitest
just lint     # ruff、pyright、biome、tsc
just check    # lint、test、frontend の本番ビルド
just format
just setup-browser   # Playwright MCP 用の Chromium。初回だけ
```

Docker で両方を起動する場合（ソースのマウントはしません。普段の開発は `just dev` です）:

```bash
docker compose up --build
```

## Claude Code での作業

| 場所 | 役割 |
| --- | --- |
| `CLAUDE.md` | アーキテクチャ、コマンド、完了の定義、禁止事項。日本語 |
| `frontend/CLAUDE.md`、`backend/CLAUDE.md` | そのディレクトリでの補足 |
| `.mcp.json` | Playwright MCP。画面変更のあとにブラウザで確認する |
| `.claude/settings.json` | 開発コマンドの許可、破壊的コマンドと `.env` 読み取りの拒否、編集後のフォーマット |
| `.claude/commands/` | スラッシュコマンド |
| `.claude/agents/code-reviewer.md` | 差分を読むだけのレビュアー |

スラッシュコマンド:

- `/plan-feature` … 実装前の計画。ファイルは変更しない
- `/add-endpoint` … メモと同じ層で、API と画面とテストを足す
- `/write-tests` … 振る舞いのテストを足して実行する
- `/review` … 差分のレビュー。ファイルは変更しない

完了の定義は「テストがあること」と「`just lint` と `just test` が通ること」です。画面を変えたときは、Playwright MCP で `http://127.0.0.1:5173` を開いて操作も確認します。初回だけ `just setup-browser` で Chromium を入れます。撮影したファイルは `.playwright_mcp/` に残り、git には入りません。このディレクトリは削除して構いません。

秘密は `.env` にだけ書き、example ファイルには書きません。Claude Code はその `.env` を読めない設定です。

個人用の権限の上書きは `.claude/settings.local.json` に書きます。このファイルは git に入りません。

## アーキテクチャ

```mermaid
flowchart LR
  browser[ブラウザ]
  ui[React features]
  client[型付き API クライアント]
  proxy[Vite の /api 中継]
  routes[FastAPI routes]
  services[services]
  repo[repositories]
  store[インメモリ実装]

  browser --> ui
  ui --> client
  client --> proxy
  proxy --> routes
  routes --> services
  services --> repo
  repo --> store
```

JSON は snake_case のままです。画面は `frontend/src/api` 以外から `fetch` しません。API の route は入出力だけを担当し、ユースケースは service、保存は repository です。データベースへ替えるときは repository の実装を足します。

見本の API:

| メソッド | パス | 内容 |
| --- | --- | --- |
| GET | `/api/health` | 死活 |
| GET, POST | `/api/notes` | 一覧と作成 |
| GET, PATCH, DELETE | `/api/notes/{id}` | 取得、更新、削除 |

## レイアウト

```text
CLAUDE.md
justfile
.mcp.json                Playwright MCP
docker-compose.yml
.github/workflows/ci.yml
.claude/
  settings.json
  commands/          plan-feature, add-endpoint, review, write-tests
  agents/            code-reviewer
  hooks/             危険なコマンドの拒否、編集後のフォーマット
frontend/            Vite, Biome, Vitest
backend/             uv, Ruff, Pyright, pytest, pydantic-settings
```

ライセンスは、このテンプレートから作ったリポジトリ側で決めてください。
