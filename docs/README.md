# 調査ドキュメント一覧

| ファイル | 内容 |
|---|---|
| ANDROID.md | Android 版 API のヘッダ・認証・チャット・web との差異 |
| AUTH_SESSION.md | セッション維持（トークン3つの罠・所有権モデル） |
| ERRORS.md | エラーコード 2,343 件の分類（制限・ダイス・課金・上限） |
| LIMITS.md | 利用制限・クォータ実測・課金体系 |
| APP_ONLY.md | APK と Web の差分 199 件 → 実測で「アプリ限定は無い」と訂正 |
| DICE.md | ダイス（DICE コンテンツ型・広告プルーフ） |
| UPLOAD.md | 画像アップロード（multipart の意味論・画像系 API） |
| GENERATING_MESSAGE.md | 未使用ルートの検証と結論 |

## 未確定事項

| 項目 | 状態 |
|---|---|
| WEB_LIMIT_EXCEEDED の**数値** | 未測定（サーバ内部カウンタ。実測には当日枠の消費が必要） |
| generating-message の DTO | 未特定（両クライアント未使用のため実害なし） |
