from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.tik_tok_image_set import TikTokImageSet
    from ..models.tik_tok_user_card import TikTokUserCard


T = TypeVar("T", bound="TikTokSoundDetail")


@_attrs_define
class TikTokSoundDetail:
    """
    Attributes:
        id (str):
        title (None | str):
        author_name (None | str):
        album (None | str):
        duration (float | None): The sound's length in seconds.
        original (bool | None): Whether the sound is a user's original audio.
        copyrighted (bool | None):
        cover (TikTokImageSet):
        play_url (None | str): The sound's audio URL. It expires.
        author (TikTokUserCard):
        video_count (float | None): How many videos use the sound.
    """

    id: str
    title: None | str
    author_name: None | str
    album: None | str
    duration: float | None
    original: bool | None
    copyrighted: bool | None
    cover: TikTokImageSet
    play_url: None | str
    author: TikTokUserCard
    video_count: float | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        title: None | str
        title = self.title

        author_name: None | str
        author_name = self.author_name

        album: None | str
        album = self.album

        duration: float | None
        duration = self.duration

        original: bool | None
        original = self.original

        copyrighted: bool | None
        copyrighted = self.copyrighted

        cover = self.cover.to_dict()

        play_url: None | str
        play_url = self.play_url

        author = self.author.to_dict()

        video_count: float | None
        video_count = self.video_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "title": title,
                "author_name": author_name,
                "album": album,
                "duration": duration,
                "original": original,
                "copyrighted": copyrighted,
                "cover": cover,
                "play_url": play_url,
                "author": author,
                "video_count": video_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tik_tok_image_set import TikTokImageSet  # noqa: PLC0415
        from ..models.tik_tok_user_card import TikTokUserCard  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))

        def _parse_author_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        author_name = _parse_author_name(d.pop("author_name"))

        def _parse_album(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        album = _parse_album(d.pop("album"))

        def _parse_duration(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        duration = _parse_duration(d.pop("duration"))

        def _parse_original(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        original = _parse_original(d.pop("original"))

        def _parse_copyrighted(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        copyrighted = _parse_copyrighted(d.pop("copyrighted"))

        cover = TikTokImageSet.from_dict(d.pop("cover"))

        def _parse_play_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        play_url = _parse_play_url(d.pop("play_url"))

        author = TikTokUserCard.from_dict(d.pop("author"))

        def _parse_video_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        video_count = _parse_video_count(d.pop("video_count"))

        tik_tok_sound_detail = cls(
            id=id,
            title=title,
            author_name=author_name,
            album=album,
            duration=duration,
            original=original,
            copyrighted=copyrighted,
            cover=cover,
            play_url=play_url,
            author=author,
            video_count=video_count,
        )

        tik_tok_sound_detail.additional_properties = d
        return tik_tok_sound_detail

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
