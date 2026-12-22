from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.ebay_live_event_options import EbayLiveEventOptions
    from ..models.ebay_playback_endpoint import EbayPlaybackEndpoint
    from ..models.ebay_room_category import EbayRoomCategory
    from ..models.ebay_room_info_touchstone_flags import EbayRoomInfoTouchstoneFlags


T = TypeVar("T", bound="EbayRoomInfo")


@_attrs_define
class EbayRoomInfo:
    """
    Attributes:
        id (str): The eBay Live event id: the room id.
        is_live (bool):
        stream_id (str): The Shoplive vendor event id.
        stream_type (str):
        title (str):
        description (str):
        viewer_count (float):
        watched_count (float):
        start_time (float | None): When the event started, in Unix seconds.
        end_time (float | None): When the event ended, in Unix seconds.
        is_case_break (bool):
        site_id (float):
        state (str):
        category (EbayRoomCategory):
        channels (list[EbayRoomCategory]):
        tags (list[EbayRoomCategory]):
        preview_image_url (None | str):
        preview_live_url (None | str):
        shoplive_stream_key (None | str):
        playback_endpoints (list[EbayPlaybackEndpoint]):
        replay_url (None | str):
        live_event_options (EbayLiveEventOptions):
        touchstone_flags (EbayRoomInfoTouchstoneFlags):
    """

    id: str
    is_live: bool
    stream_id: str
    stream_type: str
    title: str
    description: str
    viewer_count: float
    watched_count: float
    start_time: float | None
    end_time: float | None
    is_case_break: bool
    site_id: float
    state: str
    category: EbayRoomCategory
    channels: list[EbayRoomCategory]
    tags: list[EbayRoomCategory]
    preview_image_url: None | str
    preview_live_url: None | str
    shoplive_stream_key: None | str
    playback_endpoints: list[EbayPlaybackEndpoint]
    replay_url: None | str
    live_event_options: EbayLiveEventOptions
    touchstone_flags: EbayRoomInfoTouchstoneFlags
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        is_live = self.is_live

        stream_id = self.stream_id

        stream_type = self.stream_type

        title = self.title

        description = self.description

        viewer_count = self.viewer_count

        watched_count = self.watched_count

        start_time: float | None
        start_time = self.start_time

        end_time: float | None
        end_time = self.end_time

        is_case_break = self.is_case_break

        site_id = self.site_id

        state = self.state

        category = self.category.to_dict()

        channels = []
        for channels_item_data in self.channels:
            channels_item = channels_item_data.to_dict()
            channels.append(channels_item)

        tags = []
        for tags_item_data in self.tags:
            tags_item = tags_item_data.to_dict()
            tags.append(tags_item)

        preview_image_url: None | str
        preview_image_url = self.preview_image_url

        preview_live_url: None | str
        preview_live_url = self.preview_live_url

        shoplive_stream_key: None | str
        shoplive_stream_key = self.shoplive_stream_key

        playback_endpoints = []
        for playback_endpoints_item_data in self.playback_endpoints:
            playback_endpoints_item = playback_endpoints_item_data.to_dict()
            playback_endpoints.append(playback_endpoints_item)

        replay_url: None | str
        replay_url = self.replay_url

        live_event_options = self.live_event_options.to_dict()

        touchstone_flags = self.touchstone_flags.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "is_live": is_live,
                "stream_id": stream_id,
                "stream_type": stream_type,
                "title": title,
                "description": description,
                "viewer_count": viewer_count,
                "watched_count": watched_count,
                "start_time": start_time,
                "end_time": end_time,
                "is_case_break": is_case_break,
                "site_id": site_id,
                "state": state,
                "category": category,
                "channels": channels,
                "tags": tags,
                "preview_image_url": preview_image_url,
                "preview_live_url": preview_live_url,
                "shoplive_stream_key": shoplive_stream_key,
                "playback_endpoints": playback_endpoints,
                "replay_url": replay_url,
                "live_event_options": live_event_options,
                "touchstone_flags": touchstone_flags,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ebay_live_event_options import EbayLiveEventOptions  # noqa: PLC0415
        from ..models.ebay_playback_endpoint import EbayPlaybackEndpoint  # noqa: PLC0415
        from ..models.ebay_room_category import EbayRoomCategory  # noqa: PLC0415
        from ..models.ebay_room_info_touchstone_flags import EbayRoomInfoTouchstoneFlags  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        is_live = d.pop("is_live")

        stream_id = d.pop("stream_id")

        stream_type = d.pop("stream_type")

        title = d.pop("title")

        description = d.pop("description")

        viewer_count = d.pop("viewer_count")

        watched_count = d.pop("watched_count")

        def _parse_start_time(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        start_time = _parse_start_time(d.pop("start_time"))

        def _parse_end_time(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        end_time = _parse_end_time(d.pop("end_time"))

        is_case_break = d.pop("is_case_break")

        site_id = d.pop("site_id")

        state = d.pop("state")

        category = EbayRoomCategory.from_dict(d.pop("category"))

        channels = []
        _channels = d.pop("channels")
        for channels_item_data in _channels:
            channels_item = EbayRoomCategory.from_dict(channels_item_data)

            channels.append(channels_item)

        tags = []
        _tags = d.pop("tags")
        for tags_item_data in _tags:
            tags_item = EbayRoomCategory.from_dict(tags_item_data)

            tags.append(tags_item)

        def _parse_preview_image_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        preview_image_url = _parse_preview_image_url(d.pop("preview_image_url"))

        def _parse_preview_live_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        preview_live_url = _parse_preview_live_url(d.pop("preview_live_url"))

        def _parse_shoplive_stream_key(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        shoplive_stream_key = _parse_shoplive_stream_key(d.pop("shoplive_stream_key"))

        playback_endpoints = []
        _playback_endpoints = d.pop("playback_endpoints")
        for playback_endpoints_item_data in _playback_endpoints:
            playback_endpoints_item = EbayPlaybackEndpoint.from_dict(playback_endpoints_item_data)

            playback_endpoints.append(playback_endpoints_item)

        def _parse_replay_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        replay_url = _parse_replay_url(d.pop("replay_url"))

        live_event_options = EbayLiveEventOptions.from_dict(d.pop("live_event_options"))

        touchstone_flags = EbayRoomInfoTouchstoneFlags.from_dict(d.pop("touchstone_flags"))

        ebay_room_info = cls(
            id=id,
            is_live=is_live,
            stream_id=stream_id,
            stream_type=stream_type,
            title=title,
            description=description,
            viewer_count=viewer_count,
            watched_count=watched_count,
            start_time=start_time,
            end_time=end_time,
            is_case_break=is_case_break,
            site_id=site_id,
            state=state,
            category=category,
            channels=channels,
            tags=tags,
            preview_image_url=preview_image_url,
            preview_live_url=preview_live_url,
            shoplive_stream_key=shoplive_stream_key,
            playback_endpoints=playback_endpoints,
            replay_url=replay_url,
            live_event_options=live_event_options,
            touchstone_flags=touchstone_flags,
        )

        ebay_room_info.additional_properties = d
        return ebay_room_info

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
