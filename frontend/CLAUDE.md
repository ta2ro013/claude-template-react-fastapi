# frontend

React + TypeScript + Vite。全体規則はルートの `CLAUDE.md`。

## 置き場所

| パス                          | 役割                                          |
| ----------------------------- | --------------------------------------------- |
| `src/api/client.ts`           | `fetch` の唯一の出入り口。`ApiError` を投げる |
| `src/api/*.ts`                | リソースごとの関数。パスは `/api/...`         |
| `src/api/generated/schema.ts` | `just gen-api` の出力。手で編集しない         |
| `src/api/types.ts`            | 生成型の別名だけ。形を直接書かない            |
| `src/features/<name>/`        | 画面、フォーム、その feature の hook          |
| `src/components/`             | 2つ以上の feature で使う表示部品だけ          |

コンポーネントに `fetch` を書かない。hook は `src/api` の関数だけを呼ぶ。

HTTP は `src/api/**` だけ。Biome がそれ以外を失敗させる。

| ルール                      | 禁止                                                                                                  | 許可         |
| --------------------------- | ----------------------------------------------------------------------------------------------------- | ------------ |
| `style/noRestrictedGlobals` | `fetch`、`XMLHttpRequest`                                                                             | `src/api/**` |
| `style/noRestrictedImports` | axios、openapi-fetch、node-fetch、cross-fetch、ky、got、superagent、undici、`node:http`、`node:https` | `src/api/**` |

backend の schema を変えたら、リポジトリルートで `just gen-api`。生成ファイルは手で編集しない。

## 開発サーバ

`npm run dev` はポート 5173。`/api` は `vite.config.ts` が `API_PROXY_TARGET`（既定 `http://127.0.0.1:8000`）へ中継する。ブラウザに API のオリジンを書かない。本番ビルドで別ホストを呼ぶときだけ `VITE_API_BASE_URL` を使う。

## コマンド

```bash
npm run dev
npm test
npm run lint       # biome check
npm run format     # biome check --write
npm run typecheck  # tsc
npm run build
```

API 型の生成はリポジトリルートの `just gen-api`。`openapi-typescript` はルートの devDependency（frontend は TypeScript 6、peer は TypeScript 5）。

## 規約

- 整形と lint は Biome。型チェックは `tsc`。TypeScript は 6 系。
- `strict` と `noUncheckedIndexedAccess`。`any` は禁止。
- 相対 import は拡張子付き。型は `import type`。
- テストは Vitest + Testing Library。1関数1振る舞い。AAA の区切りは `// Arrange`、`// Act`、`// Assert`。ユーザーが見る文言と操作を検証し、コンポーネントの内部 state は直接触らない。
- スタイルは `src/index.css` の素の CSS。見た目のための依存を、依頼なしに足さない。
- 画面の見た目や操作を変えたあとは、ルートの Playwright MCP で `http://127.0.0.1:5173` を確認する。初回は `just setup-browser`。
