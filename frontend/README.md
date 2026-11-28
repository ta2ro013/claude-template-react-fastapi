# frontend

React + TypeScript + Vite の画面です。セットアップ、アーキテクチャ、Claude Code の使い方はリポジトリ直下の [README.md](../README.md) を見てください。

```bash
npm install
npm run dev    # http://localhost:5173  /api は :8000 へ中継
npm test
npm run lint
```

API の型は `src/api/generated/schema.ts`（ルートで `just gen-api`）。手で編集しない。`fetch` は `src/api` だけ。
