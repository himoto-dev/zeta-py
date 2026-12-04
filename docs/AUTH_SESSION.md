# セッション維持の設計（実測）

最終更新: 2026-12-05

---

## 1. 3つの罠（すべて実測で確認）

| # | 罠 | 症状 | 対策 |
|---|---|---|---|
| 1 | Body が **フラット**（`{"data":...}` で包まない） | `400 Failed to read HTTP message` | `data=body` で送る |
| 2 | リクエストに **`Authorization` を付ける** | `401 AUTH_EXPIRED` | `send_auth=False` |
| 3 | **`deviceId` がログイン時と違う** | `401 AUTH_EXPIRED` | JWT の `did` クレームを復元 |

3番目が最も分かりにくい。アクセストークン（JWT）のペイロードに端末IDが入っている:

```json
{ "uid": "...", "did": "a32f8afa-5578-4eb6-8417-8cf0efb8dd3e",
  "ano": false, "cty": "JAPANESE", "tz": "Asia/Tokyo", "exp": 1796400428 }
```

`did` とリフレッシュ要求の `deviceId` が一致しないと更新できない。
`AuthManager.load_tokens()` が JWT から `did` を自動復元する。

---

## 2. リフレッシュトークンの所有権

**単回使用（ローテーション）** かつ **1ログインにつき1本**。

```
ログインA ─ access_A / refresh_A
ログインB ─ access_B / refresh_B     ← 別ログインなら独立。干渉しない
```

問題になるのは **同じ refresh トークンを2箇所で使う**ケース:

```
ブラウザの Cookie から refresh を読んで Python で更新
   → ブラウザ側の refresh が無効化される（次回ブラウザがログアウト）
```

### 推奨: ライブラリ専用プロファイル

```bash
python -m zetapy.login --profile ./profile_lib --out ./tokens_lib.json
```

- 専用プロファイルで**一度だけ**ログイン
- 以降のローテーションはライブラリが所有し、`save_to` で永続化
- 人のブラウザ側は触らないので壊れない

---

## 3. 検証ログ

```
exp remaining: 3502
me: Tester1
--- 壊れたトークンで 401 を起こし、自前リフレッシュを検証 ---
recovered: Tester1
new access: True
refresh rotated: True
persisted: True
new exp remaining: 3601
```

- アクセストークン有効期限: **約 3600 秒（1時間）**
- 401 → 自動リフレッシュ → 新トークン → JSON 永続化 まで一巡を確認
