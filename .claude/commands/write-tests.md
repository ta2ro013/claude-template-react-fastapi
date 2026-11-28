---
description: 指定した変更かファイルに、振る舞いのテストを足して実行する。
argument-hint: "[対象の機能またはファイル]"
disable-model-invocation: true
---

ユーザーの依頼: $ARGUMENTS

対象が空なら、未コミットの差分を対象にする。説明は日本語、テストコードは英語。

1. 対象の実装と、既存の `backend/tests`、`frontend/src/**/*.test.ts(x)` の書き方を読む。
2. 実装の詳細（private 関数の呼び出し順）ではなく、外から観測できる振る舞いをテストする。
   - backend の service: 成功、境界、見つからない場合。時刻や ID はコンストラクタ引数で固定する
   - backend の HTTP: `TestClient` と `create_app()`。ステータスコードと JSON
   - frontend: Testing Library で表示と操作。`fetch` は API モジュールを mock する
3. 1つのテスト関数は1つの振る舞いだけにする。一覧の空、作成、更新、削除、バリデーション失敗は別関数にする。
4. すべてのテストを AAA で書く。区切りコメントは次の形。TypeScript では `#` を `//` にし、Act と Assert も同じ見出しにする。
   ```text
   # --------
   # Arrange
   # --------
   ```
5. 足りないテストだけを足す。本番コードは、テストを書くためにバグが見えたときだけ直す。
6. 追加したテストを実行する。backend は `cd backend && uv run pytest`、frontend は `cd frontend && npm test`。失敗したら原因を直して再実行する。
7. 追加したケースと実行結果を短く報告する。
