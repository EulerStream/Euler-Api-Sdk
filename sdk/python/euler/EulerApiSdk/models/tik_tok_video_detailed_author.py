from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.tik_tok_user_stats import TikTokUserStats


T = TypeVar("T", bound="TikTokVideoDetailedAuthor")


@_attrs_define
class TikTokVideoDetailedAuthor:
    """
    Attributes:
        nickname (str):
        unique_id (str):
        sec_uid (str):
        avatar_urls (list[str]): The avatar, largest first.
        id (None | str):
        bio (None | str):
        is_verified (bool | None):
        stats (TikTokUserStats):
    """

    nickname: str
    unique_id: str
    sec_uid: str
    avatar_urls: list[str]
    id: None | str
    bio: None | str
    is_verified: bool | None
    stats: TikTokUserStats
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        nickname = self.nickname

        unique_id = self.unique_id

        sec_uid = self.sec_uid

        avatar_urls = self.avatar_urls

        id: None | str
        id = self.id

        bio: None | str
        bio = self.bio

        is_verified: bool | None
        is_verified = self.is_verified

        stats = self.stats.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "nickname": nickname,
                "unique_id": unique_id,
                "sec_uid": sec_uid,
                "avatar_urls": avatar_urls,
                "id": id,
                "bio": bio,
                "is_verified": is_verified,
                "stats": stats,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tik_tok_user_stats import TikTokUserStats  # noqa: PLC0415

        d = dict(src_dict)
        nickname = d.pop("nickname")

        unique_id = d.pop("unique_id")

        sec_uid = d.pop("sec_uid")

        avatar_urls = cast(list[str], d.pop("avatar_urls"))

        def _parse_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        id = _parse_id(d.pop("id"))

        def _parse_bio(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        bio = _parse_bio(d.pop("bio"))

        def _parse_is_verified(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_verified = _parse_is_verified(d.pop("is_verified"))

        stats = TikTokUserStats.from_dict(d.pop("stats"))

        tik_tok_video_detailed_author = cls(
            nickname=nickname,
            unique_id=unique_id,
            sec_uid=sec_uid,
            avatar_urls=avatar_urls,
            id=id,
            bio=bio,
            is_verified=is_verified,
            stats=stats,
        )

        tik_tok_video_detailed_author.additional_properties = d
        return tik_tok_video_detailed_author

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
