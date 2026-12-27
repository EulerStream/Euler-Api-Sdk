from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="TikTokVideoRendition")


@_attrs_define
class TikTokVideoRendition:
    """
    Attributes:
        codec (None | str):
        bitrate (float | None):
        width (float | None):
        height (float | None):
        size (float | None): File size in bytes.
        urls (list[str]): Mirrored URLs of this rendition. They expire. Send the header `Referer:
            https://www.tiktok.com/` when you fetch it.
    """

    codec: None | str
    bitrate: float | None
    width: float | None
    height: float | None
    size: float | None
    urls: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        codec: None | str
        codec = self.codec

        bitrate: float | None
        bitrate = self.bitrate

        width: float | None
        width = self.width

        height: float | None
        height = self.height

        size: float | None
        size = self.size

        urls = self.urls

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "codec": codec,
                "bitrate": bitrate,
                "width": width,
                "height": height,
                "size": size,
                "urls": urls,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_codec(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        codec = _parse_codec(d.pop("codec"))

        def _parse_bitrate(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        bitrate = _parse_bitrate(d.pop("bitrate"))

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

        def _parse_size(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        size = _parse_size(d.pop("size"))

        urls = cast(list[str], d.pop("urls"))

        tik_tok_video_rendition = cls(
            codec=codec,
            bitrate=bitrate,
            width=width,
            height=height,
            size=size,
            urls=urls,
        )

        tik_tok_video_rendition.additional_properties = d
        return tik_tok_video_rendition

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
