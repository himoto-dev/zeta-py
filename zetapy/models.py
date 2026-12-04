"""API モデル (抜粋)。

DTO 3,063 クラスの全量は work/out/dto_fields.tsv にあり、
tools/gen_models.py で機械生成できる。ここでは主要モデルのみ手書きする。
"""
from __future__ import annotations

from typing import Any, Optional

from pydantic import BaseModel, ConfigDict, Field


class ZetaModel(BaseModel):
    model_config = ConfigDict(extra="allow", populate_by_name=True)


class UserMeResponse(ZetaModel):
    id: Optional[str] = None
    username: Optional[str] = None
    name: Optional[str] = None
    profile_image_url: Optional[str] = Field(default=None, alias="profileImageUrl")
    language: Optional[str] = None


class TokenApiDto(ZetaModel):
    access_token: Optional[str] = Field(default=None, alias="accessToken")
    refresh_token: Optional[str] = Field(default=None, alias="refreshToken")


class MessageApiDto(ZetaModel):
    id: Optional[str] = None
    content: Optional[Any] = None
    sender: Optional[Any] = None
    created_at: Optional[str] = Field(default=None, alias="createdAt")


class RoomApiDto(ZetaModel):
    id: Optional[str] = None
    created_at: Optional[str] = Field(default=None, alias="createdAt")
    last_message: Optional[Any] = Field(default=None, alias="lastMessage")
    plot: Optional[Any] = None
    saved_at: Optional[str] = Field(default=None, alias="savedAt")
    penalty: Optional[Any] = None
    recommended_messages: Optional[list[Any]] = Field(default=None, alias="recommendedMessages")


class PlotApiDto(ZetaModel):
    id: Optional[str] = None
    title: Optional[str] = None
    description: Optional[str] = None
