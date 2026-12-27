from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.tik_tok_video_rendition import TikTokVideoRendition
    from ..models.tik_tok_video_subtitle import TikTokVideoSubtitle


T = TypeVar("T", bound="TikTokVideoMedia")


@_attrs_define
class TikTokVideoMedia:
    """
    Attributes:
        duration (float | None): The video's length in seconds.
        width (float | None):
        height (float | None):
        cover_url (None | str):
        dynamic_cover_url (None | str): The animated cover.
        play_url (None | str): The default rendition's play URL; null on a photo post. It expires. Send the header
            `Referer: https://www.tiktok.com/` when you fetch it.
        download_url (None | str): The download URL, when the video offers one. It expires. Send the header `Referer:
            https://www.tiktok.com/` when you fetch it.
        renditions (list[TikTokVideoRendition]):
        subtitles (list[TikTokVideoSubtitle]):
    """

    duration: float | None
    width: float | None
    height: float | None
    cover_url: None | str
    dynamic_cover_url: None | str
    play_url: None | str
    download_url: None | str
    renditions: list[TikTokVideoRendition]
    subtitles: list[TikTokVideoSubtitle]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        duration: float | None
        duration = self.duration

        width: float | None
        width = self.width

        height: float | None
        height = self.height

        cover_url: None | str
        cover_url = self.cover_url

        dynamic_cover_url: None | str
        dynamic_cover_url = self.dynamic_cover_url

        play_url: None | str
        play_url = self.play_url

        download_url: None | str
        download_url = self.download_url

        renditions = []
        for renditions_item_data in self.renditions:
            renditions_item = renditions_item_data.to_dict()
            renditions.append(renditions_item)

        subtitles = []
        for subtitles_item_data in self.subtitles:
            subtitles_item = subtitles_item_data.to_dict()
            subtitles.append(subtitles_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "duration": duration,
                "width": width,
                "height": height,
                "cover_url": cover_url,
                "dynamic_cover_url": dynamic_cover_url,
                "play_url": play_url,
                "download_url": download_url,
                "renditions": renditions,
                "subtitles": subtitles,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tik_tok_video_rendition import TikTokVideoRendition  # noqa: PLC0415
        from ..models.tik_tok_video_subtitle import TikTokVideoSubtitle  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_duration(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        duration = _parse_duration(d.pop("duration"))

        def _parse_width(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        width = _parse_width(d.pop("width"))

        def _parse_height(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        height = _parse_height(d.pop("height"))

        def _parse_cover_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cover_url = _parse_cover_url(d.pop("cover_url"))

        def _parse_dynamic_cover_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        dynamic_cover_url = _parse_dynamic_cover_url(d.pop("dynamic_cover_url"))

        def _parse_play_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        play_url = _parse_play_url(d.pop("play_url"))

        def _parse_download_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        download_url = _parse_download_url(d.pop("download_url"))

        renditions = []
        _renditions = d.pop("renditions")
        for renditions_item_data in _renditions:
            renditions_item = TikTokVideoRendition.from_dict(renditions_item_data)

            renditions.append(renditions_item)

        subtitles = []
        _subtitles = d.pop("subtitles")
        for subtitles_item_data in _subtitles:
            subtitles_item = TikTokVideoSubtitle.from_dict(subtitles_item_data)

            subtitles.append(subtitles_item)

        tik_tok_video_media = cls(
            duration=duration,
            width=width,
            height=height,
            cover_url=cover_url,
            dynamic_cover_url=dynamic_cover_url,
            play_url=play_url,
            download_url=download_url,
            renditions=renditions,
            subtitles=subtitles,
        )

        tik_tok_video_media.additional_properties = d
        return tik_tok_video_media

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
