# PUT /v1/rooms/:roomId/messages/generating-message の正体

結論: **アプリ/Web のどちらも送っていない内部用ルート**（推定）。

---

## 1. 実測した挙動

| リクエスト | 応答 |
|---|---|
| PUT + ボディ無し | 400 No request body |
| PUT + text/plain | 415 UNSUPPORTED_MEDIA_TYPE |
| PUT + application/x-www-form-urlencoded | 415 |
| PUT + application/octet-stream | 415 |
| PUT + application/json の空オブジェクト | 400 Failed to read HTTP message |
| PUT + JSON（10種の型を試行） | すべて 400 Failed to read HTTP message |
| GET / POST / DELETE | 405 METHOD_NOT_ALLOWED（PUT のみ） |
| 未認証 | 401 UNAUTHORIZED |

- **JSON は受理される**（415 にならない）が、**DTO の型が一致しない**
- 試した型: content / content{type,text} / contents[...] / message{...} /
  {type,text} / messageType / contentType / DICE・CYOA・INFO_BOX / 空 JSON

## 2. なぜ「内部用」と判断するか

| 証拠 | 結果 |
|---|---|
| RN バンドル内 generating-message の出現 | **1件のみ**（TEMP_MESSAGE_ID 定数） |
| RN の updateMessageApi 参照 | **2件のみ**（定義箇所）＝ 未使用 |
| Web バンドル内 generating-message | **0件** |
| Web バンドルの message 系 API 定義 | **0件**（ゲスト取得分） |

つまり **どのクライアントもこの PUT を呼んでいない**。
TEMP_MESSAGE_ID は「生成中メッセージのローカル ID」としてのみ使われ、
サーバへは送られない。

## 3. 実務上の扱い

- 送信は POST /v1/rooms/:roomId/messages/stream（SSE）を使う
- この PUT は追わない（サーバ内部 or 将来用）

## 4. 参考: メッセージ系ルート全体

| Method | Path | Status | 意味 |
|---|---|---|---|
| POST | /messages/stream | 200 | 送信（SSE） |
| POST | /messages | 405 | ルート無し |
| GET | /messages | 200 | 一覧 |
| PUT | /messages/:messageId | 401 | 存在（認証必須） |
| PUT | /messages/generating-message | 400 | 存在（型不一致） |
| DELETE | /room-messages | 200 | 一括削除 |
