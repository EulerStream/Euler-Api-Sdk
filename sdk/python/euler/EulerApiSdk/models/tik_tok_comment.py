from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.tik_tok_comment_reply_to import TikTokCommentReplyTo
    from ..models.tik_tok_user_card import TikTokUserCard


T = TypeVar("T", bound="TikTokComment")


@_attrs_define
class TikTokComment:
    """
    Attributes:
        id (str):
        text (None | str):
        created_at (None | str): When the comment was posted (ISO 8601).
        language (None | str):
        like_count (float | None):
        reply_count (float | None):
        user (TikTokUserCard):
        liked_by_author (bool | None): Whether the video's author liked the comment.
        pinned (bool | None): Whether the video's author pinned the comment.
        image_urls (list[str]):
        parent_id (None | str): The comment a reply belongs to; null on a top-level comment.
        reply_to (TikTokCommentReplyTo):
    """

    id: str
    text: None | str
    created_at: None | str
    language: None | str
    like_count: float | None
    reply_count: float | None
    user: TikTokUserCard
    liked_by_author: bool | None
    pinned: bool | None
    image_urls: list[str]
    parent_id: None | str
    reply_to: TikTokCommentReplyTo
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        text: None | str
        text = self.text

        created_at: None | str
        created_at = self.created_at

        language: None | str
        language = self.language

        like_count: float | None
        like_count = self.like_count

        reply_count: float | None
        reply_count = self.reply_count

        user = self.user.to_dict()

        liked_by_author: bool | None
        liked_by_author = self.liked_by_author

        pinned: bool | None
        pinned = self.pinned

        image_urls = self.image_urls

        parent_id: None | str
        parent_id = self.parent_id

        reply_to = self.reply_to.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "text": text,
                "created_at": created_at,
                "language": language,
                "like_count": like_count,
                "reply_count": reply_count,
                "user": user,
                "liked_by_author": liked_by_author,
                "pinned": pinned,
                "image_urls": image_urls,
                "parent_id": parent_id,
                "reply_to": reply_to,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tik_tok_comment_reply_to import TikTokCommentReplyTo  # noqa: PLC0415
        from ..models.tik_tok_user_card import TikTokUserCard  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_text(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        text = _parse_text(d.pop("text"))

        def _parse_created_at(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        created_at = _parse_created_at(d.pop("created_at"))

        def _parse_language(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        language = _parse_language(d.pop("language"))

        def _parse_like_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        like_count = _parse_like_count(d.pop("like_count"))

        def _parse_reply_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        reply_count = _parse_reply_count(d.pop("reply_count"))

        user = TikTokUserCard.from_dict(d.pop("user"))

        def _parse_liked_by_author(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        liked_by_author = _parse_liked_by_author(d.pop("liked_by_author"))

        def _parse_pinned(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        pinned = _parse_pinned(d.pop("pinned"))

        image_urls = cast(list[str], d.pop("image_urls"))

        def _parse_parent_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        parent_id = _parse_parent_id(d.pop("parent_id"))

        reply_to = TikTokCommentReplyTo.from_dict(d.pop("reply_to"))

        tik_tok_comment = cls(
            id=id,
            text=text,
            created_at=created_at,
            language=language,
            like_count=like_count,
            reply_count=reply_count,
            user=user,
            liked_by_author=liked_by_author,
            pinned=pinned,
            image_urls=image_urls,
            parent_id=parent_id,
            reply_to=reply_to,
        )

        tik_tok_comment.additional_properties = d
        return tik_tok_comment

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
