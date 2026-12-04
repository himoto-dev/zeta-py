# 画像アップロード（multipart）

## 仕組み

アプリの HTTP ラッパは `{pathParams, queryParams, data, multipart, headers}` の
5 キーを受け取る。`multipart` を渡すと `FormData` に変換して送る。

```js
// bundle_decompiled.js L706229 付近
if (config.multipart) {
  headers['Content-Type'] = 'multipart/form-data';
  data = toFormData(config.multipart);   // 非 Blob は JSON.stringify
}
```

つまり **フィールド名は呼び出し側が決める**（固定スキーマではない）。
本ライブラリの `transport.request(..., multipart={...})` は同じ挙動:

- `bytes` / `(filename, bytes)` / `(filename, bytes, content_type)` → ファイル
- それ以外 → テキストフィールド（`str()` 変換）

## 画像系エンドポイント（抜粋）

| Method | Path | 用途 |
|---|---|---|
| POST | `/v1/user-chat-profiles/images` | チャットプロフィール画像 |
| POST | `/v1/user-plot-chat-profiles/images` | 作品別プロフィール画像 |
| PUT | `/v1/users/me/profile/images` | プロフィール画像 |
| PUT | `/v1/users/me/profile/cover-images` | カバー画像 |
| POST | `/v2/plots/:plotId/characters/:characterId/images` | キャラ画像追加 |
| PUT | `/v2/plots/:plotId/characters/:characterId/images` | キャラ画像更新 |
| POST | `/v2/plots/:plotId/characters/:characterId/images/crop` | トリミング |
| POST | `/v2/plots/:plotId/images` | 作品カバー画像 |
| POST | `/v1/rooms/:roomId/messages/:messageId/candidates/:candidateId/snapshot-images` | スナップショット |

## 制限（エラーコード）

| コード | 意味 |
|---|---|
| `PLOT_IMAGE_GENERATION_BLOCKED` | 画像生成がブロック |
| `PLOT_INTRO_IMAGE_COUNT_EXCEEDED` | 枚数上限 |
| `PLOT_INTRO_TOTAL_IMAGES_SIZE_EXCEEDED` | 合計サイズ上限 |
| `PLOT_INTRO_IMAGE_CAPTION_LENGTH_EXCEEDED` | キャプション長 |
| `FEED_POST_IMAGE_COUNT_EXCEEDED` | 投稿画像枚数 |
| `FEED_POST_IMAGE_TOTAL_SIZE_EXCEEDED` | 投稿画像サイズ |
| `IMAGE_BLACKLIST` 系 | 不適切画像 |

## 使い方

```python
with open("cover.png", "rb") as f:
    data = f.read()

await z.call(
    "updateUserProfileImageApi",
    multipart={"image": ("cover.png", data, "image/png")},
)
```
