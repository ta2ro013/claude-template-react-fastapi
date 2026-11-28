---
description: docs/product.md を読んでから docs/architecture.md を更新する。
argument-hint: "[任意: 更新したい点]"
disable-model-invocation: true
---

ユーザーの依頼: $ARGUMENTS

1. `docs/product.md` を読む。未記入の項目を、推測で architecture に埋めない。
2. `.claude/skills/architecture/SKILL.md` を読み、その手順と `.claude/skills/architecture/references/template.md` に従う。
3. 書く先は `docs/architecture.md`。
4. 図は C4 のレベル1から3。レベル4は書かない。
5. デプロイはローカルの Docker Compose を先に書き、目標のクラウドはその次に書く。
6. 文書には、ローカルの次の目標としてクラウドを書く。リソースと設定ファイルは、Phase 1 の完了前に足さない。
