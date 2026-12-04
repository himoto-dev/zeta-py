# 利用制限・課金の実体（実測）

最終更新: 2026-12-05 / 検証アカウント（zeta pass 未加入, コイン 0）

---

## 1. Web 固有のチャット上限

エラーコード **WEB_LIMIT_EXCEEDED**（JS クラス WebLimitExceeded）が存在する。

対応する UI 文言（バンドル内）:

- Enjoy unlimited chats in the app!
- Continue chatting with zeta pass or in the app.
- zeta runs on ad revenue. To keep using the service, allow ads or subscribe to zeta pass in the app.
- この機能はアプリでのみ使用可能です

判定は**サーバ側**で、X-Client-Type: web のときのみ発火する。
X-Client-Type: app（profile=android）では原理的に発生しない。

> 上限の**数値**はサーバ内部カウンタで、専用エンドポイントが無い。
> 残数表示用の文言は「今日 {remain}/{total}回無料」で、
> サーバが remain/total を返す設計だが、その API は未発見。
> 実測するには上限まで送って WEB_LIMIT_EXCEEDED を捕まえるしかない。

---

## 2. 実測できたクォータ

| エンドポイント | 値（検証アカウント） | 意味 |
|---|---|---|
| GET /v1/recommended-messages/quota | remainCount 50 / totalCount 50 | レコメンド返信 50回/日 |
| GET /v2/creator-assistant/quota | situation/backstory/characters/plot 各 5/5 | AI 生成 各5回/日 |
| resetInSeconds | 約 30,952 秒（約 8.6 時間） | 日次リセットまで |
| GET /v1/coin/balance | balance 0 | コイン残高 |
| GET /v1/zeta-pass/subscription | type NONE | 未加入 |
| GET /v1/usage-vouchers/me | items 空 | 利用券なし |
| GET /v1/zeta-pass/vouchers/redeemability | redeemable true | 引換可能 |

**クライアント種別（web / app / X-Sticky 有無）を変えても値は完全に同一。**
→ クォータは**アカウント単位**。

---

## 3. 課金・消費の体系

| 対象 | 仕組み | 根拠コード |
|---|---|---|
| コイン | 残高消費。不足時 NOT_ENOUGH_COIN | /v1/coin/* |
| 自動課金（CodaPay） | 設定 + 実行。失敗 AUTO_PAYMENT_INSUFFICIENT_BALANCE | /v1/coin/auto-payment/* |
| zeta pass | サブスク。Web とアプリで購入経路が別 | /v1/zeta-pass/subscribe/{app-store,play-store,coda-pay,brandpay} |
| 1日パス | /v1/zeta-pass/one-day-pass/* | — |
| ピース | 購入元で失効年数が違う（アプリ5年 / Web 1年） | 文言（韓国語） |
| 広告視聴 | プルーフをサーバ検証（ダイス） | DICE_REWARD_AD_PROOF_REUSED |

---

## 4. 上限系エラーコード（抜粋）

| コード | 対象 |
|---|---|
| WEB_LIMIT_EXCEEDED | Web チャット |
| ANONYMOUS_LIMIT_EXCEEDED | 匿名ユーザー |
| RECOMMEND_MESSAGE_QUOTA_EXHAUSTED | レコメンド返信 |
| SAVE_ROOM_LIMIT_EXCEEDED | 保存ルーム |
| PIN_ROOM_LIMIT_EXCEEDED | ピン留め（up to 5 chats） |
| BOOKMARK_LIMIT_EXCEEDED | ブックマーク |
| MESSAGE_DELETE_LIMIT_EXCEEDED | 一括削除（more than 200 messages） |
| LOREBOOK_MAX_ITEMS_EXCEEDED | 世界観設定 |
| PLUGIN_LIMIT_EXCEEDED | プラグイン |
| REGEN_CANDIDATE_LIMIT_EXCEEDED | 候補再生成 |

全 2,343 件は zetapy/error_codes.py。
## 5. ストリーム応答ヘッダ（実測）

POST /v1/rooms/:roomId/messages/stream の応答ヘッダに、サーバ判定のフラグが出る。

| ヘッダ | 値（検証時） | 意味 |
|---|---|---|
| show-chat-option | false | チャット選択 UI の表示可否 |
| interstitial-ad | false | インタースティシャル広告を出すか（サーバ判定） |

- web / app の双方で同じ値だった（広告フラグはクライアント種別では変わらない）
- interstitial-ad がサーバ側の判断である点が重要
  → 広告表示は「クライアントが勝手に決める」のではなく、サーバが指示する設計
- CORS で access-control-expose-headers: * が返るため、ブラウザ側からも読める

> 無料回数のカウンタ（remain/total）はヘッダには出ない。
> サーバ内部の状態で、上限到達時に WEB_LIMIT_EXCEEDED として現れる。

---

## 6. 上限の数値と無料枠の正体（文字列から確定）

Web バンドルの i18n リソースに、無料枠の説明文がそのまま入っていた。

| キー | 文言 |
|---|---|
| 답추_잔여량.있을때 | 今日 {remain}/{total}回無料 |
| 답추_잔여량.없을때 | {total}回無料チャージまで {time} |
| 잔여량.안내 | **マルチリプ50回分を、毎日{time}に無料でプレゼント** ／ 無料分は24時間の間のみ使用可能 |

→ 無料枠の既定値は **50**（＝ /v1/recommended-messages/quota の totalCount 50 と一致）。
24時間でリセットされ、繰り越しはない。

## 7. 課金単位は「ピース」

| 文言 | 意味 |
|---|---|
| ピースはターン毎に消費され、再生成の際にも消費されます | 1ターン=1ピース |
| {piece}ピース/回 | 有料モデルの単価 |
| 有料ピースと無料ピースを同時に所持している場合、無料ピースから先に使用 | 消費順序 |
| Webで購入したピースは1年間、アプリで購入したピースは5年間 | 有効期限 |

## 8. WebLimitExceeded は「アプリ誘導モーダル」

APK の実装では WebLimitExceeded は **AppDownloadModalType の一種**として扱われる。

	AppDownloadModalType = { Basic, WebLimitExceeded, AppIsFast }

つまり Web の上限到達時は「アプリをダウンロードしてね」というモーダルを出す。
**上限を解除する手段ではなく、アプリへ誘導する設計**。

## 9. 結論

| 問い | 答え |
|---|---|
| Web とアプリで制限は違うか | **違う**。Web のみ WEB_LIMIT_EXCEEDED が発火 |
| 回避方法はあるか | X-Client-Type: app で送る（＝アプリ扱い）。サーバは種別で判定 |
| 上限値は | 無料枠 50/日・24時間でリセット（レコメンド返信枠として実測と一致） |
| 課金 | ピース（1ターン1個）。無料ピース優先消費 |
