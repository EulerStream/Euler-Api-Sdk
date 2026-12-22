from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.tik_tok_video_detailed_video_data_headers import TikTokVideoDetailedVideoDataHeaders
    from ..models.tik_tok_video_rendition import TikTokVideoRendition


T = TypeVar("T", bound="TikTokVideoDetailedVideoData")


@_attrs_define
class TikTokVideoDetailedVideoData:
    """
    Attributes:
        video_urls (list[str]): Play URLs for the video. They expire. Send the `headers` beside them when you fetch one.
        headers (TikTokVideoDetailedVideoDataHeaders): Request headers you must send when fetching any of the video
            URLs.
        download_url (None | str): The download URL, when the author allows downloads. It expires. Send the `headers`
            beside them when you fetch one.
        renditions (list[TikTokVideoRendition]): Every rendition TikTok encoded the video in.
    """

    video_urls: list[str]
    headers: TikTokVideoDetailedVideoDataHeaders
    download_url: None | str
    renditions: list[TikTokVideoRendition]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        video_urls = self.video_urls

        headers = self.headers.to_dict()

        download_url: None | str
        download_url = self.download_url

        renditions = []
        for renditions_item_data in self.renditions:
            renditions_item = renditions_item_data.to_dict()
            renditions.append(renditions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "video_urls": video_urls,
                "headers": headers,
                "download_url": download_url,
                "renditions": renditions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tik_tok_video_detailed_video_data_headers import (
            TikTokVideoDetailedVideoDataHeaders,  # noqa: PLC0415
        )
        from ..models.tik_tok_video_rendition import TikTokVideoRendition  # noqa: PLC0415

        d = dict(src_dict)
        video_urls = cast(list[str], d.pop("video_urls"))

        headers = TikTokVideoDetailedVideoDataHeaders.from_dict(d.pop("headers"))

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

        tik_tok_video_detailed_video_data = cls(
            video_urls=video_urls,
            headers=headers,
            download_url=download_url,
            renditions=renditions,
        )

        tik_tok_video_detailed_video_data.additional_properties = d
        return tik_tok_video_detailed_video_data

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
