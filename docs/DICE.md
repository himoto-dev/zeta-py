# ダイス（Dice）機能

## 概要

ダイスは**専用 API を持たない**。チャットのコンテンツ型の一つとして
ストリームに埋め込まれ、選択は `ChatSendOptionRequest` で送る。

## コンテンツ型（7種）

`TEXT` / `CYOA` / `INFO_BOX` / `PLUGIN` / `IMAGE` / `VOICE` / **`DICE`**

APK の文字列テーブルに `DICE`（値）と `DiceRoll`（型）が存在。
UI 側は `RenderedLayoutSectionApiDtoDiceRoll` で描画する。

## ライフサイクル（エラーコードから逆算）

```
DICE_ROLL_NOT_REQUESTED      ロール要求が無い
        ↓ 要求
DICE_ROLL_NOT_ROLLED         まだ振っていない
        ↓ 振る
DICE_ROLL_RESULT_STALE       結果が古い（時間切れ）
        ↓ リロール
DICE_REROLL_NOT_ALLOWED      この状況ではリロール不可
DICE_REROLL_PURCHASE_REQUIRED   購入が必要
DICE_REWARD_AD_REROLL_EXHAUSTED 広告リロールの上限
DICE_REWARD_AD_PROOF_REUSED     広告プルーフの使い回し
DICE_REROLL_PROOF_CONFLICT      プルーフ衝突
```

## 課金・広告プルーフ

- **リロールは「購入」か「広告視聴の証明」が必要**（サーバ側で検証）
- `DICE_REWARD_AD_PROOF_REUSED` は「同じ広告プルーフを再利用した」ことを検知する
  → プルーフは**サーバが発行・検証する単回トークン**
- `DICE_REROLL_PROOF_CONFLICT` は複数要求の競合

**したがって広告プルーフの偽造・再利用はサーバ側で拒否される。**
本ライブラリはこの経路を実装していない（設計上、正規の広告 SDK が必要）。

## 表示文字列（APK 内）

- `Dice appear only at major turning points or moments of crisis`
- `At key moments, players roll the dice themselves. The outcome decides their fate!`
- `Roll the dice yourself, with the same presentation as in actual play.`
- `Start Dice Plot` / `Dice Events` / `Dice Theme`

## 関連する DTO

| DTO | フィールド |
|---|---|
| `RenderedLayoutSectionApiDtoDiceRoll` | `plots` |
| `DiceThemeApiDto` | – |
| `DiceThemeListResponse` | `items` |
| `ChatStreamApiDtoChatOptionCompleteApiDto` | `replyOption` |
| `ChatSendOptionRequest` / `...TextRequest` | – |
