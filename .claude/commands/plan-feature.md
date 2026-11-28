---
description: 機能追加の前に、レイヤとテスト方針を崩さない実装計画だけを書く。コードは変更しない。
argument-hint: "[追加したい機能]"
disable-model-invocation: true
---

ユーザーの依頼: $ARGUMENTS

コード、設定、依存関係は変更しない。計画だけを日本語で返す。

1. ルートと `frontend/CLAUDE.md`、`backend/CLAUDE.md` のレイヤ規則を読む。
2. 既存のメモ機能（backend の domain / repository / service / schema / route、frontend の `src/api` と `src/features/notes`）を確認し、同じ切り方で足せるかを判断する。
3. 次の見出しで計画を書く。
   - 目的と、今回やらないこと
   - 変更するファイル（新規と修正を分ける）
   - 各レイヤに置く処理。ルートや React コンポーネントにロジックを置かないこと
   - API のメソッド、パス、リクエスト、レスポンス、失敗時のステータス
   - frontend の型とクライアントをどう揃えるか
   - テスト（service、HTTP、画面）。正常系と主な失敗
   - 新しい環境変数や依存が必要なら、その理由と `.env.example` の更新
4. 保存先がインメモリのままで足りるか、repository の差し替えが必要かを明示する。差し替えが必要なら、service と route は変えない方針を書く。
5. 不明点は実装を始めずに質問を列挙する。質問がない場合は、その旨を書く。
