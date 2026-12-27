from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.tik_tok_user_card import TikTokUserCard


T = TypeVar("T", bound="TikTokPlaylist")


@_attrs_define
class TikTokPlaylist:
    """
    Attributes:
        id (str):
        name (None | str):
        cover_url (None | str):
        video_count (float | None):
        creator (TikTokUserCard):
    """

    id: str
    name: None | str
    cover_url: None | str
    video_count: float | None
    creator: TikTokUserCard
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name: None | str
        name = self.name

        cover_url: None | str
        cover_url = self.cover_url

        video_count: float | None
        video_count = self.video_count

        creator = self.creator.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "cover_url": cover_url,
                "video_count": video_count,
                "creator": creator,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tik_tok_user_card import TikTokUserCard  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        def _parse_cover_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cover_url = _parse_cover_url(d.pop("cover_url"))

        def _parse_video_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        video_count = _parse_video_count(d.pop("video_count"))

        creator = TikTokUserCard.from_dict(d.pop("creator"))

        tik_tok_playlist = cls(
            id=id,
            name=name,
            cover_url=cover_url,
            video_count=video_count,
            creator=creator,
        )

        tik_tok_playlist.additional_properties = d
        return tik_tok_playlist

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
