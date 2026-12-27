from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.kick_room_info_status import KickRoomInfoStatus

if TYPE_CHECKING:
    from ..models.kick_room_category import KickRoomCategory
    from ..models.kick_room_cover_url import KickRoomCoverUrl
    from ..models.kick_stream_url import KickStreamUrl


T = TypeVar("T", bound="KickRoomInfo")


@_attrs_define
class KickRoomInfo:
    """
    Attributes:
        id (str): The room's numeric ID: its channel's.
        status (KickRoomInfoStatus): 2 while the room is live, 4 while it is offline.
        is_live (bool):
        stream_id (None | str): The ID of the one broadcast; a channel gets a new one each time it goes live.
        vod_id (None | str): The ID of the broadcast's recording.
        slug (None | str):
        title (None | str):
        cover_url (None | str):
        cover_urls (list[KickRoomCoverUrl]):
        start_time (float | None): When the broadcast started, in Unix seconds.
        create_time (float | None): When the broadcast was created, in Unix seconds.
        duration (float | None):
        language (None | str):
        is_mature (bool):
        viewer_count (float | None):
        show_viewer_count (bool): Whether the channel shows its viewer count.
        tags (list[str]):
        source (None | str):
        twitch_channel (None | str):
        risk_level_id (float | None):
        categories (list[KickRoomCategory]):
        stream_urls (list[KickStreamUrl]):
    """

    id: str
    status: KickRoomInfoStatus
    is_live: bool
    stream_id: None | str
    vod_id: None | str
    slug: None | str
    title: None | str
    cover_url: None | str
    cover_urls: list[KickRoomCoverUrl]
    start_time: float | None
    create_time: float | None
    duration: float | None
    language: None | str
    is_mature: bool
    viewer_count: float | None
    show_viewer_count: bool
    tags: list[str]
    source: None | str
    twitch_channel: None | str
    risk_level_id: float | None
    categories: list[KickRoomCategory]
    stream_urls: list[KickStreamUrl]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status = self.status.value

        is_live = self.is_live

        stream_id: None | str
        stream_id = self.stream_id

        vod_id: None | str
        vod_id = self.vod_id

        slug: None | str
        slug = self.slug

        title: None | str
        title = self.title

        cover_url: None | str
        cover_url = self.cover_url

        cover_urls = []
        for cover_urls_item_data in self.cover_urls:
            cover_urls_item = cover_urls_item_data.to_dict()
            cover_urls.append(cover_urls_item)

        start_time: float | None
        start_time = self.start_time

        create_time: float | None
        create_time = self.create_time

        duration: float | None
        duration = self.duration

        language: None | str
        language = self.language

        is_mature = self.is_mature

        viewer_count: float | None
        viewer_count = self.viewer_count

        show_viewer_count = self.show_viewer_count

        tags = self.tags

        source: None | str
        source = self.source

        twitch_channel: None | str
        twitch_channel = self.twitch_channel

        risk_level_id: float | None
        risk_level_id = self.risk_level_id

        categories = []
        for categories_item_data in self.categories:
            categories_item = categories_item_data.to_dict()
            categories.append(categories_item)

        stream_urls = []
        for stream_urls_item_data in self.stream_urls:
            stream_urls_item = stream_urls_item_data.to_dict()
            stream_urls.append(stream_urls_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "status": status,
                "is_live": is_live,
                "stream_id": stream_id,
                "vod_id": vod_id,
                "slug": slug,
                "title": title,
                "cover_url": cover_url,
                "cover_urls": cover_urls,
                "start_time": start_time,
                "create_time": create_time,
                "duration": duration,
                "language": language,
                "is_mature": is_mature,
                "viewer_count": viewer_count,
                "show_viewer_count": show_viewer_count,
                "tags": tags,
                "source": source,
                "twitch_channel": twitch_channel,
                "risk_level_id": risk_level_id,
                "categories": categories,
                "stream_urls": stream_urls,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.kick_room_category import KickRoomCategory  # noqa: PLC0415
        from ..models.kick_room_cover_url import KickRoomCoverUrl  # noqa: PLC0415
        from ..models.kick_stream_url import KickStreamUrl  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        status = KickRoomInfoStatus(d.pop("status"))

        is_live = d.pop("is_live")

        def _parse_stream_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        stream_id = _parse_stream_id(d.pop("stream_id"))

        def _parse_vod_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        vod_id = _parse_vod_id(d.pop("vod_id"))

        def _parse_slug(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        slug = _parse_slug(d.pop("slug"))

        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))

        def _parse_cover_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cover_url = _parse_cover_url(d.pop("cover_url"))

        cover_urls = []
        _cover_urls = d.pop("cover_urls")
        for cover_urls_item_data in _cover_urls:
            cover_urls_item = KickRoomCoverUrl.from_dict(cover_urls_item_data)

            cover_urls.append(cover_urls_item)

        def _parse_start_time(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        start_time = _parse_start_time(d.pop("start_time"))

        def _parse_create_time(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        create_time = _parse_create_time(d.pop("create_time"))

        def _parse_duration(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        duration = _parse_duration(d.pop("duration"))

        def _parse_language(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        language = _parse_language(d.pop("language"))

        is_mature = d.pop("is_mature")

        def _parse_viewer_count(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        viewer_count = _parse_viewer_count(d.pop("viewer_count"))

        show_viewer_count = d.pop("show_viewer_count")

        tags = cast(list[str], d.pop("tags"))

        def _parse_source(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source = _parse_source(d.pop("source"))

        def _parse_twitch_channel(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        twitch_channel = _parse_twitch_channel(d.pop("twitch_channel"))

        def _parse_risk_level_id(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        risk_level_id = _parse_risk_level_id(d.pop("risk_level_id"))

        categories = []
        _categories = d.pop("categories")
        for categories_item_data in _categories:
            categories_item = KickRoomCategory.from_dict(categories_item_data)

            categories.append(categories_item)

        stream_urls = []
        _stream_urls = d.pop("stream_urls")
        for stream_urls_item_data in _stream_urls:
            stream_urls_item = KickStreamUrl.from_dict(stream_urls_item_data)

            stream_urls.append(stream_urls_item)

        kick_room_info = cls(
            id=id,
            status=status,
            is_live=is_live,
            stream_id=stream_id,
            vod_id=vod_id,
            slug=slug,
            title=title,
            cover_url=cover_url,
            cover_urls=cover_urls,
            start_time=start_time,
            create_time=create_time,
            duration=duration,
            language=language,
            is_mature=is_mature,
            viewer_count=viewer_count,
            show_viewer_count=show_viewer_count,
            tags=tags,
            source=source,
            twitch_channel=twitch_channel,
            risk_level_id=risk_level_id,
            categories=categories,
            stream_urls=stream_urls,
        )

        kick_room_info.additional_properties = d
        return kick_room_info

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
