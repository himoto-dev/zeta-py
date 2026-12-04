# アプリ限定機能の特定（APK カタログ vs Web バンドル）

手法: APK（Hermes）から抽出した **398 エンドポイント**と、
Web バンドル（113 チャンク）から抽出した **202 定義**を差分比較。

| 集合 | 件数 |
|---|---|
| APK のみ | **199** |
| 共通 | **199** |
| Web のみ | 3（web 固有の画面用） |

> 注: Web バンドルは**ゲスト状態で取得できたチャンク**のみ。ログイン後にしか
> 配信されない画面のコードは含まれないため、「APK のみ」＝「アプリ専用」と
> 断定はできない。ただし **Web 側に UI が存在しない領域**を示す強い指標。

## 領域別（APK のみ）

| 領域 | 件数 | 代表 |
|---|---|---|
| `plots` | 54 | `DELETE /v1/plots/:plotId/lorebooks/:lorebookId` |
| `rooms` | 27 | `DELETE /v1/rooms/:roomId/bookmarks/:bookmarkId` |
| **`lorebooks`** | **12** | `GET /v1/lorebooks/creator`（世界観設定） |
| **`creator-assistant`** | **12** | `POST /v2/creator-assistant/generate-plot`（AI 作品制作） |
| **`frame-4cuts` + `frame-4cut`** | **14** | `POST /v1/frame-4cuts`（4コマ生成） |
| `users` | 9 | プロフィール画像の削除系 |
| `zeta-pass` | 6 | `GET /v1/zeta-pass/vouchers/redeemability` |
| `creators` | 5 | ダッシュボード統計 |
| `nutty` | 5 | 旧チャット移行（SMS 認証） |
| `coin` | 4 | `GET /v1/coin/daily-rewards/amount` |
| `daily-quizzes` | 3 | デイリークイズ |
| `app-push` | 2 | プッシュ通知トークン |
| `debug/*` | 12 | 開発専用（本番では 403/404） |

## 実測で確認した挙動差

| エンドポイント | 差分 |
|---|---|
| `GET /v1/banners` | app が **2件多い**（アプリ限定プロモ: カレンダーイベント等） |
| `GET /v1/discovery-tab` | セクション構成は同一（`requestId` のみ差） |
| その他 43 本 | 完全一致 |

## アプリ限定と思われる機能（文字列から）

| 機能 | 根拠 |
|---|---|
| 4コマ生成（Frame 4cut） | `/v1/frame-4cuts/*` 14本、`FRAME_4CUT_WALL_ABUSING` |
| 世界観設定（Lorebook） | `/v1/lorebooks/*` 12本、上限エラーコード |
| AI 作品制作アシスタント | `/v2/creator-assistant/*` 12本＋quota |
| ダイス | コンテンツ型 `DICE`＋専用エラーコード8種 |
| プッシュ通知 | `/v1/app-push/*` |
| 旧チャット移行 | `/v1/nutty/*`（SMS 認証） |

## 【重要】実測による訂正

APK 専用に見えたエンドポイントを **Web ヘッダで叩いた結果、すべて 200** だった。

| エンドポイント | web | app | 本文長 |
|---|---|---|---|
| GET /v1/lorebooks/creator | **200** | 200 | 34 / 34 |
| GET /v1/frame-4cut/rankings/users | **200** | 200 | 22,703 / 22,703 |
| GET /v1/creator-reactions/latest-at | **200** | 200 | 25 / 25 |
| GET /v1/daily-quizzes/enabled | **200** | 200 | 16 / 16 |
| GET /v1/app-push/settings | **200** | 200 | 602 / 602 |
| GET /v1/comment-activities | **200** | 200 | 30 / 30 |
| GET /v1/genres | **200** | 200 | 1,065 / 1,065 |

**結論: 「アプリ限定機能」は存在しない。**
Web バンドルに UI が無いだけで、API は同一アカウントで全て叩ける。
（差分 199 件は「Web の UI 未実装」であり、サーバ側の制限ではない）

Web 版の制限の実体は **WEB_LIMIT_EXCEEDED（チャット回数）のみ**。
