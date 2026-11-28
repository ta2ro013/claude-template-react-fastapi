---
description: 質問で docs/product.md を埋める。達成方法とフェーズは書かない。
argument-hint: "[任意: 埋めたい項目]"
disable-model-invocation: true
---

ユーザーの依頼: $ARGUMENTS

`.claude/skills/product/SKILL.md` を読み、その手順と `.claude/skills/product/references/template.md` だけに従って `docs/product.md` を書くか更新する。

- 事実が足りなければ、書く前に質問する
- ユーザーが言っていない事実は書かない。不明は `未記入` のままにする
- NFR には目標の数値と測る条件だけを書く。達成方法は `docs/architecture.md` に置く
- フェーズは書かない。フェーズは `docs/roadmap.md` に置く
