# アーキテクチャ

- この文書はゴールである
- 前提は `docs/product.md`
- フェーズの割り当ては `docs/roadmap.md`
- C4 のレベル4は書かない

## システムコンテキスト（C4 レベル1）

```mermaid
flowchart LR
  user["利用者"]
  app["この Web アプリ"]
  user -->|操作する| app
```

| 要素 | 種別 | 説明 |
| --- | --- | --- |
| 利用者 | 人 | 未記入 |
| この Web アプリ | ソフトウェア | ブラウザで操作する |

- 外部システムは、名前が分かるまで図に足さない

## コンテナ（C4 レベル2）

```mermaid
flowchart LR
  browser["ブラウザ"]
  web["frontend"]
  api["backend"]
  browser -->|画面| web
  web -->|/api| api
```

| service | 技術 | ポート |
| --- | --- | --- |
| frontend | React + TypeScript + Vite | 5173 |
| backend | Python 3.12 + FastAPI | 8000 |

- 表は `docker-compose.yml` の service だけを載せる
- 保存用の service は、このファイルに無い
- 保存先の製品名は、決まるまで未記入のままにする

## コンポーネント（C4 レベル3）

### frontend

```mermaid
flowchart LR
  ui["画面 features"]
  client["API クライアント"]
  ui -->|要求| client
```

| コンポーネント | 役割 |
| --- | --- |
| 画面 features | 画面とフォームを置く |
| API クライアント | `/api` への HTTP はここだけ |

### backend

```mermaid
flowchart TB
  routes["routes"]
  services["services"]
  repositories["repositories"]
  domain["domain"]
  routes --> services
  services --> repositories
  services --> domain
  repositories --> domain
```

| コンポーネント | 役割 |
| --- | --- |
| routes | HTTP の入出力だけを行う |
| services | ユースケースを実行する |
| repositories | 保存の port を置く |
| domain | フレームワークに依存しない型 |

## NFR の達成方法

| NFR ID | 目標 | 達成方法 |
| --- | --- | --- |
| NFR-01 | 未記入 | 未記入 |

- 目標は `docs/product.md` から写す
- この表で目標の数値を変えない
- 方法が未定なら `未記入` にする

## 技術の決定

| ID | 決定 | 理由 | 却下した案 |
| --- | --- | --- | --- |
| AD-01 | 画面は React + TypeScript + Vite | テンプレートの既定 | 未記入 |
| AD-02 | API は Python 3.12 と FastAPI | テンプレートの既定 | 未記入 |
| AD-03 | 保存は repository の port 越し | service を変えずに差し替える | route から保存先を直接触る |
| AD-04 | 先にローカルの Docker Compose | ローカル完了前はクラウドを使わない | ローカルを飛ばして載せる |

## デプロイ

### ローカル（Docker Compose）

```mermaid
flowchart LR
  host["開発マシン"]
  compose["Docker Compose"]
  web["frontend :5173"]
  api["backend :8000"]
  host --> compose
  compose --> web
  compose --> api
  web -->|/api を中継| api
```

| 項目 | 内容 |
| --- | --- |
| 定義ファイル | `docker-compose.yml` |
| 起動 | `docker compose up --build` |
| 画面 | http://localhost:5173 |
| API | http://localhost:8000 |
| 死活 | `GET /api/health` が `{"status":"ok"}` |
| ソースマウント | しない |
| 実行する中身 | イメージに入れたファイル |
| 日常の編集 | `just dev` |
| 完了判定の起動 | `docker compose up --build` |
| service | frontend と backend |
| frontend の中継 | `API_PROXY_TARGET=http://backend:8000` |
| backend の環境 | `APP_ENVIRONMENT=local` |
| CORS | `APP_CORS_ORIGINS=http://localhost:5173` |
| データ用 volume | 無い |

### 目標のクラウド

```mermaid
flowchart LR
  local["ローカルの Docker Compose"]
  cloud["目標のクラウド"]
  local -->|完了してから| cloud
```

| 項目 | 内容 |
| --- | --- |
| 順序 | ローカルの次 |
| 候補の例 | Azure |
| 採用 | 未決定 |
| サービス名 | 未記入 |
| リージョン | 未記入 |
| 着手してよいとき | ローカルの完了条件がすべて済み |
| 完了条件の一覧 | `docs/roadmap.md` の Phase 1 |

- ローカルの完了条件を満たす前に、クラウドのリソースを作らない
- サービス名が未記入の間は、クラウド用のファイルを足さない

## 変更履歴

| 日付 | 変更 |
| --- | --- |
| 2026-11-28 | テンプレートから初版を置いた |
