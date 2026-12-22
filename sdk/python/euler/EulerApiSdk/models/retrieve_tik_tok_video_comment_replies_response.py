from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tik_tok_comment import TikTokComment


T = TypeVar("T", bound="RetrieveTikTokVideoCommentRepliesResponse")


@_attrs_define
class RetrieveTikTokVideoCommentRepliesResponse:
    """
    Attributes:
        code (float):
        message (str | Unset):
        has_more (bool | Unset): True while another page exists.
        cursor (None | str | Unset): Pass back as `cursor` for the next page; null on the last page.
        comments (list[TikTokComment] | Unset):
        total (float | None | Unset): How many comments TikTok counts in all, when it says.
    """

    code: float
    message: str | Unset = UNSET
    has_more: bool | Unset = UNSET
    cursor: None | str | Unset = UNSET
    comments: list[TikTokComment] | Unset = UNSET
    total: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        message = self.message

        has_more = self.has_more

        cursor: None | str | Unset
        if isinstance(self.cursor, Unset):
            cursor = UNSET
        else:
            cursor = self.cursor

        comments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.comments, Unset):
            comments = []
            for comments_item_data in self.comments:
                comments_item = comments_item_data.to_dict()
                comments.append(comments_item)

        total: float | None | Unset
        if isinstance(self.total, Unset):
            total = UNSET
        else:
            total = self.total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
            }
        )
        if message is not UNSET:
            field_dict["message"] = message
        if has_more is not UNSET:
            field_dict["has_more"] = has_more
        if cursor is not UNSET:
            field_dict["cursor"] = cursor
        if comments is not UNSET:
            field_dict["comments"] = comments
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tik_tok_comment import TikTokComment  # noqa: PLC0415

        d = dict(src_dict)
        code = d.pop("code")

        message = d.pop("message", UNSET)

        has_more = d.pop("has_more", UNSET)

        def _parse_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cursor = _parse_cursor(d.pop("cursor", UNSET))

        _comments = d.pop("comments", UNSET)
        comments: list[TikTokComment] | Unset = UNSET
        if _comments is not UNSET:
            comments = []
            for comments_item_data in _comments:
                comments_item = TikTokComment.from_dict(comments_item_data)

                comments.append(comments_item)

        def _parse_total(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total = _parse_total(d.pop("total", UNSET))

        retrieve_tik_tok_video_comment_replies_response = cls(
            code=code,
            message=message,
            has_more=has_more,
            cursor=cursor,
            comments=comments,
            total=total,
        )

        retrieve_tik_tok_video_comment_replies_response.additional_properties = d
        return retrieve_tik_tok_video_comment_replies_response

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
