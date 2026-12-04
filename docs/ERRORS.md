# エラーコード体系（APK から全量抽出）

生成: `tools/gen_error_codes.py` / データ: `zetapy/error_codes.py`

| 指標 | 値 |
|---|---|
| 総コード数 | **2,343** |
| 制限・課金系（`LIMIT/EXCEED/QUOTA/EXHAUSTED/INSUFFICIENT/REQUIRED`） | **88** |

## 使い方

```python
from zetapy.error_codes import ERROR_CODES, LIMIT_CODES, is_known

is_known("WEB_LIMIT_EXCEEDED")        # True
"ROOM_MESSAGE_LIMIT" in LIMIT_CODES   # False（存在しない）
```

## 重要なカテゴリ

### Web 固有の制限

| コード | 意味 |
|---|---|
| `WEB_LIMIT_EXCEEDED` | **Web 版のチャット上限**。アプリ or zeta pass で解除 |
| `ANONYMOUS_LIMIT_EXCEEDED` | 匿名ユーザーの上限 |
| `ANONYMOUS_NOT_ALLOWED` | 匿名では不可 |

対応する UI 文言（APK 内）:

- `Enjoy unlimited chats in the app!`
- `Continue chatting with zeta pass or in the app.`
- `zeta runs on ad revenue. To keep using the service, allow ads or subscribe to zeta pass in the app.`
- `... is only available in the app 🥲`

### ダイス / 広告プルーフ

| コード | 意味 |
|---|---|
| `DICE_ROLL_NOT_REQUESTED` | ロール要求がない |
| `DICE_ROLL_NOT_ROLLED` | 未ロール |
| `DICE_ROLL_RESULT_STALE` | 結果が古い |
| `DICE_REROLL_NOT_ALLOWED` | リロール不可 |
| `DICE_REROLL_PURCHASE_REQUIRED` | **購入が必要** |
| `DICE_REWARD_AD_REROLL_EXHAUSTED` | 広告リロールの上限 |
| `DICE_REWARD_AD_PROOF_REUSED` | **広告プルーフの使い回し** |
| `DICE_REROLL_PROOF_CONFLICT` | プルーフ衝突 |

### 課金

| コード | 意味 |
|---|---|
| `NOT_ENOUGH_COIN` / `NOT_ENOUGH_COIN_FOR_CUSTOM_REGEN` | コイン不足 |
| `AUTO_PAYMENT_INSUFFICIENT_BALANCE` | 自動課金の残高不足 |
| `ZETA_PASS_INSUFFICIENT_BALANCE` | パス残高不足 |
| `PRICE_CHANGE_ACK_REQUIRED` | 価格変更の同意が必要 |
| `AUTO_PAYMENT_BILLING_TERMS_REQUIRED` | 課金規約の同意が必要 |
| `CASE_PURCHASE_REQUIRED` | 購入が必要 |

### 上限系

| コード | 意味 |
|---|---|
| `SAVE_ROOM_LIMIT_EXCEEDED` | 保存ルーム上限 |
| `PIN_ROOM_LIMIT_EXCEEDED` | ピン留め上限 |
| `BOOKMARK_LIMIT_EXCEEDED` | ブックマーク上限 |
| `MESSAGE_DELETE_LIMIT_EXCEEDED` | メッセージ削除上限 |
| `RECOMMEND_MESSAGE_QUOTA_EXHAUSTED` | レコメンドメッセージ枠切れ |
| `RECOMMEND_MESSAGE_REGEN_LIMIT_EXCEEDED` | 再生成の上限 |
| `REGEN_CANDIDATE_LIMIT_EXCEEDED` | 候補再生成の上限 |
| `PLUGIN_LIMIT_EXCEEDED` / `PLUGIN_STORE_LIMIT_EXCEEDED` | プラグイン上限 |
| `LOREBOOK_MAX_ITEMS_EXCEEDED` / `LOREBOOK_MAX_LOREBOOKS_EXCEEDED` | 世界観設定の上限 |
| `FEED_POST_DRAFT_LIMIT_EXCEEDED` | 下書き上限 |
| `NEW_TOPIC_QUOTA_EXHAUSTED` | 新規トピック枠切れ |

### 認証・状態

| コード | 意味 |
|---|---|
| `AUTH_EXPIRED` | セッション失効（refresh 失敗時） |
| `SIGN_IN_REQUIRED` | ログイン要求 |
| `CHAT_PENALTY_SUSPENDED` | 違反による停止 |
| `APP_UPDATE_REQUIRED` | アプリ更新要求 |
| `SERVICE_MAINTENANCE` | メンテナンス |

> 全 2,343 件は `zetapy/error_codes.py` を参照。
