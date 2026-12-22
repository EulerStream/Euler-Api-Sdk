from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="YouTubeRoomInfo")


@_attrs_define
class YouTubeRoomInfo:
    """
    Attributes:
        video_id (None | str): The ID of the live (or upcoming) video: the room's ID. Null while the channel shows no
            stream.
        is_live (bool):
        is_upcoming (bool): Whether the stream is scheduled and has not started.
        title (None | str):
        viewer_count (float | None): How many are watching, while the stream is live and its page says.
        start_time (float | None): When the stream went on air, in Unix seconds.
        channel_id (None | str): The owner's `UC…` channel ID.
        channel_name (None | str):
    """

    video_id: None | str
    is_live: bool
    is_upcoming: bool
    title: None | str
    viewer_count: float | None
    start_time: float | None
    channel_id: None | str
    channel_name: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        video_id: None | str
        video_id = self.video_id

        is_live = self.is_live

        is_upcoming = self.is_upcoming

        title: None | str
        title = self.title

        viewer_count: float | None
        viewer_count = self.viewer_count

        start_time: float | None
        start_time = self.start_time

        channel_id: None | str
        channel_id = self.channel_id

        channel_name: None | str
        channel_name = self.channel_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "video_id": video_id,
                "is_live": is_live,
                "is_upcoming": is_upcoming,
                "title": title,
                "viewer_count": viewer_count,
                "start_time": start_time,
                "channel_id": channel_id,
                "channel_name": channel_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_video_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        video_id = _parse_video_id(d.pop("video_id"))

        is_live = d.pop("is_live")

        is_upcoming = d.pop("is_upcoming")

        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))

        def _parse_viewer_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        viewer_count = _parse_viewer_count(d.pop("viewer_count"))

        def _parse_start_time(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        start_time = _parse_start_time(d.pop("start_time"))

        def _parse_channel_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        channel_id = _parse_channel_id(d.pop("channel_id"))

        def _parse_channel_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        channel_name = _parse_channel_name(d.pop("channel_name"))

        you_tube_room_info = cls(
            video_id=video_id,
            is_live=is_live,
            is_upcoming=is_upcoming,
            title=title,
            viewer_count=viewer_count,
            start_time=start_time,
            channel_id=channel_id,
            channel_name=channel_name,
        )

        you_tube_room_info.additional_properties = d
        return you_tube_room_info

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
