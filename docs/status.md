# 現状

| 項目 | 内容 |
| --- | --- |
| 現在のフェーズ | Phase 1 ローカル |
| 更新日 | 2026-11-28 |

## 完了条件

- 対象は Phase 1

- [ ] `docker compose up --build` で起動する
- [ ] http://localhost:5173 が開く
- [ ] http://localhost:8000/api/health が `{"status":"ok"}` を返す
- [ ] `docs/product.md` の各 FR を、この Compose 上で実行できる
- [ ] クラウドのリソースを追加していない
- [ ] クラウド用の設定ファイルを追加していない

## 今は妥協していること

- 保存はプロセス内メモリ
- 再起動でデータが消える

## 次にやること

- `/product` で `docs/product.md` の未記入を埋める
