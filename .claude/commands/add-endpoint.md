---
description: メモ機能と同じ層で、API と画面とテストを端から端まで追加する。
argument-hint: "[リソース名と操作。例: tasks の一覧と作成]"
disable-model-invocation: true
---

ユーザーの依頼: $ARGUMENTS

メモ機能を見本に、次の順で端から端まで実装する。説明は日本語、識別子とコードは英語。

1. 依頼が曖昧なら、実装前に短い確認を返す。確認が要らなければそのまま進む。
2. backend:
   - `app/domain` に型を置く
   - `app/repositories` に Protocol と、当面はインメモリ adapter を置く
   - `app/services` にユースケースを書く。FastAPI を import しない
   - `app/schemas` と `app/api/routes` を足し、`app/api/router.py` に載せる。プレフィックスは `/api`
   - 見つからない場合はドメイン例外を `app/api/errors.py` で 404 にする
3. `tests/` に service の単体テストと HTTP テストを追加する。正常系、バリデーション失敗、404 を含める。`create_app()` を使い、状態をテスト間で共有しない。1関数は1つの振る舞いだけにし、AAA の区切りコメントを付ける。
4. frontend:
   - リポジトリルートで `just gen-api` を実行する。`src/api/generated/` は手で編集しない
   - `src/api/types.ts` には生成型の別名だけを足す。形を直接書かない
   - `src/api/<resource>.ts` から `request` だけを使って呼ぶ。`fetch` と HTTP クライアントの import は `src/api` だけ
   - `src/features/<resource>/` に hook と画面を置き、コンポーネントから `fetch` しない
   - 既存の画面から到達できるようにする
   - Testing Library で、ユーザーが見る操作をテストする
5. 環境変数を足すなら `Settings` または `import.meta.env` と、対応する `.env.example` だけを更新する。`.env` は読まない。
6. `just lint`、`just check-api`、追加したテストを実行する。失敗したら直してから終える。
7. 最後に、変更したパス、API、テスト結果を短くまとめる。依頼外のリファクタは混ぜない。
