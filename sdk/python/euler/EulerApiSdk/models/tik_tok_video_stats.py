from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TikTokVideoStats")


@_attrs_define
class TikTokVideoStats:
    """
    Attributes:
        play_count (float | None):
        like_count (float | None):
        comment_count (float | None):
        share_count (float | None):
        collect_count (float | None): How many times the video was saved to favorites.
    """

    play_count: float | None
    like_count: float | None
    comment_count: float | None
    share_count: float | None
    collect_count: float | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        play_count: float | None
        play_count = self.play_count

        like_count: float | None
        like_count = self.like_count

        comment_count: float | None
        comment_count = self.comment_count

        share_count: float | None
        share_count = self.share_count

        collect_count: float | None
        collect_count = self.collect_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "play_count": play_count,
                "like_count": like_count,
                "comment_count": comment_count,
                "share_count": share_count,
                "collect_count": collect_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_play_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        play_count = _parse_play_count(d.pop("play_count"))

        def _parse_like_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        like_count = _parse_like_count(d.pop("like_count"))

        def _parse_comment_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        comment_count = _parse_comment_count(d.pop("comment_count"))

        def _parse_share_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        share_count = _parse_share_count(d.pop("share_count"))

        def _parse_collect_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        collect_count = _parse_collect_count(d.pop("collect_count"))

        tik_tok_video_stats = cls(
            play_count=play_count,
            like_count=like_count,
            comment_count=comment_count,
            share_count=share_count,
            collect_count=collect_count,
        )

        tik_tok_video_stats.additional_properties = d
        return tik_tok_video_stats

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
