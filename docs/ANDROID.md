# Android 版 API（実測に基づく）

対象: `com.scatterlab.messenger` 3.53.23 / 検証日 2026-12-04

Web 版と同じ `https://api.zeta-ai.io` を使うが、**ヘッダと端末ID が異なる**。

---

## 1. ヘッダ

```
X-Client-Type:           app
X-Device-Type:           android
X-Client-Version:        3.53.23        (web は 3.53.64)
X-Client-Native-Version: 3.53.23
X-User-Language:         JAPANESE
X-Sticky:                <deviceUniqueId>    ← 端末識別子。固定必須
Authorization:          Bearer <accessToken>
```

`X-Sticky` はアプリ内の永続ストア `deviceUniqueId` がそのまま使われる。
毎回ランダムにすると端末が毎回変わるので、**保存して使い回す**こと
（`AndroidClient.persist()` が `tokens.json` に `device_id` を書き出す）。

---

## 2. 認証

```
POST /v1/auth/tokens
{ "deviceId": "<X-Stickyと同じ値>", "type": "external", "externalToken": "<provider token>" }
```

- `externalToken` は Kakao / LINE / Google / Apple の SDK が返すトークン
- **Body はフラット**（`{"data": ...}` で包まない）
- **`Authorization` を付けてはいけない**（失効トークンを添えると `401 AUTH_EXPIRED`）
- リフレッシュは `{"deviceId", "type":"refresh", "refreshToken"}`。**単回使用**

実測: **Web で発行したアクセストークンでも、app ヘッダのまま全 API が通る**。

---

## 3. チャット送信（共通）

```
POST /v1/rooms/:roomId/messages/stream
Accept: text/event-stream
{"type": "TEXT", "text": "..."}
```

app ヘッダでも **200 / text/event-stream** を確認済み。イベントは web と同じ
（`IN_PROGRESS` の `chunkMessage.contents` は累積、最後に `CHAT_COMPLETE`）。

### メッセージ系ルートの実測表

| Method | Path | Status | 意味 |
|---|---|---|---|
| POST | `/v1/rooms/:roomId/messages/stream` | **200** | 送信（SSE）。これが正 |
| POST | `/v1/rooms/:roomId/messages` | 405 | ルート無し（GET のみ） |
| PUT | `/v1/rooms/:roomId/messages/:messageId` | 401 | 存在（認証必須） |
| PUT | `/v1/rooms/:roomId/messages/generating-message` | 400 | 存在（ボディ形式が別） |
| POST | `/v1/rooms/:roomId/messages/generate` | 405 | ルート無し |
| POST | `/v1/rooms/:roomId/chat` | 404 | ルート無し |

> `generating-message` は APK 内の `TEMP_MESSAGE_ID = "generating-message"` と一致する。
> ボディ形式は未特定（6パターン試して全て 400）。通常は `/stream` を使えばよい。

---

## 4. web / app の差異（実測）

| 検証 | 結果 |
|---|---|
| `/v1/recommended-messages/quota` | web / app / app(X-Sticky無し) すべて **50/50** |
| `/v2/creator-assistant/quota` | すべて 各 **5/5**（resetInSeconds 約 37,790） |
| フィーチャーフラグ 144 件 | **差分 0** |
| GET 45 本スイープ | **43 本完全一致**、差分 2 本 |
| `/v1/banners` | app が **2件多い**（アプリ限定プロモ枠） |
| `/v1/discovery-tab` | `requestId` 以外は同一 |

**結論: クライアント種別で機能制限は変わらない。** 制限はアカウント / プラン単位。

---

## 5. 使い方

```python
import asyncio
from zetapy import AndroidClient

async def main():
    async with AndroidClient(language="ja") as a:
        a.auth.load_tokens_file("tokens.json")   # device_id も復元
        print(a.device_id)                       # X-Sticky

        text = await a.ask(ROOM_ID, "こんばんは")
        print(text)

        a.persist("tokens.json")                 # device_id を保存

asyncio.run(main())
```

ストリームを自分で処理したい場合:

```python
from zetapy import ChatAssembly

asm = ChatAssembly()
async for ev in a.chat(ROOM_ID, "こんばんは", assembly=asm):
    print(ev.kind, len(asm.text))
```
