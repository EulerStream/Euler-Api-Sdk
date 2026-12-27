from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.twitch_room_category import TwitchRoomCategory


T = TypeVar("T", bound="TwitchRoomInfo")


@_attrs_define
class TwitchRoomInfo:
    """
    Attributes:
        id (str): The room's numeric ID: its channel's.
        is_live (bool):
        stream_id (None | str): The ID of the one broadcast; a channel gets a new one each time it goes live.
        stream_type (None | str): The kind of broadcast, as Twitch names it (`live`).
        title (None | str):
        viewer_count (float | None):
        start_time (float | None): When the broadcast started, in Unix seconds.
        category (TwitchRoomCategory):
    """

    id: str
    is_live: bool
    stream_id: None | str
    stream_type: None | str
    title: None | str
    viewer_count: float | None
    start_time: float | None
    category: TwitchRoomCategory
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        is_live = self.is_live

        stream_id: None | str
        stream_id = self.stream_id

        stream_type: None | str
        stream_type = self.stream_type

        title: None | str
        title = self.title

        viewer_count: float | None
        viewer_count = self.viewer_count

        start_time: float | None
        start_time = self.start_time

        category = self.category.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "is_live": is_live,
                "stream_id": stream_id,
                "stream_type": stream_type,
                "title": title,
                "viewer_count": viewer_count,
                "start_time": start_time,
                "category": category,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.twitch_room_category import TwitchRoomCategory  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        is_live = d.pop("is_live")

        def _parse_stream_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        stream_id = _parse_stream_id(d.pop("stream_id"))

        def _parse_stream_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        stream_type = _parse_stream_type(d.pop("stream_type"))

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

        category = TwitchRoomCategory.from_dict(d.pop("category"))

        twitch_room_info = cls(
            id=id,
            is_live=is_live,
            stream_id=stream_id,
            stream_type=stream_type,
            title=title,
            viewer_count=viewer_count,
            start_time=start_time,
            category=category,
        )

        twitch_room_info.additional_properties = d
        return twitch_room_info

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
