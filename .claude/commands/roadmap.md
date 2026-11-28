---
description: docs/roadmap.md のフェーズと FR/NFR の対応を更新する。
argument-hint: "[任意: 更新したいフェーズ]"
disable-model-invocation: true
---

ユーザーの依頼: $ARGUMENTS

`.claude/skills/roadmap/SKILL.md` を読み、その手順と `.claude/skills/roadmap/references/roadmap.md` に従って `docs/roadmap.md` だけを更新する。

- Phase 1 は、Docker Compose で全機能が動くこと。クラウドは使わない
- Phase 1 の完了条件がすべて `[x]` になるまで、Phase 2 を開始したことにしない
- ユーザーが言っていない URL やサービス名は書かない
