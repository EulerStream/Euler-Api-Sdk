from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TikTokVideoDetailedStatistics")


@_attrs_define
class TikTokVideoDetailedStatistics:
    """
    Attributes:
        comments (float):
        likes (float):
        shares (float):
        plays (float):
        collects (float): How many times the video was saved to favourites.
    """

    comments: float
    likes: float
    shares: float
    plays: float
    collects: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        comments = self.comments

        likes = self.likes

        shares = self.shares

        plays = self.plays

        collects = self.collects

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "comments": comments,
                "likes": likes,
                "shares": shares,
                "plays": plays,
                "collects": collects,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        comments = d.pop("comments")

        likes = d.pop("likes")

        shares = d.pop("shares")

        plays = d.pop("plays")

        collects = d.pop("collects")

        tik_tok_video_detailed_statistics = cls(
            comments=comments,
            likes=likes,
            shares=shares,
            plays=plays,
            collects=collects,
        )

        tik_tok_video_detailed_statistics.additional_properties = d
        return tik_tok_video_detailed_statistics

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
