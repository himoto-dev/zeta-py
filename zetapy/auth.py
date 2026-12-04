"""認証 (ログイン) フロー。

静的解析で確定した挙動 (bundle_decompiled.js):
  - トークン発行: POST /v1/auth/tokens   body = {"data": IssueTokenRequest}
      ディスクリミネータは "type" フィールド:
        "external"      {deviceId, externalToken}                     L1534407
        "refresh"       {deviceId, refreshToken}                      L1141700
        "internal"      {deviceId, username, password}                L2251649
        (anonymous / one_time_code / secret_code も型定義上は存在)
  - サインアップ判定: POST /v1/users/check  body = {"data": {"externalToken": ...}}   L1534367
  - サインアップ本体: POST /v1/users       body = {"data": {deviceId, name, username,
        birthdate, gender, chatProfileDescription, externalToken, language,
        marketingOptIn, existingToken, timeZone}}                                        L2284207
  - リフレッシュ: 401 検知時、期限 30 秒前でも先行更新 (L1222076 付近)
  - ログアウト: POST /v1/users/logout
  - プロフィール: GET /v1/users/me  (UserMeResponse)

外部プロバイダ (Kakao / LINE / Google / Facebook / Apple) の SDK が返すトークンを
"externalToken" として渡す。provider 種別は externalToken の中身からサーバ側が判定する。
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .errors import AuthError
from .transport import Transport, new_device_id


@dataclass
class Tokens:
    access_token: str
    refresh_token: str | None = None
    raw: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_payload(cls, payload: Any) -> "Tokens":
        if not isinstance(payload, dict):
            raise AuthError(f"unexpected token payload: {type(payload)!r}")
        # TokenApiDto: フィールド名は access/refresh 系。実機で確定させる。
        access = payload.get("accessToken") or payload.get("access_token")
        refresh = payload.get("refreshToken") or payload.get("refresh_token")
        if not access:
            raise AuthError(f"no access token in payload: {list(payload)}")
        return cls(access_token=access, refresh_token=refresh, raw=payload)


class AuthManager:
    def __init__(self, transport: Transport, *, device_id: str | None = None,
                 token_file: str | None = None) -> None:
        self.t = transport
        self.device_id = device_id or new_device_id()
        self.t.sticky = self.device_id
        self.tokens: Tokens | None = None
        # リフレッシュトークンは単回使用（ローテーション）なので、
        # 更新後の値を必ず永続化する必要がある。
        self.token_file = token_file
        self.t.on_unauthorized = self.refresh

    # ---- トークン発行 ----------------------------------------------------
    async def issue_token(self, body: dict[str, Any]) -> Tokens:  # noqa: D401
        # 注意: このエンドポイントは {"data": ...} で包まない「フラットな」ボディを取る
        payload = await self.t.post("/v1/auth/tokens", data=body, send_auth=False, _retry_auth=False)
        tokens = Tokens.from_payload(payload)
        self._store(tokens)
        return tokens

    async def login_external(self, external_token: str, *, store_age_signal: Any = None) -> Tokens:
        body: dict[str, Any] = {"deviceId": self.device_id, "type": "external",
                                "externalToken": external_token}
        if store_age_signal is not None:
            body["storeAgeSignal"] = store_age_signal
        return await self.issue_token(body)

    async def login_internal(self, username: str, password: str) -> Tokens:
        return await self.issue_token({"deviceId": self.device_id, "type": "internal",
                                       "username": username, "password": password})

    async def login_anonymous(self) -> Tokens:
        return await self.issue_token({"deviceId": self.device_id, "type": "anonymous"})

    async def refresh(self) -> Tokens:
        """リフレッシュトークンで更新する。

        ⚠️ リフレッシュトークンは **単回使用（ローテーション）**。
        ブラウザプロファイルから読んだトークンをここで使うと、
        そのブラウザ側のセッションが次回更新できなくなる（奪い合いになる）。
        プロファイル由来なら `ZetaClient.load_tokens_from_profile()` を
        呼び直して「ブラウザに更新させた Cookie」を読む方が安全。
        """
        if not (self.tokens and self.tokens.refresh_token):
            raise AuthError("no refresh token available")
        payload = await self.t.post(
            "/v1/auth/tokens",
            data={"deviceId": self.device_id, "type": "refresh",
                  "refreshToken": self.tokens.refresh_token},
            send_auth=False,
            _retry_auth=False,
        )
        tokens = Tokens.from_payload(payload)
        # サーバが新しい refresh token を返さない場合は既存を保持（単回使用ローテーション対策）
        if not tokens.refresh_token and self.tokens and self.tokens.refresh_token:
            tokens.refresh_token = self.tokens.refresh_token
        self._store(tokens)
        self.save_tokens()
        return tokens

    # ---- サインアップ ----------------------------------------------------
    async def check_signup(self, external_token: str) -> Any:
        return await self.t.post("/v1/users/check", data={"externalToken": external_token},
                                 send_auth=False, _retry_auth=False)

    async def signup(self, *, external_token: str, name: str, username: str,
                     birthdate: str, gender: str | None = None,
                     chat_profile_description: str | None = None,
                     language: str | None = None, marketing_opt_in: bool | None = None,
                     existing_token: str | None = None, time_zone: str | None = None) -> Any:
        body = {
            "deviceId": self.device_id,
            "name": name,
            "username": username,
            "birthdate": birthdate,
            "gender": gender,
            "chatProfileDescription": chat_profile_description,
            "externalToken": external_token,
            "language": language or self.t.language,
            "marketingOptIn": marketing_opt_in,
            "existingToken": existing_token,
            "timeZone": time_zone,
        }
        return await self.t.post("/v1/users", data=body, send_auth=False, _retry_auth=False)

    # ---- その他 ----------------------------------------------------------
    async def me(self) -> Any:
        return await self.t.get("/v1/users/me")

    async def logout(self) -> Any:
        result = await self.t.post("/v1/users/logout")
        self._store(None)
        return result

    async def connected_platforms(self) -> Any:
        return await self.t.get("/v1/auth/connected-external-platforms")

    async def generate_sso_code(self) -> Any:
        return await self.t.post("/v1/auth/sso/code", data={})

    async def issue_sso_access_token(self, code: str) -> Any:
        return await self.t.post("/v1/auth/tokens/sso-access-token", data={"code": code},
                                 send_auth=False, _retry_auth=False)

    # ---- 永続化 ----------------------------------------------------------
    def save_tokens(self, path: str | None = None) -> None:
        """現在のトークンを JSON に保存する（refesh 後は自動で呼ばれる）。"""
        import json

        target = path or self.token_file
        if not target or not self.tokens:
            return
        payload = {
            "access_token": self.tokens.access_token,
            "refresh_token": self.tokens.refresh_token,
            "device_id": self.device_id,
        }
        with open(target, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=1)

    def load_tokens_file(self, path: str) -> None:
        import json

        data = json.load(open(path, encoding="utf-8"))
        self.token_file = path
        self.load_tokens(data["access_token"], data.get("refresh_token"))
        # JWT に did が無ければ保存値、それも無ければ生成値を使う
        if data.get("device_id") and not (self.tokens and self.tokens.access_token):
            self.device_id = data["device_id"]
            self.t.sticky = data["device_id"]

    # ---- 内部 ------------------------------------------------------------
    def _store(self, tokens: Tokens | None) -> None:
        self.tokens = tokens
        self.t.set_access_token(tokens.access_token if tokens else None)

    def load_tokens(self, access_token: str, refresh_token: str | None = None) -> None:
        """保存トークンを読み込む。

        アクセストークン（JWT）の `did` クレームは **ログイン時の端末ID**。
        リフレッシュ要求の `deviceId` はこれと一致していないと
        `401 AUTH_EXPIRED` になるので、ここで復元する。
        """
        self._store(Tokens(access_token=access_token, refresh_token=refresh_token))
        did = self._device_id_from_jwt(access_token)
        if did:
            self.device_id = did
            self.t.sticky = did

    @staticmethod
    def _device_id_from_jwt(token: str) -> str | None:
        import base64
        import json

        try:
            payload = token.split(".")[1]
            payload += "=" * (-len(payload) % 4)
            return json.loads(base64.urlsafe_b64decode(payload)).get("did")
        except Exception:
            return None
