# zeta-py

[Zeta](https://zeta-ai.io)（`com.scatterlab.messenger`）の HTTP API を Python から扱うための非公式クライアント。

APK（Hermes バイトコード）の静的解析と、実通信の捕捉によって復元した仕様に基づいて実装している。
**397 エンドポイント / 3,063 DTO / チャット SSE ストリーム** に対応。

```python
import asyncio
from zetapy import ZetaClient, ChatAssembly

async def main():
    async with ZetaClient(language="ja", profile="web") as z:
        z.transport.set_access_token(ACCESS_TOKEN)

        asm = ChatAssembly()
        async for ev in z.rooms.send(ROOM_ID, "おはよう", assembly=asm):
            print(ev.kind, len(asm.text))
        print(asm.text)

asyncio.run(main())
```

---

## インストール

```bash
pip install httpx pydantic
git clone https://github.com/himoto-dev/zeta-py.git
cd zeta-py
```

（PyPI 未公開。`PYTHONPATH` を通すか `pip install -e .` で使用）

---

## 何ができるか

| 機能 | 状態 |
|---|---|
| REST API 全 397 件の呼び出し | ✅ カタログ駆動（`client.call("listRoomsApi", ...)`） |
| 認証（external / refresh / internal / anonymous） | ✅ |
| ログイン済みブラウザプロファイルからトークン取得 | ✅ `load_tokens_from_profile` |
| ルーム・メッセージ一覧・プロフィール・作品検索 | ✅ 型付きラッパあり |
| チャット生成（SSE ストリーム） | ✅ 実測で検証済み |
| DTO モデル（pydantic） | ✅ 3,063 クラス（自動生成） |
| 画像アップロード（multipart） | ✅ トランスポート対応 |
| ダイス・課金など広告プルーフが必要な機能 | ❌ 未対応（サーバ側検証あり） |

---

## 構成

```
zetapy/
  config.py            # ベースURL・プロファイル（android/web）・バージョン
  transport.py         # httpx + 共通ヘッダ + qs 直列化 + 401 リフレッシュ
  qs.py                # qs(allowDots, arrayFormat=comma) 互換
  auth.py              # ログイン / サインアップ / トークン更新
  client.py            # ZetaClient（call() / users / rooms / plots）
  endpoints.py         # 397 エンドポイント定義（自動生成）
  models.py            # 主要モデル（手書き）
  models_generated.py  # 3,063 DTO（自動生成）
  android.py           # AndroidClient（app ヘッダ + X-Sticky 固定）
  browser.py           # ログイン済みプロファイルからトークン抽出（Playwright）
  stream.py            # SSE パーサ + ChatAssembly
  chat.py              # メッセージ送信
  api.py               # 型付き API グループ
  errors.py
tools/
  gen_endpoints.py     # api_catalog.tsv -> endpoints.py
  gen_models.py        # dto_fields.tsv  -> models_generated.py
  smoke_test.py        # ネットワーク不要の自己検査
  test_transport.py    # qs / パス置換のテスト
  test_stream.py       # SSE 累積セマンティクスのテスト
  test_android.py      # Android ヘッダ / ルート表のテスト
```

---

## Android 版 API

Android アプリも **同じ `https://api.zeta-ai.io`** を使う。違いはヘッダと端末IDだけ。

```python
from zetapy import AndroidClient

async with AndroidClient(language="ja") as a:
    a.auth.load_tokens_file("tokens.json")   # device_id も復元される
    print(a.device_id)                       # X-Sticky（固定）
    print(await a.ask(room_id, "こんばんは"))
    a.persist("tokens.json")                 # device_id を保存
```

| 項目 | web | android |
|---|---|---|
| X-Client-Type | `web` | `app` |
| X-Device-Type | `pc_web` | `android` |
| X-Client-Version | 3.53.64 | **3.53.23** |
| X-Sticky | 無し | **端末ID（固定必須）** |
| チャット | `POST /rooms/:roomId/messages/stream` | **同じ**（app ヘッダでも 200） |

**実測: クォータ・フラグ・ほぼ全エンドポイントで web と app の差は無い**
（`/v1/banners` がアプリ限定プロモで2件多い程度）。制限はアカウント/プラン単位。
詳細は [docs/ANDROID.md](docs/ANDROID.md)。

---

## ドキュメント

調査結果は docs/ にまとめている。

| ファイル | 内容 |
|---|---|
| [docs/AUTH_SESSION.md](docs/AUTH_SESSION.md) | セッション維持（トークンの3つの罠・単回使用ローテーション） |
| [docs/LIMITS.md](docs/LIMITS.md) | 利用制限・クォータ実測・課金体系 |
| [docs/ERRORS.md](docs/ERRORS.md) | エラーコード 2,343 件の分類 |
| [docs/ANDROID.md](docs/ANDROID.md) | Android 版 API の仕様 |
| [docs/APP_ONLY.md](docs/APP_ONLY.md) | APK と Web の差分（実測で「アプリ限定は無い」と判明） |
| [docs/DICE.md](docs/DICE.md) | ダイスと広告プルーフ |
| [docs/UPLOAD.md](docs/UPLOAD.md) | 画像アップロード（multipart） |
| [docs/GENERATING_MESSAGE.md](docs/GENERATING_MESSAGE.md) | 未使用ルートの検証 |

---
## 使い方

### 1. クライアント生成

```python
from zetapy import ZetaClient

z = ZetaClient(language="ja", profile="web")   # profile: "android" | "web"
```

| profile | ヘッダ |
|---|---|
| `web` | `X-Client-Type: web`, `X-Device-Type: pc_web`, `X-Client-Version: 3.53.64` |
| `android` | `X-Client-Type: app`, `X-Device-Type: android`, `X-Client-Version: 3.53.23`, `X-Sticky: <deviceId>` |

※ `X-User-Language` は `JAPANESE` のような大文字 enum。

### 2. 認証

**A. 外部トークンから**

```python
tokens = await z.auth.login_external(external_token)   # Kakao/LINE/Google 等のトークン
print(tokens.access_token, tokens.refresh_token)

me = await z.auth.me()
```

**B. ログイン済みブラウザプロファイルから（Web でログイン済みならこれが楽）**

```python
tokens = await z.load_tokens_from_profile(
    r"...\pw_profile",
    save_to=r"...\tokens.json",   # 更新後のトークンを自動保存
)
```

Cookie `TOKEN` / `REFRESH_TOKEN` を読む（`pip install "zeta-py[browser]"` が必要）。

> ⚠️ **リフレッシュトークンは単回使用（ローテーション）**
>
> 1回更新すると新しい値に置き換わり、古い値は即無効。しかもブラウザと
> Python が**同じ1本を共有**しているため、片方が使うともう片方が死ぬ。
>
> - **プロファイル由来なら、期限切れ時は `load_tokens_from_profile()` を呼び直す**
>   （ブラウザ側が更新した Cookie を読む＝奪い合いにならない）
> - `auth.refresh()` は「自分でログインしてトークンを所有している」場合にのみ使う
> - 自分で更新したら `save_to=` で必ず永続化する

トークン更新は 401 を検知して自動（`/v1/auth/tokens` の `type:"refresh"`）。

> **トークン API の2つの罠**
> 1. Body は **フラット**（`{"data": ...}` で包まない）。包むと `400 Failed to read HTTP message`
> 2. リクエストに **`Authorization` を付けてはいけない**。失効トークンを添えると
>    `401 AUTH_EXPIRED` になる（`send_auth=False` で送る）

### 2.5 Android プロファイルで使う

```python
async with ZetaClient(language="ja", profile="android") as z:
    z.auth.load_tokens_file("tokens.json")   # device_id も復元される
    print(z.transport.sticky)                # X-Sticky（端末ID）
    asm = ChatAssembly()
    async for ev in z.rooms.send(room_id, "こんばんは", assembly=asm):
        pass
    z.auth.save_tokens("tokens.json")        # 次回も同じ X-Sticky を使う
```

- `X-Client-Type: app` / `X-Device-Type: android` / `X-Client-Version: 3.53.23` / `X-Sticky: <deviceId>`
- **`X-Sticky` は固定**にすること（毎回ランダムだと端末が毎回変わる）。`save_tokens` に `device_id` が保存される。
- 実測: **チャットは app ヘッダでも同じ `POST /v1/rooms/:roomId/messages/stream` で動く**。

> クォータ系（`/v1/recommended-messages/quota` など）は
> **web / app / app(X-Sticky無し) で完全に同一の値**が返る（実測）。
> つまり制限はクライアント種別ではなく**アカウント/プラン単位**。

### 3. 任意のエンドポイント

```python
rooms = await z.call("listRoomsApi", queryParams={"limit": 20})
me    = await z.call("getProfileApi")
room  = await z.call("getRoomApi", pathParams={"roomId": ROOM_ID})
```

呼び出し規約はアプリ本体と同じ `{pathParams, queryParams, data, multipart, headers}`。

### 4. チャット（SSE）

```python
from zetapy import ChatAssembly

asm = ChatAssembly()
async for ev in z.rooms.send(ROOM_ID, "こんばんは", assembly=asm):
    print(ev.kind, len(asm.text))     # IN_PROGRESS / CHAT_COMPLETE

print(asm.text)                       # 完成テキスト
print(asm.speakers)                   # [('ノア', '...'), ('ナレーター', '...')]
print(asm.reply_message["id"])        # 確定メッセージ ID
```

---

## チャットストリーム仕様（実測）

```
POST /v1/rooms/{roomId}/messages/stream
Accept: text/event-stream
Content-Type: application/json

{"type": "TEXT", "text": "..."}
```

```
data:{"event":"IN_PROGRESS","chunkMessage":{"contents":[...]},"index":null}
...
data:{"event":"CHAT_COMPLETE","replyMessage":{...},"requestMessage":{...}}
```

**`chunkMessage.contents` は累積**（毎回その時点の全文）。差分を追記すると本文が二重になる。
実測では 30〜50 チャンク / 18〜20 秒で `CHAT_COMPLETE`。

---

## 再生成

`api_catalog.tsv` と `dto_fields.tsv`（解析成果物）から生成する。

```bash
python tools/gen_endpoints.py --catalog api_catalog.tsv --params api_params.tsv --out zetapy/endpoints.py
python tools/gen_models.py    --src dto_fields.tsv --out zetapy/models_generated.py
```

（`dto_fields.tsv` の書式: `class<TAB>field1,field2,...`）

---

## テスト

```bash
python tools/smoke_test.py      # 397 endpoints / パス置換 / モデル
python tools/test_transport.py  # qs / パス
python tools/test_stream.py     # SSE 累積 → CHAT_COMPLETE
```

すべてネットワーク不要。

---

## 制限事項

- 非公式。API 仕様は予告なく変わる。
- トークン・認証情報は各自で管理すること。
- サーバ側で広告プルーフや購入を要求する機能（ダイスリロール等）は対象外。
- 本リポジトリは解析手法と結果の共有を目的としており、利用は自己責任で。

## License

MIT
