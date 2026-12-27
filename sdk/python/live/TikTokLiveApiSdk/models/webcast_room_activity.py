from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.webcast_room_banner_slot import WebcastRoomBannerSlot

T = TypeVar("T", bound="WebcastRoomActivity")


@_attrs_define
class WebcastRoomActivity:
    """
    Attributes:
        banner_id (str):
        slot (WebcastRoomBannerSlot):
        title (str):
        tab_title (None | str):
        activity_id (None | str):
        activity_code (None | str): TikTok's name for the campaign behind the banner, when the banner carries one. It is
            what the activity routes take.
        url (None | str): Where the banner leads, as a TikTok app link.
    """

    banner_id: str
    slot: WebcastRoomBannerSlot
    title: str
    tab_title: None | str
    activity_id: None | str
    activity_code: None | str
    url: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        banner_id = self.banner_id

        slot = self.slot.value

        title = self.title

        tab_title: None | str
        tab_title = self.tab_title

        activity_id: None | str
        activity_id = self.activity_id

        activity_code: None | str
        activity_code = self.activity_code

        url: None | str
        url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "banner_id": banner_id,
                "slot": slot,
                "title": title,
                "tab_title": tab_title,
                "activity_id": activity_id,
                "activity_code": activity_code,
                "url": url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        banner_id = d.pop("banner_id")

        slot = WebcastRoomBannerSlot(d.pop("slot"))

        title = d.pop("title")

        def _parse_tab_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tab_title = _parse_tab_title(d.pop("tab_title"))

        def _parse_activity_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        activity_id = _parse_activity_id(d.pop("activity_id"))

        def _parse_activity_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        activity_code = _parse_activity_code(d.pop("activity_code"))

        def _parse_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        url = _parse_url(d.pop("url"))

        webcast_room_activity = cls(
            banner_id=banner_id,
            slot=slot,
            title=title,
            tab_title=tab_title,
            activity_id=activity_id,
            activity_code=activity_code,
            url=url,
        )

        webcast_room_activity.additional_properties = d
        return webcast_room_activity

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
