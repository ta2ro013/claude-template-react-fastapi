# frontend

React + TypeScript + Vite。全体規則はルートの `CLAUDE.md`。

## 置き場所

| パス                   | 役割                                          |
| ---------------------- | --------------------------------------------- |
| `src/api/client.ts`    | `fetch` の唯一の出入り口。`ApiError` を投げる |
| `src/api/*.ts`         | リソースごとの関数。パスは `/api/...`         |
| `src/api/types.ts`     | backend schema と同じ JSON 形。snake_case     |
| `src/features/<name>/` | 画面、フォーム、その feature の hook          |
| `src/components/`      | 2つ以上の feature で使う表示部品だけ          |

コンポーネントに `fetch` を書かない。hook は `src/api` の関数だけを呼ぶ。

## 開発サーバ

`npm run dev` はポート 5173。`/api` は `vite.config.ts` が `API_PROXY_TARGET`（既定 `http://127.0.0.1:8000`）へ中継する。ブラウザに API のオリジンを書かない。本番ビルドで別ホストを呼ぶときだけ `VITE_API_BASE_URL` を使う。

## コマンド

```bash
npm run dev
npm test
npm run lint
npm run format
npm run typecheck
npm run build
```

## 規約

- TypeScript は 6 系。7 へ上げると typescript-eslint が動かない。
- `strict` と `noUncheckedIndexedAccess`。`any` は禁止。
- 相対 import は拡張子付き。型は `import type`。
- テストは Vitest + Testing Library。ユーザーが見る文言と操作を検証し、コンポーネントの内部 state は直接触らない。
- スタイルは `src/index.css` の素の CSS。見た目のための依存を、依頼なしに足さない。
