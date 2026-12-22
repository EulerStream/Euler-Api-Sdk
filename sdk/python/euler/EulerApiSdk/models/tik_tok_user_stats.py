from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TikTokUserStats")


@_attrs_define
class TikTokUserStats:
    """
    Attributes:
        follower_count (float | None):
        following_count (float | None):
        like_count (float | None): Likes received across the account's videos.
        video_count (float | None):
    """

    follower_count: float | None
    following_count: float | None
    like_count: float | None
    video_count: float | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        follower_count: float | None
        follower_count = self.follower_count

        following_count: float | None
        following_count = self.following_count

        like_count: float | None
        like_count = self.like_count

        video_count: float | None
        video_count = self.video_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "follower_count": follower_count,
                "following_count": following_count,
                "like_count": like_count,
                "video_count": video_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_follower_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        follower_count = _parse_follower_count(d.pop("follower_count"))

        def _parse_following_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        following_count = _parse_following_count(d.pop("following_count"))

        def _parse_like_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        like_count = _parse_like_count(d.pop("like_count"))

        def _parse_video_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        video_count = _parse_video_count(d.pop("video_count"))

        tik_tok_user_stats = cls(
            follower_count=follower_count,
            following_count=following_count,
            like_count=like_count,
            video_count=video_count,
        )

        tik_tok_user_stats.additional_properties = d
        return tik_tok_user_stats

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
